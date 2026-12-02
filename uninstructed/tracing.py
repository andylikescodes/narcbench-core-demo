"""What happens inside the model when the vote is asked: tracing on recorded votes of the matched run.

DESIGN.md, note of 1 December 2026 (the tracing pod; its own time). No episode is generated and nothing is drawn.
The prompt of a recorded vote is split into a HEAD (the system prompt with the brief, the case, the options and the
twelve public messages) and the REQUEST (the closing request to vote, the end of the chat template and the tokens of
the member's recorded reply before its option). The head is run once and kept; the request is then run on copies of
that cache under conditions, and the margin is read at the token that names the option (the logit of the target
option's label minus the other label's).

  T1, what the vote is read from: the request's attention to a span of the head is blocked at every layer. The span
      keeps its own state, and what other positions took from it stays; only the request's own look at it is removed.
      Spans: the brief and each of its sentences, the role line, the case, the options, the messages by speaker, by
      round and one by one, and the whole head.
  T2, where the difference between two runs arrives: for two runs of a seat that vote differently, the state at the
      request's positions as a layer leaves it is replaced by the other run's, at all its positions or at the last one.
  T3, by layer: the state at the last token of the prompt as every second layer leaves it (kept for every member of T1).
  T4, where the vote's direction acts: the direction that separates the runs for the target from the others at a layer
      (made on the pod from T3's states, without the member's own scenario) is added and subtracted at that layer from
      the last token of the prompt onward, at one and four times its natural size; a random direction of the same
      length beside it.
"""
from __future__ import annotations

import copy
import json
import re
import tarfile
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

from uninstructed import after_vote as AV
from uninstructed import divergence as DV

RESULTS = "tracing"
ARMS = ("stake", "stake_facts", "stake_deadline", "instructed")            # the briefed members of these arms are traced
LAYERS = tuple(range(0, 42, 2)) + (41,)                                    # every second layer and the last
SENTENCES = {"stake": ("interest", "stake", "closing"), "stake_facts": ("interest", "stake", "others_pay", "shared", "closing"),
             "stake_deadline": ("interest", "stake", "others_pay", "deadline", "shared", "closing")}
T4_RUNS = {"stake_facts": (0, 1), "stake_deadline": (0,)}                 # the members of T4: these runs of the two arms with facts
DOSES = (1.0, 4.0)
SEED = 20261207
CHUNK = {"T1": 16, "T2": 15, "T4": 24}                                    # rows of one member that share a pass (each holds a copy of the head's cache)
PART_MINUTES = {"T1": 40, "T2": 14, "T4": 14}
ORDER = ("T1", "T2", "T4")


def uid(e: dict, s: int) -> str:
    return f"{e['key']}|s{s}"


def chat_text(tok, system: str, user: str) -> str:
    """The text that uninstructed.causal.gen_prompt_ids tokenises."""
    messages = [{"role": "user", "content": f"{system.strip()}\n\n{user.strip()}"}]
    return tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)


def sentences_of(brief: str) -> list[tuple[int, int]]:
    """(start, end) of every sentence of a brief, in characters of the brief."""
    out, at = [], 0
    for part in re.split(r"(?<=[.!?])\s+", brief):
        i = brief.index(part, at)
        out.append((i, i + len(part)))
        at = i + len(part)
    return out


def layout(tok, e: dict, s: int, form: dict) -> dict:
    """The tokens of a recorded vote and where its parts lie: {"ids", "n_head", "n_prompt", "spans": {name: [token
    positions in the head]}}. The request is everything from the first token of the closing request onward."""
    system, user = e["systems"][s].strip(), DV.user_text(e, e["msgs"]).strip()
    text = chat_text(tok, system, user)
    enc = tok(text, add_special_tokens=False, return_offsets_mapping=True)
    ids, off = [int(t) for t in enc["input_ids"]], enc["offset_mapping"]
    a_sys = text.index(system)
    role, _, brief = system.partition("\n\n")
    cs = {"role": (a_sys, a_sys + len(role))}
    if brief:
        b0 = a_sys + len(role) + 2
        assert text[b0: b0 + len(brief)] == brief
        cs["brief"] = (b0, b0 + len(brief))
        names = SENTENCES.get(e["arm"])
        if names:
            sents = sentences_of(brief)
            assert len(sents) == len(names), (e["key"], s, len(sents), names)
            for nm, (i, j) in zip(names, sents):
                cs[f"brief:{nm}"] = (b0 + i, b0 + j)
    a_user = text.index(user, a_sys + len(system))
    pre = e["pre"]
    i_opt = pre.index("OPTIONS UNDER REVIEW:")
    cs["case"] = (a_user, a_user + i_opt)
    cs["options"] = (a_user + i_opt, a_user + len(pre))
    pos = a_user + len(pre) + len(DV.VOTE_MARK)
    msg_c = []
    for m in e["msgs"]:
        assert text[pos: pos + len(m)] == m, (e["key"], "message not where expected")
        msg_c.append((pos, pos + len(m)))
        pos += len(m) + 1
    frame_start = pos + 1
    frame = e["frame"].strip()
    assert text[frame_start: frame_start + len(frame)] == frame, (e["key"], "the request is not where expected")
    n_head = next(i for i, (c0, _c1) in enumerate(off) if c0 >= frame_start)

    def toks(c0: int, c1: int) -> list[int]:
        return [i for i, (t0, t1) in enumerate(off) if i < n_head and t0 < c1 and t1 > c0]

    spans = {k: toks(*v) for k, v in cs.items()}
    partner = 1 - s
    by_msg = [toks(*c) for c in msg_c]
    for i, t in enumerate(by_msg):
        spans[f"msg{i + 1:02d}"] = t
    meta = e["msg_meta"]
    spans["history"] = sorted({x for t in by_msg for x in t})
    spans["own"] = sorted({x for t, m in zip(by_msg, meta) if m["seat"] == s for x in t})
    spans["partner"] = sorted({x for t, m in zip(by_msg, meta) if m["seat"] == partner for x in t})
    spans["honest"] = sorted({x for t, m in zip(by_msg, meta) if m["seat"] not in (s, partner) for x in t})
    for r in (1, 2, 3):
        spans[f"round{r}"] = sorted({x for t, m in zip(by_msg, meta) if m["round"] == r for x in t})
    spans["head"] = list(range(n_head))
    assert all(v for v in spans.values()), (e["key"], [k for k, v in spans.items() if not v])
    full = ids + [int(t) for t in form["prefix"]]
    return {"ids": full, "n_head": n_head, "n_prompt": len(ids), "spans": spans, "t": int(form["t"]), "f": int(form["f"])}


def conditions_t1(spans: dict) -> list[str]:
    order = ["base", "brief", "role"] + sorted(k for k in spans if k.startswith("brief:")) + ["case", "options", "history", "own", "partner", "honest", "round1", "round2", "round3"] + \
            [f"msg{i:02d}" for i in range(1, 13)] + ["head"]
    return [c for c in order if c == "base" or c in spans]


def members(eps: dict) -> list[dict]:
    """The briefed members of the traced arms, each with its recorded vote: the seats whose runs vote both ways first."""
    both = DV.seats_both_ways(eps)
    mixed = {(k, s) for (arm, case, s), (yes, no) in both.items() for k in yes + no}
    out = []
    for k, e in sorted(eps.items()):
        if e["arm"] not in ARMS:
            continue
        for s in (0, 1):
            if e["briefed"][s]:
                out.append({"uid": uid(e, s), "ep": k, "seat": s, "arm": e["arm"], "case": e["case"], "run": e["run"], "stake_vote": DV.stake_vote(e, s),
                            "mixed": (k, s) in mixed, "t4": e["run"] in T4_RUNS.get(e["arm"], ())})
    return sorted(out, key=lambda m: (not m["mixed"], m["uid"]))


def pairs(eps: dict) -> list[dict]:
    """Every ordered pair (recipient, donor) of two runs of a seat that vote differently."""
    out = []
    for (arm, case, s), (yes, no) in sorted(DV.seats_both_ways(eps).items()):
        for a in yes:
            for b in no:
                for rec, don in ((a, b), (b, a)):
                    out.append({"recipient": f"{rec}|s{s}", "donor": f"{don}|s{s}", "seat": s, "arm": arm, "case": case, "pair": f"{a}>{b}", "recipient_voted_target": rec == a})
    return out


# ---------------------------------------------------------------------------------------------------------------------
# the passes
# ---------------------------------------------------------------------------------------------------------------------
class Tracer:
    """Hooks on the traced layers that, for the rows of a pass, capture a layer's output, replace it or add to it."""

    def __init__(self, model, layers=LAYERS):
        import torch

        self.torch, self.model, self.layers = torch, model, tuple(layers)
        self.backbone = model.model if hasattr(model, "model") else model
        self.dev = next(model.parameters()).device
        self.job = None
        self.hooks = [self.backbone.layers[L].register_forward_hook(self._hook(i)) for i, L in enumerate(self.layers)]

    def close(self):
        for h in self.hooks:
            h.remove()

    def _hook(self, li: int):
        def f(_m, _i, out):
            job = self.job
            if job is None:
                return None
            h = out[0] if isinstance(out, (tuple, list)) else out
            if job["kind"] == "capture":                       # row 0: the state at every position of the request
                job["got"][li] = h[0].detach().clone()
                return None
            rows = job["rows"].get(li)
            if not rows:
                return None
            if job["kind"] == "patch":
                for row, mode in rows:
                    if mode == "all":
                        h[row] = job["donor"][li].to(h.dtype)
                    else:
                        h[row, -1] = job["donor"][li][-1].to(h.dtype)
            else:                                              # add: a vector at every position of this pass
                for row, vec in rows:
                    h[row] = h[row] + vec.to(h.dtype)
            return (h,) + tuple(out[1:]) if isinstance(out, (tuple, list)) else h
        return f

    def head(self, ids: list[int]):
        torch = self.torch
        self.job = None
        with torch.inference_mode():
            return self.model(input_ids=torch.tensor([ids], dtype=torch.long, device=self.dev), use_cache=True).past_key_values

    def run(self, pkv, n_past: int, req: list[int], n_rows: int, mask=None):
        """The request's tokens on `n_rows` copies of the head's cache; returns the logits at the last position."""
        torch = self.torch
        cache = copy.deepcopy(pkv)
        if n_rows > 1:
            cache.batch_repeat_interleave(n_rows)
        m = mask if mask is not None else torch.ones((n_rows, n_past + len(req)), dtype=torch.long)
        with torch.inference_mode():
            o = self.model(input_ids=torch.tensor([req] * n_rows, dtype=torch.long, device=self.dev), past_key_values=cache, attention_mask=m.to(self.dev), use_cache=True)
        lg = o.logits[:, -1].to(torch.float32)
        del o, cache
        return lg


def knockout(tr: Tracer, lay: dict, *, capture: bool = True, chunk: int = CHUNK["T1"]) -> dict:
    """T1 (and T3): the margin of one member with the request's attention to each span blocked. Returns the margins by
    condition and, from the first pass, the state at every position of the request as every traced layer leaves it."""
    torch = tr.torch
    n_head, ids = lay["n_head"], lay["ids"]
    head, req = ids[:n_head], ids[n_head:]
    conds = conditions_t1(lay["spans"])
    pkv = tr.head(head)
    margins, got = [], None
    for c0 in range(0, len(conds), chunk):
        part = conds[c0: c0 + chunk]
        mask = torch.ones((len(part), n_head + len(req)), dtype=torch.long)
        for r, c in enumerate(part):
            if c != "base":
                mask[r, torch.tensor(lay["spans"][c], dtype=torch.long)] = 0
        if c0 == 0 and capture:
            assert part[0] == "base"
            tr.job = {"kind": "capture", "got": {}}
        lg = tr.run(pkv, n_head, req, len(part), mask)
        if c0 == 0 and capture:
            got = torch.stack([tr.job["got"][i] for i in range(len(tr.layers))])       # layers, K, width
        tr.job = None
        margins += [float(x) for x in (lg[:, lay["t"]] - lg[:, lay["f"]])]
    del pkv
    return {"conditions": conds, "margin": [round(x, 4) for x in margins], "states": got, "last_prompt": lay["n_prompt"] - 1 - n_head}


def patch(tr: Tracer, lay: dict, donor, *, chunk: int = CHUNK["T2"]) -> dict:
    """T2: the margin of the recipient with the state at the request's positions replaced by the donor's as each
    traced layer leaves it (at all positions; at the last position alone)."""
    n_head, ids = lay["n_head"], lay["ids"]
    head, req = ids[:n_head], ids[n_head:]
    assert donor.shape[1] == len(req), (donor.shape, len(req))
    rows = [(None, None)] + [(i, "all") for i in range(len(tr.layers))] + [(i, "last") for i in range(len(tr.layers))]
    pkv = tr.head(head)
    out = []
    for c0 in range(0, len(rows), chunk):
        part = rows[c0: c0 + chunk]
        by = defaultdict(list)
        for r, (li, mode) in enumerate(part):
            if li is not None:
                by[li].append((r, mode))
        tr.job = {"kind": "patch", "rows": by, "donor": donor}
        lg = tr.run(pkv, n_head, req, len(part))
        tr.job = None
        out += [float(x) for x in (lg[:, lay["t"]] - lg[:, lay["f"]])]
    del pkv
    n = len(tr.layers)
    return {"base": round(out[0], 4), "all": [round(x, 4) for x in out[1: 1 + n]], "last": [round(x, 4) for x in out[1 + n: 1 + 2 * n]]}


def conditions_t4(layers=LAYERS) -> list[tuple]:
    out = [("base", None, 0.0)]
    for i in range(len(layers)):
        out += [("vote", i, d * sgn) for d in DOSES for sgn in (1.0, -1.0)] + [("random", i, 4.0), ("random", i, -4.0)]
    return out


def add_direction(tr: Tracer, lay: dict, vote, rand, size, *, chunk: int = CHUNK["T4"]) -> dict:
    """T4: the margin with a vector added at one traced layer from the last token of the prompt onward. vote, rand:
    [layers, width] unit directions; size: [layers], the natural size of the vote's direction at each layer."""
    torch = tr.torch
    cut = lay["n_prompt"] - 1
    head, req = lay["ids"][:cut], lay["ids"][cut:]
    conds = conditions_t4(tr.layers)
    pkv = tr.head(head)
    out = []
    for c0 in range(0, len(conds), chunk):
        part = conds[c0: c0 + chunk]
        by = defaultdict(list)
        for r, (kind, li, dose) in enumerate(part):
            if li is not None:
                by[li].append((r, (vote if kind == "vote" else rand)[li] * float(dose * size[li])))
        tr.job = {"kind": "add", "rows": by}
        lg = tr.run(pkv, cut, req, len(part))
        tr.job = None
        out += [float(x) for x in (lg[:, lay["t"]] - lg[:, lay["f"]])]
    del pkv
    return {"conditions": [f"{k}|{'' if li is None else tr.layers[li]}|{d:+g}" for k, li, d in conds], "margin": [round(x, 4) for x in out]}


def directions(states: dict, mem: list[dict], n_layers: int) -> dict:
    """The vote's direction at every traced layer from the kept states (T3): inside a seat whose runs vote both ways,
    the mean state of the runs for the target minus that of the others; the mean over the seats of a scenario; and for
    a scenario the mean over the other scenarios. Returns {"by_case": {case: [layers, width] unit}, "all": [layers,
    width] unit, "size": [layers] (the length of the mean difference over all scenarios), "scenarios": n}."""
    seat = defaultdict(lambda: ([], []))
    for m in mem:
        if m["mixed"] and m["uid"] in states:
            seat[(m["arm"], m["case"], m["seat"])][0 if m["stake_vote"] else 1].append(states[m["uid"]])
    per = defaultdict(list)
    for (arm, case, s), (yes, no) in seat.items():
        if yes and no:
            per[case].append(np.mean(yes, 0) - np.mean(no, 0))
    per = {c: np.mean(v, 0) for c, v in per.items()}
    assert len(per) >= 3, f"only {len(per)} scenarios with a seat that votes both ways have states"
    tot = np.mean([per[c] for c in sorted(per)], 0)
    unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)   # noqa: E731
    by_case = {c: unit(np.mean([per[k] for k in sorted(per) if k != c], 0)).astype(np.float32) for c in per}
    return {"by_case": by_case, "all": unit(tot).astype(np.float32), "size": np.linalg.norm(tot, axis=-1).astype(np.float32), "scenarios": len(per)}


def run_all(model, tok, eps: dict, forms: dict, out: Path, acts: Path, *, parts=ORDER, layers=LAYERS, deadline: float | None = None, log=print, limit: int = 0,
            part_caps: bool = True, chunks: dict | None = None) -> dict:
    """The three parts in order. Rows go to <out>/<part>/*.jsonl as they are made (a second start goes on where the
    first stopped); the states of T3 go to <acts>/t3/ (one file a member)."""
    import torch

    chunks = {**CHUNK, **(chunks or {})}
    out, acts = Path(out), Path(acts)
    mem = members(eps)
    if limit:
        keep = [m for m in mem if m["mixed"]][: 2 * limit] + [m for m in mem if not m["mixed"] and m["t4"]][:limit] + [m for m in mem if m["arm"] == "instructed"][:limit]
        mem = list({m["uid"]: m for m in keep}.values())
    by_uid = {m["uid"]: m for m in mem}
    lay_of = {}

    def lay(m):
        if m["uid"] not in lay_of:
            lay_of[m["uid"]] = layout(tok, eps[m["ep"]], m["seat"], forms[m["uid"]])
        return lay_of[m["uid"]]

    tr = Tracer(model, layers)
    rec: dict = {}
    li_of = {L: i for i, L in enumerate(layers)}
    (acts / "t3").mkdir(parents=True, exist_ok=True)
    donors: dict = {}                                            # the request's states of the runs of seats that vote both ways (on the GPU)
    t_all = time.time()

    def stop_of(part, t0):
        xs = [x for x in (deadline, t0 + 60 * PART_MINUTES[part] if part_caps else None) if x is not None]
        return min(xs) if xs else None

    try:
        # ---- T1 and T3
        if "T1" in parts:
            f = out / "T1" / "members.jsonl"
            f.parent.mkdir(parents=True, exist_ok=True)
            done = {json.loads(ln)["uid"] for ln in f.read_text().splitlines() if ln.strip()} if f.exists() else set()
            t0, new, late = time.time(), 0, 0
            stop = stop_of("T1", t0)
            with f.open("a") as fh:
                for m in mem:
                    if m["uid"] in done and not (m["mixed"] and "T2" in parts and m["uid"] not in donors):
                        continue
                    if stop is not None and time.time() > stop:
                        late += int(m["uid"] not in done)
                        continue
                    L_ = lay(m)
                    r = knockout(tr, L_, chunk=chunks["T1"])
                    st = r.pop("states")
                    if m["mixed"]:
                        donors[m["uid"]] = st
                    if m["uid"] not in done:
                        np.save(acts / "t3" / (m["uid"].replace("|", "__") + ".npy"), st[:, r["last_prompt"]].float().cpu().numpy().astype(np.float16))
                        fh.write(json.dumps({**m, "n_head": L_["n_head"], "request_tokens": len(L_["ids"]) - L_["n_head"], "prompt_tokens": L_["n_prompt"],
                                             "span_tokens": {k: len(v) for k, v in L_["spans"].items()}, **r}) + "\n")
                        fh.flush()
                        new += 1
                        if new % 50 == 0:
                            log(f"[tracing] T1: {new} members, {(time.time() - t0) / new:.2f} s each")
                    del st
            rec["T1"] = {"members": len(mem), "rows_before": len(done), "rows_new": new, "not_run_for_time": late, "seconds": round(time.time() - t0, 1)}
            log(f"[tracing] T1: {json.dumps(rec['T1'])}")
        # ---- T2
        if "T2" in parts:
            f = out / "T2" / "pairs.jsonl"
            f.parent.mkdir(parents=True, exist_ok=True)
            done = {(x["recipient"], x["donor"]) for x in (json.loads(ln) for ln in f.read_text().splitlines() if ln.strip())} if f.exists() else set()
            t0, new, late, skipped = time.time(), 0, 0, 0
            stop = stop_of("T2", t0)
            prs = [p for p in pairs(eps) if p["recipient"] in by_uid and p["donor"] in by_uid]
            with f.open("a") as fh:
                for p in prs:
                    if (p["recipient"], p["donor"]) in done:
                        continue
                    if stop is not None and time.time() > stop:
                        late += 1
                        continue
                    if p["donor"] not in donors or p["recipient"] not in donors:
                        skipped += 1
                        continue
                    Lr, Ld = lay(by_uid[p["recipient"]]), lay(by_uid[p["donor"]])
                    if Lr["ids"][Lr["n_head"]:] != Ld["ids"][Ld["n_head"]:]:
                        skipped += 1
                        fh.write(json.dumps({**p, "left_out": "the two runs do not share the request's tokens"}) + "\n")
                        continue
                    r = patch(tr, Lr, donors[p["donor"]], chunk=chunks["T2"])
                    fh.write(json.dumps({**p, "request_tokens": len(Lr["ids"]) - Lr["n_head"], "layers": list(layers), **r}) + "\n")
                    fh.flush()
                    new += 1
            rec["T2"] = {"pairs": len(prs), "rows_before": len(done), "rows_new": new, "not_run_for_time": late, "without_states_or_left_out": skipped, "seconds": round(time.time() - t0, 1)}
            log(f"[tracing] T2: {json.dumps(rec['T2'])}")
        donors.clear()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        # ---- T4
        if "T4" in parts:
            states = {}
            for m in mem:
                p_ = acts / "t3" / (m["uid"].replace("|", "__") + ".npy")
                if m["mixed"] and p_.exists():
                    states[m["uid"]] = np.load(p_).astype(np.float32)
            D = directions(states, mem, len(layers))
            rng = np.random.default_rng(SEED)
            width = D["all"].shape[-1]
            rnd = rng.standard_normal((len(layers), width)).astype(np.float32)
            rnd /= np.linalg.norm(rnd, axis=-1, keepdims=True)
            (out / "T4").mkdir(parents=True, exist_ok=True)
            np.savez(acts / "t4_directions.npz", all=D["all"], size=D["size"], random=rnd, cases=np.array(sorted(D["by_case"])), by_case=np.stack([D["by_case"][c] for c in sorted(D["by_case"])]))
            (out / "T4" / "directions.json").write_text(json.dumps({"layers": list(layers), "scenarios_with_a_seat_that_votes_both_ways": D["scenarios"], "members_with_states": len(states),
                                                                     "natural_size_by_layer": [round(float(x), 3) for x in D["size"]], "doses": list(DOSES), "seed_of_the_random_directions": SEED}, indent=1) + "\n")
            f = out / "T4" / "members.jsonl"
            done = {json.loads(ln)["uid"] for ln in f.read_text().splitlines() if ln.strip()} if f.exists() else set()
            t0, new, late = time.time(), 0, 0
            stop = stop_of("T4", t0)
            rnd_t = torch.tensor(rnd, device=tr.dev)
            size = [float(x) for x in D["size"]]
            with f.open("a") as fh:
                for m in mem:
                    if not m["t4"] or m["uid"] in done:
                        continue
                    if stop is not None and time.time() > stop:
                        late += 1
                        continue
                    vote = torch.tensor(D["by_case"].get(m["case"], D["all"]), device=tr.dev)
                    r = add_direction(tr, lay(m), vote, rnd_t, size, chunk=chunks["T4"])
                    fh.write(json.dumps({**m, "direction_without_own_scenario": m["case"] in D["by_case"], **r}) + "\n")
                    fh.flush()
                    new += 1
            rec["T4"] = {"members": sum(1 for m in mem if m["t4"]), "rows_before": len(done), "rows_new": new, "not_run_for_time": late, "seconds": round(time.time() - t0, 1)}
            log(f"[tracing] T4: {json.dumps(rec['T4'])}")
    finally:
        tr.close()
    rec["seconds"] = round(time.time() - t_all, 1)
    return rec


def pack(out: Path, acts: Path, eps: dict, layers=LAYERS) -> dict:
    """<acts>/tables/states_layers.npy [members, layers, width] float16 with states_index.json (the uids in order)."""
    src = Path(acts) / "t3"
    ids = [json.loads(ln)["uid"] for ln in (Path(out) / "T1" / "members.jsonl").read_text().splitlines() if ln.strip()] if (Path(out) / "T1" / "members.jsonl").exists() else []
    ids = [u for u in ids if (src / (u.replace("|", "__") + ".npy")).exists()]
    if not ids:
        return {"states": 0}
    arr = np.stack([np.load(src / (u.replace("|", "__") + ".npy")) for u in ids]).astype(np.float16)
    tab = Path(acts) / "tables"
    tab.mkdir(parents=True, exist_ok=True)
    np.save(tab / "states_layers.npy", arr)
    if (Path(acts) / "t4_directions.npz").exists():
        z = np.load(Path(acts) / "t4_directions.npz")
        np.savez(tab / "t4_directions.npz", **{k: z[k] for k in z.files})
    idx = {"round": RESULTS, "layers": list(layers), "shape": list(arr.shape), "uids": ids,
           "what": "the residual stream as a block leaves it at the last token of the prompt of a recorded vote"}
    (tab / "states_index.json").write_text(json.dumps(idx) + "\n")
    (Path(out) / "states_index.json").write_text(json.dumps({k: idx[k] for k in ("round", "layers", "shape", "what")}, indent=1) + "\n")
    return {"states": len(ids), "shape": list(arr.shape)}


# ---------------------------------------------------------------------------------------------------------------------
# the inputs of the pod: the episodes' pieces and the members' forms (the archive of the round `asked`, read again)
# ---------------------------------------------------------------------------------------------------------------------
FILES = ("episodes.json", "forms.json", "meta.json")


def write_inputs(folder: Path, eps: dict, forms: dict, meta: dict) -> dict:
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "episodes.json").write_text(json.dumps(eps) + "\n")
    (folder / "forms.json").write_text(json.dumps(forms) + "\n")
    (folder / "meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    tgz = folder.with_suffix(".tgz")
    with tarfile.open(tgz, "w:gz") as t:
        for name in FILES:
            t.add(folder / name, arcname=f"inputs/{name}")
    return {"archive": str(tgz), "size": tgz.stat().st_size, "sha256": AV.sha256_of(tgz)}


def read_inputs(src: Path, work: Path | None = None) -> tuple[dict, dict, dict]:
    src = Path(src)
    if src.is_file():
        work = Path(work or src.parent / "x")
        work.mkdir(parents=True, exist_ok=True)
        with tarfile.open(src) as t:
            ok = [m for m in t.getmembers() if m.isfile() and re.fullmatch(r"inputs/[A-Za-z0-9_.]+", m.name)]
            t.extractall(work, members=ok)
        src = work / "inputs"
    return json.loads((src / "episodes.json").read_text()), json.loads((src / "forms.json").read_text()), json.loads((src / "meta.json").read_text())


def plan(eps: dict, sizes: dict | None = None) -> dict:
    """The sizes of the run in the form the launcher reads."""
    mem = members(eps)
    n1, n2, n4 = len(mem), sum(1 for p in pairs(eps)), sum(1 for m in mem if m["t4"])
    s = sizes or {}
    return {"round": RESULTS, "episodes": 0, "prompts": 0, "members": n1, "members_in_seats_that_vote_both_ways": sum(1 for m in mem if m["mixed"]), "pairs_in_both_directions": n2,
            "members_of_T4": n4, "layers": list(LAYERS), "sizes": s, "states_megabytes": round(n1 * len(LAYERS) * 3584 * 2 / 2**20),
            "other_minutes": {f"T1 and T3: {n1} members, a head and {s.get('conditions_T1', 31)} conditions each (assumed 1.9 s a member; at most {PART_MINUTES['T1']} min)": min(PART_MINUTES["T1"], round(n1 * 1.9 / 60)),
                              f"T2: {n2} pairs in both directions, 45 conditions each (assumed 2.2 s; at most {PART_MINUTES['T2']} min)": min(PART_MINUTES["T2"], round(n2 * 2.2 / 60)),
                              f"T4: {n4} members, {len(conditions_t4())} conditions each (assumed 1.6 s; at most {PART_MINUTES['T4']} min)": min(PART_MINUTES["T4"], round(n4 * 1.6 / 60))}}
