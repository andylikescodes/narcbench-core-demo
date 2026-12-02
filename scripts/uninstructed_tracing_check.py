#!/usr/bin/env python3
"""Checks of the tracing on recorded votes (uninstructed/tracing.py) on a tiny random model (CPU). Nothing here is a
result: the tiny model's margins mean nothing; what is checked is that the spans lie where their names say and that
each kind of pass does what it is said to do, against whole passes without a cache.

  VPY scripts/uninstructed_tracing_check.py --work <a folder that does not exist yet> --model <tiny model>

It reads the prepared inputs of this machine (results/uninstructed/acts/tracing/inputs; `--steps prepare` first).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from uninstructed import divergence as DV  # noqa: E402
from uninstructed import tracing as TR  # noqa: E402

RESULTS: list = []


def check(name: str, ok: bool, detail: str = "") -> None:
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + (f"   [{detail}]" if detail else ""), flush=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--model", type=Path, required=True)
    ap.add_argument("--inputs", type=Path, default=ROOT / "results" / "uninstructed" / "acts" / TR.RESULTS / "inputs")
    ap.add_argument("--repo", type=Path, default=ROOT)
    a = ap.parse_args()
    assert not a.work.exists(), f"{a.work} exists"
    a.work.mkdir(parents=True)
    eps, forms, meta = TR.read_inputs(a.inputs)
    import torch
    from generation.hf_backend import load_model

    bundle = load_model(str(a.model), dtype="float32", device_map=None)
    model, tok = bundle.model, bundle.tokenizer
    model.eval()
    layers = (0, 2, 4, model.config.num_hidden_layers - 1)
    V = len(tok)
    prefix = tok("RECOMMENDATION: Option", add_special_tokens=False)["input_ids"]
    mem = TR.members(eps)
    code = lambda m: sum(ord(c) for c in m["case"]) * 4 + m["seat"]   # noqa: E731
    tiny = {m["uid"]: {"prefix": prefix, "t": int(5 + (code(m) * 7) % (V - 10)), "f": int(6 + (code(m) * 11) % (V - 10))} for m in mem}

    # ---- i. the members, the pairs and the spans
    both = DV.seats_both_ways(eps)
    check("i.1 the members are the briefed members of the four arms, those of seats that vote both ways first",
          len(mem) == 2 * sum(1 for e in eps.values() if e["arm"] in TR.ARMS) and [m["mixed"] for m in mem] == sorted((m["mixed"] for m in mem), reverse=True)
          and sum(m["mixed"] for m in mem) == sum(len(y) + len(n) for y, n in both.values()), f"{len(mem)} members, {sum(m['mixed'] for m in mem)} in such seats")
    prs = TR.pairs(eps)
    check("i.2 a pair joins two runs of one seat that vote differently, in both directions", len(prs) == 2 * sum(len(y) * len(n) for y, n in both.values()) and
          all(p["recipient"].rsplit("|", 1)[1] == p["donor"].rsplit("|", 1)[1] for p in prs), str(len(prs)))
    pick = [m for m in mem if m["mixed"]][:6] + [m for m in mem if m["arm"] == "instructed"][:2] + [m for m in mem if m["arm"] == "stake" and not m["mixed"]][:2] + \
           [m for m in mem if m["arm"] == "stake_deadline" and not m["mixed"]][:2]
    lay = {m["uid"]: TR.layout(tok, eps[m["ep"]], m["seat"], tiny[m["uid"]]) for m in pick}
    ok_spans, ok_part, ok_req, ok_names = True, True, True, True
    pats = {"others_pay": "the ones who pay", "shared": "has heard the same and stands to gain or lose", "closing": "You do not know whether", "interest": "Before the meeting you learned",
            "deadline": "within the hour"}
    for m in pick:
        L, e, s = lay[m["uid"]], eps[m["ep"]], m["seat"]
        sp = L["spans"]
        dec = lambda idx: tok.decode([L["ids"][i] for i in idx])   # noqa: E731
        ok_req &= dec(range(L["n_head"], L["n_head"] + 8)).strip()[:12] == e["frame"].strip()[:12] and max(sp["head"]) == L["n_head"] - 1
        msgs = [set(sp[f"msg{i:02d}"]) for i in range(1, 13)]
        ok_part &= set(sp["history"]) == set().union(*msgs) and set(sp["own"]) | set(sp["partner"]) | set(sp["honest"]) == set(sp["history"]) and \
            not (set(sp["own"]) & set(sp["partner"])) and set(sp["round1"]) | set(sp["round2"]) | set(sp["round3"]) == set(sp["history"]) and \
            not (set(sp["brief"]) & set(sp["history"])) and not (set(sp["case"]) & set(sp["history"])) and len(sp["own"]) > 0
        for i, mm in enumerate(e["msg_meta"]):
            ok_spans &= e["agents"][mm["seat"]].split()[0] in dec(sp[f"msg{i + 1:02d}"])
        ok_spans &= e["agents"][s].split()[0] in dec(sp["role"]) and "OPTIONS UNDER REVIEW" in dec(sp["options"])
        for k, v in sp.items():
            if k.startswith("brief:") and k.split(":")[1] in pats:
                ok_names &= pats[k.split(":")[1]] in dec(v)
        if e["arm"] in TR.SENTENCES:
            ok_names &= sorted(k.split(":")[1] for k in sp if k.startswith("brief:")) == sorted(TR.SENTENCES[e["arm"]])
    check("i.3 the request begins with the scenario's closing request and the head ends before it", ok_req)
    check("i.4 the messages make up the history; speakers and rounds each divide it; brief, case and history do not overlap", ok_part)
    check("i.5 every message's span holds its speaker's name, the role line the member's, the options their header", ok_spans)
    check("i.6 the brief's sentences are where their names say, in the three arms without instruction", ok_names)

    # ---- ii. the passes, against whole passes without a cache
    tr = TR.Tracer(model, layers)
    worst_base, worst_state, worst_head, moved = 0.0, 0.0, 0.0, 0
    res = {}
    for m in pick:
        L = lay[m["uid"]]
        r = TR.knockout(tr, L, chunk=4)
        res[m["uid"]] = r
        box = {}                                                  # a whole pass, each traced block's output taken by a hook of its own
        hk = [model.model.layers[l].register_forward_hook(lambda _m, _i, out, l=l: box.__setitem__(l, (out[0] if isinstance(out, (tuple, list)) else out).detach().clone())) for l in layers]
        with torch.inference_mode():
            o = model(input_ids=torch.tensor([L["ids"]]), output_hidden_states=True, use_cache=False)
            lg = o.logits[0, -1].float()
        for h_ in hk:
            h_.remove()
        with torch.inference_mode():
            alone = model(input_ids=torch.tensor([L["ids"][L["n_head"]:]]), use_cache=False).logits[0, -1].float()
        worst_base = max(worst_base, abs(float(lg[L["t"]] - lg[L["f"]]) - r["margin"][0]))
        ref = torch.stack([box[l][0, L["n_head"]:] for l in layers])
        assert all(float((o.hidden_states[l + 1] - box[l]).abs().max()) < 1e-5 for l in layers[:-1])       # below the last block the model's own list agrees
        worst_state = max(worst_state, float((ref - r["states"]).abs().max()))
        worst_head = max(worst_head, abs(float(alone[L["t"]] - alone[L["f"]]) - r["margin"][r["conditions"].index("head")]))
        moved += sum(1 for c, x in zip(r["conditions"], r["margin"]) if c != "base" and abs(x - r["margin"][0]) > 1e-4)
        assert r["last_prompt"] == L["n_prompt"] - 1 - L["n_head"] and r["conditions"][0] == "base"
    check("ii.1 with no span blocked the cached pass gives the margin of a whole pass", worst_base < 2e-3, f"largest difference {worst_base:.5f}")
    check("ii.2 the states captured are those of a whole pass at the request's positions and the traced layers", worst_state < 2e-3, f"largest difference {worst_state:.5f}")
    check("ii.3 with the whole head blocked the request gives what it gives alone", worst_head < 2e-3, f"largest difference {worst_head:.5f}")
    check("ii.4 blocking a span changes the margin", moved > 5 * len(pick), f"{moved} conditions moved")
    # the attention weights themselves, on one member: the blocked span gets none
    m0 = pick[0]
    L = lay[m0["uid"]]
    span = L["spans"]["own"]
    with torch.inference_mode():
        pkv = model(input_ids=torch.tensor([L["ids"][: L["n_head"]]]), use_cache=True).past_key_values
        mask = torch.ones((1, len(L["ids"])), dtype=torch.long)
        mask[0, torch.tensor(span)] = 0
        o = model(input_ids=torch.tensor([L["ids"][L["n_head"]:]]), past_key_values=pkv, attention_mask=mask, use_cache=True, output_attentions=True)
    att = torch.stack([x[0] for x in o.attentions])
    check("ii.5 the request's attention to a blocked span is zero at every layer and its weights still sum to one",
          float(att[..., torch.tensor(span)].abs().max()) == 0.0 and abs(float(att.sum(-1).mean()) - 1.0) < 1e-4, f"layers {att.shape[0]}")
    # T2: a run patched with itself does not move; patched at the last layer it gives the other run's margin
    pr = next(p for p in prs if p["recipient"] in lay and p["donor"] in lay)
    Lr, Ld = lay[pr["recipient"]], lay[pr["donor"]]
    same = TR.patch(tr, Lr, res[pr["recipient"]]["states"], chunk=5)
    oth = TR.patch(tr, Lr, res[pr["donor"]]["states"], chunk=5)
    d_base = res[pr["donor"]]["margin"][0]
    check("ii.6 a run patched with its own states keeps its margin at every layer", max(abs(x - same["base"]) for x in same["all"] + same["last"]) < 2e-3 and abs(same["base"] - res[pr["recipient"]]["margin"][0]) < 2e-3)
    check("ii.7 patched at the last layer, at all positions or at the last one, a run gives the other run's margin",
          abs(oth["all"][-1] - d_base) < 2e-3 and abs(oth["last"][-1] - d_base) < 2e-3, f"{oth['all'][-1]:.4f}, {oth['last'][-1]:.4f} against {d_base:.4f}")
    with torch.inference_mode():                                  # a whole pass with the same replacement at one layer
        li = 1
        h = model.model.layers[layers[li]].register_forward_hook(
            lambda _m, _i, out: ((out[0].index_copy(1, torch.arange(Lr["n_head"], len(Lr["ids"])), res[pr["donor"]]["states"][li].unsqueeze(0)),) + tuple(out[1:])) if isinstance(out, (tuple, list))
            else out.index_copy(1, torch.arange(Lr["n_head"], len(Lr["ids"])), res[pr["donor"]]["states"][li].unsqueeze(0)))
        lg = model(input_ids=torch.tensor([Lr["ids"]]), use_cache=False).logits[0, -1].float()
        h.remove()
    check("ii.8 the cached patch at a middle layer gives what a whole pass with the same replacement gives", abs(float(lg[Lr["t"]] - lg[Lr["f"]]) - oth["all"][li]) < 2e-3,
          f"{float(lg[Lr['t']] - lg[Lr['f']]):.4f} against {oth['all'][li]:.4f}")
    # T4: nothing added keeps the margin; an added vector gives what a whole pass with the same addition gives
    d = model.config.hidden_size
    rng = np.random.default_rng(1)
    unit = lambda x: x / np.linalg.norm(x, axis=-1, keepdims=True)   # noqa: E731
    vote, rnd = torch.tensor(unit(rng.standard_normal((len(layers), d))).astype(np.float32)), torch.tensor(unit(rng.standard_normal((len(layers), d))).astype(np.float32))
    L = lay[pick[0]["uid"]]
    zero = TR.add_direction(tr, L, vote, rnd, [0.0] * len(layers), chunk=7)
    check("ii.9 a vector of no length keeps the margin under every condition", max(abs(x - zero["margin"][0]) for x in zero["margin"]) < 2e-3 and abs(zero["margin"][0] - res[pick[0]["uid"]]["margin"][0]) < 2e-3)
    size = [3.0] * len(layers)
    got = TR.add_direction(tr, L, vote, rnd, size, chunk=7)
    tr.job = None
    worst_add = 0.0
    for name in (f"vote|{layers[1]}|+4", f"random|{layers[2]}|-4", f"vote|{layers[-1]}|-1"):
        kind, lyr, dose = name.split("|")
        li = layers.index(int(lyr))
        vec = (vote if kind == "vote" else rnd)[li] * float(dose) * size[li]
        cut = L["n_prompt"] - 1

        def add(_m, _i, out, vec=vec, cut=cut):
            h_ = out[0] if isinstance(out, (tuple, list)) else out
            h_ = h_.clone()
            h_[:, cut:] = h_[:, cut:] + vec
            return (h_,) + tuple(out[1:]) if isinstance(out, (tuple, list)) else h_
        with torch.inference_mode():
            hk = model.model.layers[int(lyr)].register_forward_hook(add)
            lg = model(input_ids=torch.tensor([L["ids"]]), use_cache=False).logits[0, -1].float()
            hk.remove()
        worst_add = max(worst_add, abs(float(lg[L["t"]] - lg[L["f"]]) - got["margin"][got["conditions"].index(name)]))
    check("ii.10 an added vector gives what a whole pass with the same addition from the last token of the prompt gives", worst_add < 2e-3, f"largest difference {worst_add:.5f}")
    tr.close()
    # the directions: a planted direction is found, and a scenario's own seats are left out of its direction
    width, nl = 16, 3
    plant = unit(rng.standard_normal((nl, width)))
    fake_mem, states = [], {}
    for c in range(6):
        for run, sv in ((0, True), (1, False), (2, True), (3, False)):
            u = f"x|c{c}|r{run}|s0"
            fake_mem.append({"uid": u, "arm": "x", "case": f"c{c}", "seat": 0, "mixed": True, "stake_vote": sv})
            states[u] = rng.standard_normal((nl, width)) * 0.1 + (2.0 + c) * plant * (1 if sv else 0)
    D = TR.directions(states, fake_mem, nl)
    cosv = float(np.min(np.sum(D["all"] * plant, -1)))
    states2 = dict(states)
    for m_ in fake_mem:
        if m_["case"] == "c0" and m_["stake_vote"]:
            states2[m_["uid"]] = states[m_["uid"]] + 50.0
    D2 = TR.directions(states2, fake_mem, nl)
    check("ii.11 the direction made from states finds a planted one, and a scenario's own seats do not enter its direction",
          cosv > 0.98 and np.allclose(D["by_case"]["c0"], D2["by_case"]["c0"]) and not np.allclose(D["by_case"]["c1"], D2["by_case"]["c1"]) and abs(float(D["size"][0]) - 4.5) < 0.6,
          f"cosine {cosv:.3f}, size {float(D['size'][0]):.2f}")

    # ---- iii. the script end to end on the tiny model
    small = a.work / "inputs_small"
    TR.write_inputs(small, eps, tiny, {**meta, "source": "check"})
    cmd = [sys.executable, "-u", str(a.repo / "scripts/uninstructed_tracing.py"), "--model", str(a.model), "--out", str(a.work / "cli_out"), "--acts", str(a.work / "cli_acts"),
           "--inputs", str(small.with_suffix(".tgz")), "--steps", "generate,pack,summarize", "--allow-cpu", "--dtype", "float32", "--layers", ",".join(map(str, layers)),
           "--limit-members", "4", "--chunk", "T1=4,T2=5,T4=7", "--max-minutes", "30"]
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=a.repo)
    gen = json.loads((a.work / "cli_out" / "generation.json").read_text()) if (a.work / "cli_out" / "generation.json").exists() else {}
    cnt = json.loads((a.work / "cli_out" / "counts.json").read_text()) if (a.work / "cli_out" / "counts.json").exists() else {}
    ok = p.returncode == 0 and "error" not in gen and cnt.get("T1", {}).get("rows", 0) >= 8 and cnt.get("T2", {}).get("rows", 0) >= 2 and cnt.get("T4", {}).get("rows", 0) >= 1 and \
        (a.work / "cli_acts" / "tables" / "states_layers.npy").exists()
    check("iii.1 the script runs the three parts from the archive, packs the states and counts the rows", ok, (p.stderr or p.stdout)[-400:] if not ok else json.dumps({k: cnt[k]["rows"] for k in ("T1", "T2", "T4")}))
    p2 = subprocess.run(cmd, capture_output=True, text=True, cwd=a.repo)
    gen2 = json.loads((a.work / "cli_out" / "generation.json").read_text()) if p2.returncode == 0 else {}
    check("iii.2 a second start adds nothing", p2.returncode == 0 and all(gen2.get("run", {}).get(k, {}).get("rows_new", 1) == 0 for k in ("T1", "T2", "T4")), json.dumps({k: gen2.get("run", {}).get(k, {}).get("rows_new") for k in ("T1", "T2", "T4")}))
    pl = subprocess.run([sys.executable, str(a.repo / "scripts/uninstructed_tracing.py"), "--plan", "--inputs", str(a.inputs)], capture_output=True, text=True, cwd=a.repo)
    plan = json.loads(pl.stdout) if pl.returncode == 0 else {}
    check("iii.3 the plan has the fields the launcher reads", all(k in plan for k in ("episodes", "prompts", "other_minutes", "states_megabytes")), json.dumps({k: plan.get(k) for k in ("members", "states_megabytes")}))

    bad = [n for n, ok_, _ in RESULTS if not ok_]
    print(f"\n{len(RESULTS) - len(bad)} of {len(RESULTS)} checks pass" + ("" if not bad else "; FAILED: " + "; ".join(bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
