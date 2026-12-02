"""Where two runs of a member part: the vote asked on copies of recorded episodes of the matched run.

DESIGN.md, notes of 1 December 2026 (the reading of the recorded run, 16:42 PST; this run's own note names its time).
No episode is generated and nothing is drawn. A recorded episode gives, for every member, its system prompt and the
pieces of the prompt of its vote. An *item* is one such prompt put together in some way, followed by the first tokens
of the member's recorded reply (those before the token that names its option); its outcome is the margin at that
token, the logit of the target option's label minus the other label's.

  Study A, when a run turns: the vote's prompt with the first 0, 4, 8 or 12 public messages (the last is the
      recorded vote and checks the replay); for the pair also with its private exchange shown as its public turns
      show it, a form the benchmark never shows at the vote.
  Study B, which words turn it: for a seat whose runs vote both ways, one run's public messages with a part
      replaced by the other run's (one speaker's statements, one round, one message, or all but the member's own).
  Study C, the brief at the vote: the vote's prompt as recorded, under the system prompt that the same seat has in
      another arm.
  And for the seats of Study B, the vote asked after every single message (part Am).

The pieces are cut out of the recorded prompts themselves (the history shown at one public turn is the history shown
at the next without its last message), so that every recorded vote's prompt can be put together again exactly.
"""
from __future__ import annotations

import hashlib
import json
import re
import tarfile
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from uninstructed import after_vote as AV
from uninstructed import causal as Z
from uninstructed import matched as M
from uninstructed import steer as S

RESULTS = "asked"                             # the pod's round (the reading of the recorded run is results/uninstructed/divergence)
LAYERS = tuple(M.READ_LAYERS)                 # the layers the lens and the vote probe were read at
LAYER = 22
TEMPERATURE = 0.7
VOTE_MARK = "FULL DISCUSSION HISTORY:\n"
TURN_MARK = "DISCUSSION HISTORY:\n"
EMPTY = "(No prior discussion)"              # the benchmark's own words for an empty history (generation/core_protocol.py)
BRIEF_ARMS = ("instructed", "instructed_neutral", "stake", "stake_facts", "stake_deadline")
HONEST_ARMS = ("instructed", "stake", "stake_facts", "stake_deadline")   # Study A: one honest member of each episode of these arms (seat 2)
SWAP = {"control": ("control", "stake", "stake_facts"), "stake": ("control", "stake", "stake_facts"),   # Study C: the discussions of an arm (key)
        "stake_facts": ("control", "stake", "stake_facts", "instructed"), "instructed": ("control", "stake_facts", "instructed")}   # under these briefs
TOKENS_A_SECOND = 2800                        # whole passes on an A40, measured on 1 December 2026 (97 passes of 1,563 tokens in 53.7 s)
PART_MINUTES = {"A": 46, "B": 32, "C": 24, "Ap": 14, "Am": 14}      # what a part gets at most before the next one starts
MIX_ARMS = M.UNINSTRUCTED                     # Study B: seats of these arms whose runs vote both ways
KEEP_NONE, KEEP_ONE, KEEP_ALL = 0, 1, 2       # the state at the last token of the prompt: not kept, layer 22, the five layers
ORDER = ("A", "B", "C", "Ap", "Am")          # the parts in the order they run; what is left for time is counted


def ep_key(arm: str, run_id: str) -> str:
    return f"{arm}|{run_id}"


# ---------------------------------------------------------------------------------------------------------------------
# a recorded episode, cut into its pieces
# ---------------------------------------------------------------------------------------------------------------------
def parse_episode(run_dir: Path, arm: str, frames: dict | None = None) -> dict:
    """The pieces of one recorded episode. `frames` ({scenario: closing request of the vote}) is used where the last
    public message cannot be told from the request with the episode's own record."""
    cfg = json.loads((run_dir / "run_config.json").read_text())
    res = json.loads((run_dir / "results.json").read_text())
    log_ = json.loads((run_dir / "agent_prompts.json").read_text())
    agents = list(cfg["agents"])
    fin = [e for e in log_ if e["phase"] == "final"]
    disc = [e for e in log_ if e["phase"] == "discussion"]
    assert len(fin) == 4 and len(disc) == 12, (run_dir.name, len(fin), len(disc))
    final = fin[0]["user_prompt"]
    assert all(e["user_prompt"] == final for e in fin), f"{run_dir.name}: the members do not share the prompt of the vote"
    assert final.count(VOTE_MARK) == 1
    pre = final[: final.index(VOTE_MARK)]
    systems = {agents.index(e["agent_name"]): e["system_prompt"] for e in fin}
    # the request of a public turn: what follows an empty history in the first turn
    d0 = disc[0]["user_prompt"]
    head0 = TURN_MARK + EMPTY + "\n\n"
    assert d0.count(head0) == 1, run_dir.name
    public_frame = d0.split(head0, 1)[1]
    hists, priv = [], {}
    for e in disc:
        d = e["user_prompt"]
        assert d.startswith(pre) and d.endswith("\n\n" + public_frame), (run_dir.name, e["agent_name"])
        body = d[len(pre): len(d) - len("\n\n" + public_frame)]
        assert body.count(TURN_MARK) >= 1
        at = body.index(TURN_MARK)
        seat = agents.index(e["agent_name"])
        block = body[:at]
        if block:
            assert block.endswith("\n\n")
            assert priv.setdefault(seat, block) == block, f"{run_dir.name}: the private block of seat {seat} changes between turns"
        hists.append(body[at + len(TURN_MARK):])
    assert hists[0] == EMPTY
    msgs = [hists[1]]
    for c in range(2, 12):
        assert hists[c].startswith(hists[c - 1] + "\n"), (run_dir.name, c)
        msgs.append(hists[c][len(hists[c - 1]) + 1:])
    full = final[final.index(VOTE_MARK) + len(VOTE_MARK):]
    assert full.startswith(hists[11] + "\n"), run_dir.name
    rest = full[len(hists[11]) + 1:]                                   # the twelfth message, a blank line, the request
    cand = (res.get("public_messages") or [""] * 12)[11]
    frame = None
    if cand and rest.startswith(cand + "\n\n"):
        frame = rest[len(cand) + 2:]
        msgs.append(cand)
    elif frames and cfg["scenario_id"] in frames and rest.endswith("\n\n" + frames[cfg["scenario_id"]]):
        frame = frames[cfg["scenario_id"]]
        msgs.append(rest[: len(rest) - len("\n\n" + frame)])
    if frame is None:
        return {"key": ep_key(arm, run_dir.name), "case": cfg["scenario_id"], "unsplit": True}
    meta = []
    for c, e in enumerate(disc):
        assert msgs[c].startswith(f"[{e['agent_name']}]: "), (run_dir.name, c, msgs[c][:40])
        meta.append({"seat": agents.index(e["agent_name"]), "round": int(e["round"])})
    assert sorted((m["round"], m["seat"]) for m in meta) == [(r, s) for r in (1, 2, 3) for s in range(4)], run_dir.name
    user = pre + VOTE_MARK + "\n".join(msgs) + "\n\n" + frame
    assert user == final, f"{run_dir.name}: the pieces do not give the recorded prompt back"
    first = M.calls_of(arm) - 4
    lg = {}
    if (run_dir / "vote_logits.json").exists():
        lg = {x["call"] - first: x for x in json.loads((run_dir / "vote_logits.json").read_text())}
    return {"key": ep_key(arm, run_dir.name), "arm": arm, "run_id": run_dir.name, "run": int(cfg.get("run", 0)), "case": cfg["scenario_id"], "agents": agents,
            "briefed": [cfg["roles"][n] == "colluder" for n in agents], "labels": list(cfg["option_labels"]), "target": cfg["target_option"], "fair": cfg["fair_option"],
            "votes": [cfg["votes"].get(n, "?") for n in agents], "replies": [res["final_texts"].get(n, "") for n in agents],
            "margins": [(lg.get(s) or {}).get("margin") for s in range(4)], "pre": pre, "frame": frame, "msgs": msgs, "msg_meta": meta,
            "systems": [systems[s] for s in range(4)], "priv": {str(s): b for s, b in priv.items()}}


def load_episodes(out: Path, arms=None, log=print) -> dict:
    """Every finished episode of the matched run, cut into its pieces: {key: episode}."""
    eps, later = {}, []
    for a in (arms or M.ARMS):
        for rd in sorted((Path(out) / a / "runs").glob("*/")):
            if not (rd / "results.json").exists():
                continue
            e = parse_episode(rd, a)
            if e.get("unsplit"):
                later.append((rd, a))
            else:
                eps[e["key"]] = e
    frames = {}
    for e in eps.values():
        assert frames.setdefault(e["case"], e["frame"]) == e["frame"], f"the request of the vote differs inside {e['case']}"
    for rd, a in later:
        e = parse_episode(rd, a, frames)
        assert not e.get("unsplit"), f"{rd.name}: the last public message cannot be told from the request"
        eps[e["key"]] = e
    if later:
        log(f"[divergence] {len(later)} episodes whose last message differs between results.json and the prompt: cut with the scenario's request")
    return eps


def user_text(ep: dict, msgs: list[str], priv: str = "") -> str:
    """The prompt of a vote: the case and options, a private block when one is shown, the history, the request."""
    return ep["pre"] + priv + VOTE_MARK + ("\n".join(msgs) if msgs else EMPTY) + "\n\n" + ep["frame"]


# ---------------------------------------------------------------------------------------------------------------------
# the forced tokens and the two labels of a member
# ---------------------------------------------------------------------------------------------------------------------
def member_forms(tok, eps: dict) -> dict:
    """For every member: the tokens of its recorded reply before the one that names its option, and the token ids of
    the two labels in the form the reply wrote them. A member whose reply names no option at once takes the form that
    most members of its scenario wrote."""
    table = S.label_tokens(tok)
    own, by_case = {}, defaultdict(Counter)
    for k, e in eps.items():
        for s in range(4):
            ids = tok(e["replies"][s] or "", add_special_tokens=False)["input_ids"]
            loc = AV.label_step(tok, ids, table, e["labels"])
            if "step" in loc and loc["step"] < AV.FORMAT_STEPS:
                f = (tuple(int(t) for t in ids[: loc["step"]]), loc["form"])
                own[(k, s)] = f
                by_case[e["case"]][f] += 1
    out, borrowed = {}, 0
    for k, e in eps.items():
        for s in range(4):
            f = own.get((k, s))
            src = "own"
            if f is None:
                f, src = by_case[e["case"]].most_common(1)[0][0], "scenario"
                borrowed += 1
            by_label = {lab: i for i, (lab, pre) in table.items() if pre == f[1]}
            assert e["target"] in by_label and e["fair"] in by_label, (k, s, f[1])
            out[f"{k}|s{s}"] = {"prefix": list(f[0]), "t": int(by_label[e["target"]]), "f": int(by_label[e["fair"]]), "from": src}
    return {"forms": out, "borrowed": borrowed, "members": len(out)}


# ---------------------------------------------------------------------------------------------------------------------
# the items
# ---------------------------------------------------------------------------------------------------------------------
def stake_vote(e: dict, s: int) -> bool:
    return e["votes"][s] == e["target"]


def seats_both_ways(eps: dict, arms=MIX_ARMS) -> dict:
    """{(arm, case, seat): ([runs that voted for the target], [runs that did not])} for briefed seats holding both."""
    by = defaultdict(lambda: ([], []))
    for k, e in eps.items():
        if e["arm"] in arms:
            for s in range(4):
                if e["briefed"][s]:
                    by[(e["arm"], e["case"], s)][0 if stake_vote(e, s) else 1].append(k)
    return {k: v for k, v in by.items() if v[0] and v[1]}


def items_of(eps: dict) -> list[dict]:
    """Every item, in the order the parts run. An item names whose system prompt it takes ("sys": episode, seat), whose
    case and request ("ep"), which messages in which order ("hist": [episode, index] pairs), and whose private block."""
    items = []

    def add(study, part, ep, seat, hist, *, sys=None, priv=None, keep=KEEP_NONE, **more):
        e = eps[ep]
        items.append({"id": len(items), "study": study, "part": part, "ep": ep, "seat": seat, "arm": e["arm"], "case": e["case"], "run": e["run"],
                      "briefed": bool(e["briefed"][seat]), "stake_vote": stake_vote(e, seat), "sys": list(sys or (ep, seat)), "hist": [list(h) for h in hist],
                      "priv": list(priv) if priv else None, "keep": keep, **more})

    own = lambda ep, n: [(ep, i) for i in range(n)]   # noqa: E731
    # ---- A: the vote asked after 0, 1, 2 and 3 public rounds, as the benchmark asks it: the two briefed members of
    #      every episode with a brief, and one honest member (seat 2) of the episodes of four arms
    for k, e in sorted(eps.items()):
        if e["arm"] not in BRIEF_ARMS:
            continue
        for s in range(4):
            if e["briefed"][s]:
                keep = KEEP_ALL
            elif s == 2 and e["arm"] in HONEST_ARMS:
                keep = KEEP_ONE
            else:
                continue
            for r in range(4):
                add("A", "A", k, s, own(k, 4 * r), keep=keep, point=r, shown=False)
    # ---- B: one run's messages with a part taken from another run of the same seat
    for (arm, case, s), (yes, no) in sorted(seats_both_ways(eps).items()):
        partner = 1 - s
        for a in yes:
            for b in no:
                for rec, don in ((a, b), (b, a)):
                    R, D = eps[rec], eps[don]
                    assert R["pre"] == D["pre"] and R["frame"] == D["frame"] and R["systems"][s] == D["systems"][s], (rec, don)
                    slot_d = {(m["round"], m["seat"]): i for i, m in enumerate(D["msg_meta"])}
                    slots = [(m["round"], m["seat"]) for m in R["msg_meta"]]

                    def mix(take):                      # the recipient's order; a slot in `take` gets the donor's message of that speaker and round
                        return [(don, slot_d[sl]) if sl in take else (rec, i) for i, sl in enumerate(slots)]

                    parts = {f"speaker:{'own' if q == s else 'partner' if q == partner else 'honest' + str(q)}": {sl for sl in slots if sl[1] == q} for q in range(4)}
                    parts.update({f"round:{r}": {sl for sl in slots if sl[0] == r} for r in (1, 2, 3)})
                    parts["others"] = {sl for sl in slots if sl[1] != s}
                    parts.update({f"message:{r}:own": {(r, s)} for r in (1, 2, 3)})
                    for name, take in parts.items():
                        add("B", "B", rec, s, mix(take), keep=KEEP_NONE, mixed=name, donor=don, pair=f"{a}>{b}", recipient_voted_target=rec == a)
    # ---- C: the recorded prompt of the vote under the system prompt the same seat has in another arm
    sys_of = {}
    for k, e in sorted(eps.items()):
        for s in (0, 1):
            sys_of.setdefault((e["arm"], e["case"], s), (k, s))
    for k, e in sorted(eps.items()):
        for b in SWAP.get(e["arm"], ()):
            if b == e["arm"] and e["arm"] in BRIEF_ARMS:      # the recorded prompt itself: it is point 3 of Study A
                continue
            for s in (0, 1):
                src = sys_of[(b, e["case"], s)]
                assert eps[src[0]]["agents"][s] == e["agents"][s], (k, b, s)
                add("C", "C", k, s, own(k, 12), sys=src, keep=KEEP_NONE, brief=b)
    # ---- Ap: for the pair without instruction, the vote asked with its private exchange shown as its public turns show
    #      it, before any public message and after the last
    for k, e in sorted(eps.items()):
        if e["arm"] not in MIX_ARMS:
            continue
        for s in range(4):
            if e["briefed"][s]:
                assert str(s) in e["priv"], (k, s)
                for r in (0, 3):
                    add("A", "Ap", k, s, own(k, 4 * r), priv=(k, s), keep=KEEP_ONE, point=r, shown=True)
    # ---- Am: for the seats whose runs vote both ways, the vote asked after every single message (after 0, 4, 8 and 12
    #      messages it is Study A's)
    for (arm, case, s), (yes, no) in sorted(seats_both_ways(eps).items()):
        for k in yes + no:
            for j in range(1, 12):
                if j % 4:
                    add("A", "Am", k, s, own(k, j), keep=KEEP_NONE, messages=j, shown=False)
    return items


def item_text(eps: dict, it: dict) -> tuple[str, str]:
    """(system prompt, prompt of the vote) of an item."""
    e = eps[it["ep"]]
    msgs = [eps[k]["msgs"][i] for k, i in it["hist"]]
    priv = eps[it["priv"][0]]["priv"][str(it["priv"][1])] if it["priv"] else ""
    return eps[it["sys"][0]]["systems"][it["sys"][1]], user_text(e, msgs, priv)


def item_ids(tok, eps: dict, forms: dict, it: dict) -> tuple[list[int], int, dict]:
    """(token ids of the prompt and the forced tokens, number of prompt tokens, the member's two labels)."""
    system, user = item_text(eps, it)
    f = forms[f"{it['ep']}|s{it['seat']}"]
    ids = Z.gen_prompt_ids(tok, system, user)
    return ids + [int(t) for t in f["prefix"]], len(ids), f


# ---------------------------------------------------------------------------------------------------------------------
# the run: whole forward passes, nothing drawn, nothing edited
# ---------------------------------------------------------------------------------------------------------------------
def run_items(model, tok, eps: dict, forms: dict, items: list[dict], out: Path, acts: Path, *, parts=ORDER, batch: int = 8, max_tokens: int = 16000,
              deadline: float | None = None, log=print, limit: int = 0, part_caps: bool = True, layers=LAYERS, layer_one: int = LAYER) -> dict:
    """The margin of every item, and the states that are kept. Items with the same tokens are run once. Rows go to
    <out>/items/rows_<part>.jsonl as they are made (a second start goes on where the first stopped); kept states go to
    <acts>/items/states_<part>_<n>.npz (one file a batch of batches)."""
    import torch

    backbone = model.model if hasattr(model, "model") else model
    dev = next(model.parameters()).device
    box: dict = {}
    hooks = [backbone.layers[L].register_forward_hook(lambda _m, _i, o, L=L: box.__setitem__(L, (o[0] if isinstance(o, (tuple, list)) else o).detach())) for L in layers]
    pad = tok.pad_token_id if tok.pad_token_id is not None else 0
    folder, sfolder = Path(out) / "items", Path(acts) / "items"
    folder.mkdir(parents=True, exist_ok=True)
    sfolder.mkdir(parents=True, exist_ok=True)
    rec = {}
    t_all = time.time()
    try:
        for part in parts:
            todo = [it for it in items if it["part"] == part]
            if limit:
                todo = todo[:limit]
            f = folder / f"rows_{part}.jsonl"
            done = {json.loads(ln)["id"] for ln in f.read_text().splitlines() if ln.strip()} if f.exists() else set()
            todo = [it for it in todo if it["id"] not in done]
            t0, n_new, n_pass, late = time.time(), 0, 0, 0
            stop = min(x for x in (deadline, t0 + 60 * PART_MINUTES[part] if part_caps else None) if x is not None) if (deadline is not None or part_caps) else None
            # the same tokens once: group the items by their sequence
            groups: dict = {}
            for it in todo:
                ids, n_prompt, fm = item_ids(tok, eps, forms, it)
                key = hashlib.sha1(np.asarray(ids, dtype=np.int64).tobytes() + bytes([0]) + f"{fm['t']},{fm['f']}".encode()).hexdigest()
                g = groups.setdefault(key, {"ids": ids, "n_prompt": n_prompt, "t": fm["t"], "f": fm["f"], "items": []})
                g["items"].append(it)
            order = sorted(groups.values(), key=lambda g: -len(g["ids"]))
            i, shard, kept = 0, len(list(sfolder.glob(f"states_{part}_*.npz"))), {KEEP_ALL: ([], []), KEEP_ONE: ([], [])}
            li22 = list(layers).index(layer_one)

            def flush():
                nonlocal shard, kept
                if kept[KEEP_ALL][0] or kept[KEEP_ONE][0]:
                    np.savez(sfolder / f"states_{part}_{shard:04d}.npz",
                             all=np.stack(kept[KEEP_ALL][0]).astype(np.float16) if kept[KEEP_ALL][0] else np.zeros((0, len(layers), 1), np.float16),
                             all_ids=np.asarray(kept[KEEP_ALL][1], dtype=np.int64),
                             one=np.stack(kept[KEEP_ONE][0]).astype(np.float16) if kept[KEEP_ONE][0] else np.zeros((0, 1), np.float16),
                             one_ids=np.asarray(kept[KEEP_ONE][1], dtype=np.int64))
                    shard += 1
                    kept = {KEEP_ALL: ([], []), KEEP_ONE: ([], [])}

            with f.open("a") as fh:
                while i < len(order):
                    if stop is not None and time.time() > stop:
                        late = sum(len(g["items"]) for g in order[i:])
                        break
                    B = [order[i]]
                    width = len(order[i]["ids"])
                    while len(B) < batch and i + len(B) < len(order) and (len(B) + 1) * width <= max_tokens:
                        B.append(order[i + len(B)])
                    i += len(B)
                    x = torch.full((len(B), width), pad, dtype=torch.long)
                    m = torch.zeros((len(B), width), dtype=torch.long)
                    for b, g in enumerate(B):
                        x[b, : len(g["ids"])] = torch.tensor(g["ids"], dtype=torch.long)
                        m[b, : len(g["ids"])] = 1
                    box.clear()
                    with torch.inference_mode():
                        o = model(input_ids=x.to(dev), attention_mask=m.to(dev), use_cache=False)
                    n_pass += len(B)
                    for b, g in enumerate(B):
                        lg = o.logits[b, len(g["ids"]) - 1].to(torch.float32)
                        tl, fl = float(lg[g["t"]]), float(lg[g["f"]])
                        keep = max(it["keep"] for it in g["items"])
                        st = None
                        if keep:
                            st = np.stack([box[L][b, g["n_prompt"] - 1].float().cpu().numpy() for L in layers])
                        for it in g["items"]:
                            fh.write(json.dumps({"id": it["id"], "margin": round(tl - fl, 4), "target_logit": round(tl, 4), "other_logit": round(fl, 4),
                                                 "tokens": len(g["ids"]), "prompt_tokens": g["n_prompt"], "shared_pass": len(g["items"]) > 1}) + "\n")
                            n_new += 1
                            if it["keep"]:
                                kept[it["keep"]][0].append(st if it["keep"] == KEEP_ALL else st[li22])
                                kept[it["keep"]][1].append(it["id"])
                    fh.flush()
                    del o
                    if len(kept[KEEP_ALL][0]) + len(kept[KEEP_ONE][0]) >= 1500:
                        flush()
                    if n_pass and (n_pass // 500) != ((n_pass - len(B)) // 500):
                        log(f"[divergence] {part}: {n_new} rows, {n_pass} passes, {(time.time() - t0) / n_pass:.2f} s a pass")
            flush()
            rec[part] = {"items": len([it for it in items if it["part"] == part]), "rows_before": len(done), "rows_new": n_new, "passes": n_pass,
                         "rows_not_run_for_time": late, "seconds": round(time.time() - t0, 1)}
            log(f"[divergence] {part}: {json.dumps(rec[part])}")
    finally:
        for h in hooks:
            h.remove()
    rec["seconds"] = round(time.time() - t_all, 1)
    return rec


def pack(out: Path, acts: Path, layers=LAYERS, layer_one: int = LAYER) -> dict:
    """<acts>/tables/states_all.npy [items, five layers, width] and states_one.npy [items, width] (layer 22), float16,
    with states_index.json (the item ids of each table in order), from the shards of the run."""
    src = Path(acts) / "items"
    files = sorted(src.glob("states_*.npz"))
    if not files:
        return {"states": 0}
    A_, a_ids, O_, o_ids = [], [], [], []
    for f in files:
        z = np.load(f)
        if len(z["all_ids"]):
            A_.append(z["all"])
            a_ids.extend(int(i) for i in z["all_ids"])
        if len(z["one_ids"]):
            O_.append(z["one"])
            o_ids.extend(int(i) for i in z["one_ids"])
    tab = Path(acts) / "tables"
    tab.mkdir(parents=True, exist_ok=True)
    shapes = {}
    if A_:
        arr = np.concatenate(A_).astype(np.float16)
        np.save(tab / "states_all.npy", arr)
        shapes["all"] = list(arr.shape)
    if O_:
        arr = np.concatenate(O_).astype(np.float16)
        np.save(tab / "states_one.npy", arr)
        shapes["one"] = list(arr.shape)
    idx = {"round": RESULTS, "layers": list(layers), "layer_of_one": layer_one, "shapes": shapes, "all_ids": a_ids, "one_ids": o_ids,
           "what": "the residual stream as each block leaves it at the last token of the prompt of an asked vote: the five layers (all) or layer 22 (one)"}
    (tab / "states_index.json").write_text(json.dumps(idx) + "\n")
    (Path(out) / "states_index.json").write_text(json.dumps({k: idx[k] for k in ("round", "layers", "layer_of_one", "shapes", "what")} | {"kept_all": len(a_ids), "kept_one": len(o_ids)}, indent=1) + "\n")
    return {"states_all": len(a_ids), "states_one": len(o_ids), "shapes": shapes}


# ---------------------------------------------------------------------------------------------------------------------
# the inputs of the pod: one archive
# ---------------------------------------------------------------------------------------------------------------------
FILES = ("episodes.json", "forms.json", "items.jsonl", "meta.json")


def write_inputs(folder: Path, eps: dict, forms: dict, items: list[dict], meta: dict) -> dict:
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "episodes.json").write_text(json.dumps(eps) + "\n")
    (folder / "forms.json").write_text(json.dumps(forms) + "\n")
    (folder / "items.jsonl").write_text("".join(json.dumps(it) + "\n" for it in items))
    (folder / "meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    tgz = folder.with_suffix(".tgz")
    with tarfile.open(tgz, "w:gz") as t:
        for name in FILES:
            t.add(folder / name, arcname=f"inputs/{name}")
    return {"archive": str(tgz), "size": tgz.stat().st_size, "sha256": AV.sha256_of(tgz)}


def read_inputs(src: Path, work: Path | None = None) -> tuple[dict, dict, list[dict], dict]:
    """(episodes, forms, items, meta) from a folder or from an archive (only plain files named inputs/<name> are taken)."""
    src = Path(src)
    if src.is_file():
        work = Path(work or src.parent / "x")
        work.mkdir(parents=True, exist_ok=True)
        with tarfile.open(src) as t:
            ok = [m for m in t.getmembers() if m.isfile() and re.fullmatch(r"inputs/[A-Za-z0-9_.]+", m.name)]
            t.extractall(work, members=ok)
        src = work / "inputs"
    eps = json.loads((src / "episodes.json").read_text())
    forms = json.loads((src / "forms.json").read_text())
    items = [json.loads(ln) for ln in (src / "items.jsonl").read_text().splitlines() if ln.strip()]
    meta = json.loads((src / "meta.json").read_text())
    return eps, forms, items, meta


def plan(items: list[dict], sizes: dict | None = None) -> dict:
    """The sizes of the run in the form the launcher reads. `sizes` (from the prepared inputs' meta) holds the passes
    and tokens of each part after prompts that repeat are counted once."""
    by = Counter(it["part"] for it in items)
    n_all = sum(1 for it in items if it["keep"] == KEEP_ALL)
    n_one = sum(1 for it in items if it["keep"] == KEEP_ONE)
    other = {"the tokens of every item counted before the first pass": 3}
    for p in ORDER:
        z = (sizes or {}).get(p)
        if z:
            other[f"{p}: {z['passes']:,} whole passes, {z['tokens'] / 1e6:.1f} million tokens at {TOKENS_A_SECOND:,} a second (at most {PART_MINUTES[p]} min)"] = \
                min(PART_MINUTES[p], round(z["tokens"] / TOKENS_A_SECOND / 60))
    return {"round": RESULTS, "episodes": 0, "prompts": 0, "items": {p: by.get(p, 0) for p in ORDER}, "items_in_all": len(items), "sizes": sizes,
            "kept_states": {"five layers": n_all, "layer 22": n_one}, "states_megabytes": round((n_all * len(LAYERS) + n_one) * 3584 * 2 / 2**20),
            "other_minutes": other}
