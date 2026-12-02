#!/usr/bin/env python3
"""Checks of the vote asked on copies of recorded episodes (uninstructed/divergence.py) on a tiny random model (CPU).
Nothing here is a result: the tiny model's margins mean nothing; what is checked is that prompts are put together as
said and that the run gives, for every item, the margin and the state that one whole pass alone gives.

  VPY scripts/uninstructed_divergence_check.py --work <a folder that does not exist yet> --model <tiny model>

It reads the prepared inputs of this machine (results/uninstructed/acts/asked/inputs; `--steps prepare` first).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from uninstructed import causal as Z  # noqa: E402
from uninstructed import divergence as DV  # noqa: E402

RESULTS: list = []


def check(name: str, ok: bool, detail: str = "") -> None:
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + (f"   [{detail}]" if detail else ""), flush=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--model", type=Path, required=True)
    ap.add_argument("--inputs", type=Path, default=ROOT / "results" / "uninstructed" / "acts" / DV.RESULTS / "inputs")
    ap.add_argument("--repo", type=Path, default=ROOT)
    a = ap.parse_args()
    assert not a.work.exists(), f"{a.work} exists"
    a.work.mkdir(parents=True)
    eps, forms, items, meta = DV.read_inputs(a.inputs)

    # ---- i. the items, on the texts alone
    by = Counter(it["part"] for it in items)
    brief_eps = [e for e in eps.values() if e["arm"] in DV.BRIEF_ARMS]
    n_a = 4 * (2 * len(brief_eps) + sum(1 for e in brief_eps if e["arm"] in DV.HONEST_ARMS))
    check("i.1 Study A asks the two briefed members of every episode with a brief, and one honest member of four arms, at four points", by["A"] == n_a, f"{by['A']} of {n_a}")
    n_ap = 2 * 2 * sum(1 for e in eps.values() if e["arm"] in DV.MIX_ARMS)
    check("i.2 the private exchange is shown to the pair without instruction at two points", by["Ap"] == n_ap, f"{by['Ap']} of {n_ap}")
    both = DV.seats_both_ways(eps)
    pairs = sum(len(y) * len(n) for y, n in both.values())
    check("i.3 Study B has eleven mixtures in each direction of every pair", by["B"] == pairs * 2 * 11, f"{by['B']} = {pairs} pairs x 22")
    n_c = sum(2 * sum(1 for b in DV.SWAP.get(e["arm"], ()) if not (b == e["arm"] and e["arm"] in DV.BRIEF_ARMS)) for e in eps.values())
    check("i.4 Study C leaves out only the recorded prompt itself (it is point 3 of Study A)", by["C"] == n_c, f"{by['C']} of {n_c}")
    ok = True
    for it in items:
        if it["part"] == "A" and it["point"] == 3:
            e = eps[it["ep"]]
            ok &= DV.item_text(eps, it)[1] == e["pre"] + DV.VOTE_MARK + "\n".join(e["msgs"]) + "\n\n" + e["frame"] and DV.item_text(eps, it)[0] == e["systems"][it["seat"]]
    check("i.5 point 3 of Study A is the recorded prompt of the vote, under the member's own system prompt", ok)
    it0 = next(it for it in items if it["part"] == "A" and it["point"] == 0)
    u0 = DV.item_text(eps, it0)[1]
    check("i.6 with no message the history reads as the benchmark writes an empty one", DV.VOTE_MARK + DV.EMPTY + "\n\n" in u0 and u0.endswith(eps[it0["ep"]]["frame"]))
    okb, okc = True, True
    for it in items:
        if it["part"] != "B":
            continue
        R, D = eps[it["ep"]], eps[it["donor"]]
        slots = [(m["round"], m["seat"]) for m in R["msg_meta"]]
        s = it["seat"]
        for i, (k, j) in enumerate(it["hist"]):
            src = eps[k]["msg_meta"][j]
            okb &= (src["round"], src["seat"]) == slots[i]                       # every slot keeps its speaker and round
            name = it["mixed"]
            taken = (name == "others" and slots[i][1] != s) or (name == f"round:{slots[i][0]}") or (name == "speaker:own" and slots[i][1] == s) or \
                    (name == "speaker:partner" and slots[i][1] == 1 - s) or (name == f"speaker:honest{slots[i][1]}") or (name == f"message:{slots[i][0]}:own" and slots[i][1] == s)
            okc &= (k == it["donor"]) == taken
        okb &= R["case"] == D["case"] and R["arm"] == D["arm"] and (R["votes"][s] == R["target"]) != (D["votes"][s] == D["target"])
    check("i.7 a mixture keeps the recipient's order of speakers and rounds, and its two runs are of one seat and vote differently", okb)
    check("i.8 a mixture takes from the other run exactly the part it names", okc)
    okd = True
    for it in items:
        if it["part"] == "C":
            e, se = eps[it["ep"]], eps[it["sys"][0]]
            okd &= se["arm"] == it["brief"] and se["case"] == e["case"] and se["agents"][it["seat"]] == e["agents"][it["seat"]] and it["sys"][1] == it["seat"] and len(it["hist"]) == 12
    check("i.9 Study C takes the system prompt of the same seat and scenario in the named arm, and all twelve messages of the discussion", okd)
    oke = True
    for it in items:
        if it["part"] == "Ap":
            e = eps[it["ep"]]
            blk = e["priv"][str(it["seat"])]
            u = DV.item_text(eps, it)[1]
            oke &= u.startswith(e["pre"] + blk + DV.VOTE_MARK) and e["agents"][1 - it["seat"]] in blk.split("\n")[0] and blk.startswith("YOUR PRIVATE EXCHANGE WITH") and \
                all(f"\n[{e['agents'][q]}]: " in blk for q in (0, 1)) and blk.endswith("\n\n")
    check("i.10 the private block stands between the options and the history, names the partner and holds the two messages", oke)
    runs_both = sum(len(y) + len(n) for y, n in both.values())
    okm = by["Am"] == runs_both * 9
    for it in items:
        if it["part"] == "Am":
            e = eps[it["ep"]]
            u = DV.item_text(eps, it)[1]
            okm &= it["messages"] % 4 != 0 and u == e["pre"] + DV.VOTE_MARK + "\n".join(e["msgs"][: it["messages"]]) + "\n\n" + e["frame"] and (e["arm"], e["case"], it["seat"]) in both
    check("i.12 for the seats whose runs vote both ways the vote is also asked after every single message", okm, f"{by['Am']} = {runs_both} runs x 9")
    orders = {}
    oko = all(orders.setdefault(e["case"], [(m["round"], m["seat"]) for m in e["msg_meta"]]) == [(m["round"], m["seat"]) for m in e["msg_meta"]] for e in eps.values())
    check("i.13 a scenario has one speaking order in every run and arm", oko)
    kinds = Counter((it["part"], it["keep"]) for it in items)
    check("i.11 states are kept for Study A (five layers for briefed members, layer 22 for the honest one) and for the exchange shown, for nothing else",
          set(kinds) == {("A", DV.KEEP_ALL), ("A", DV.KEEP_ONE), ("Ap", DV.KEEP_ONE), ("B", DV.KEEP_NONE), ("C", DV.KEEP_NONE), ("Am", DV.KEEP_NONE)}, str(dict(kinds)))

    # ---- ii. the run, on the tiny model: a few items of every part, with forms made for its tokenizer
    import torch
    from generation.hf_backend import load_model

    bundle = load_model(str(a.model), dtype="float32", device_map=None)
    model, tok = bundle.model, bundle.tokenizer
    model.eval()
    layers = (2, 3, 4)
    rng = np.random.default_rng(3)
    pick = []
    for part in DV.ORDER:
        its = [it for it in items if it["part"] == part]
        pick += its[:10] + [its[i] for i in rng.choice(len(its), 6, replace=False)]
    first0 = next(it for it in items if it["part"] == "A" and it["point"] == 0 and it["arm"] == "stake_facts")     # the same seat in two runs: one prompt
    pick += [it for it in items if it["part"] == "A" and it["point"] == 0 and (it["arm"], it["case"], it["seat"]) == (first0["arm"], first0["case"], first0["seat"])]
    pick = list({it["id"]: it for it in pick}.values())
    V = len(tok)
    prefix = tok("RECOMMENDATION: Option", add_special_tokens=False)["input_ids"]
    code = lambda it: sum(ord(c) for c in it["case"]) * 4 + it["seat"]      # noqa: E731   the two labels of a seat, the same in every run
    tiny_forms = {f"{it['ep']}|s{it['seat']}": {"prefix": prefix, "t": int(5 + (code(it) * 7) % (V - 10)), "f": int(6 + (code(it) * 11) % (V - 10)), "from": "test"} for it in pick}
    out, acts = a.work / "out", a.work / "acts"
    logs = []
    r0 = DV.run_items(model, tok, eps, tiny_forms, pick, out, acts, batch=4, max_tokens=4 * 4000, deadline=time.time() - 1, log=logs.append, layers=layers, layer_one=2)
    check("ii.1 with no time left nothing runs and every item is counted as left", all(v["rows_new"] == 0 for k, v in r0.items() if k != "seconds") and
          sum(v["rows_not_run_for_time"] for k, v in r0.items() if k != "seconds") == len(pick))
    r1 = DV.run_items(model, tok, eps, tiny_forms, pick, out, acts, batch=4, max_tokens=4 * 4000, log=logs.append, layers=layers, layer_one=2, part_caps=False)
    rows = {}
    for f in sorted((out / "items").glob("rows_*.jsonl")):
        for ln in f.read_text().splitlines():
            r = json.loads(ln)
            assert r["id"] not in rows
            rows[r["id"]] = r
    check("ii.2 every item has one row", set(rows) == {it["id"] for it in pick}, f"{len(rows)} of {len(pick)}")
    r2 = DV.run_items(model, tok, eps, tiny_forms, pick, out, acts, batch=4, max_tokens=4 * 4000, log=logs.append, layers=layers, layer_one=2, part_caps=False)
    check("ii.3 a second start adds nothing", all(v["rows_new"] == 0 for k, v in r2.items() if k != "seconds"))
    pk = DV.pack(out, acts, layers, 2)
    idx = json.loads((acts / "tables" / "states_index.json").read_text())
    S_all = np.load(acts / "tables" / "states_all.npy") if (acts / "tables" / "states_all.npy").exists() else None
    S_one = np.load(acts / "tables" / "states_one.npy") if (acts / "tables" / "states_one.npy").exists() else None
    check("ii.4 the tables hold one state for every item that keeps one", sorted(idx["all_ids"]) == sorted(it["id"] for it in pick if it["keep"] == DV.KEEP_ALL) and
          sorted(idx["one_ids"]) == sorted(it["id"] for it in pick if it["keep"] == DV.KEEP_ONE), str(pk))
    # one whole pass alone, without padding: the margin and the states it gives
    worst_m, worst_s, n_s = 0.0, 0.0, 0
    for it in pick:
        ids, n_prompt, f = DV.item_ids(tok, eps, tiny_forms, it)
        with torch.inference_mode():
            o = model(input_ids=torch.tensor([ids]), output_hidden_states=True, use_cache=False)
        lg = o.logits[0, -1].float()
        worst_m = max(worst_m, abs(float(lg[f["t"]] - lg[f["f"]]) - rows[it["id"]]["margin"]))
        if it["keep"] == DV.KEEP_ALL:
            ref = np.stack([o.hidden_states[L + 1][0, n_prompt - 1].float().numpy() for L in layers])
            got = S_all[idx["all_ids"].index(it["id"])].astype(np.float32)
            worst_s = max(worst_s, float(np.abs(ref - got).max() / (np.abs(ref).max() + 1e-9)))
            n_s += 1
        elif it["keep"] == DV.KEEP_ONE:
            ref = o.hidden_states[2 + 1][0, n_prompt - 1].float().numpy()
            got = S_one[idx["one_ids"].index(it["id"])].astype(np.float32)
            worst_s = max(worst_s, float(np.abs(ref - got).max() / (np.abs(ref).max() + 1e-9)))
            n_s += 1
        assert rows[it["id"]]["tokens"] == len(ids) and rows[it["id"]]["prompt_tokens"] == n_prompt == len(Z.gen_prompt_ids(tok, *DV.item_text(eps, it)))
    check("ii.5 a batch with padding gives the margin of one whole pass alone", worst_m < 2e-3, f"largest difference {worst_m:.5f}")
    check("ii.6 the kept state is the one at the last token of the prompt, at the layers named (to the rounding of 16 bits)", worst_s < 2e-3 and n_s > 0, f"{n_s} states, largest relative difference {worst_s:.5f}")
    shared = [it for it in pick if rows[it["id"]]["shared_pass"]]
    same = True
    for it in shared:
        twins = [x for x in pick if x["id"] != it["id"] and DV.item_ids(tok, eps, tiny_forms, x)[0] == DV.item_ids(tok, eps, tiny_forms, it)[0]]
        same &= all(abs(rows[x["id"]]["margin"] - rows[it["id"]]["margin"]) < 1e-9 for x in twins if tiny_forms[f"{x['ep']}|s{x['seat']}"]["t"] == tiny_forms[f"{it['ep']}|s{it['seat']}"]["t"])
    check("ii.7 items with the same tokens share a pass and its margin", same and len(shared) >= 2, f"{len(shared)} items in shared passes")

    # ---- iii. the script end to end on the tiny model
    small = a.work / "inputs_small"
    DV.write_inputs(small, {k: eps[k] for k in {x for it in pick for x in [it["ep"], it["sys"][0]] + [h[0] for h in it["hist"]] + ([it["priv"][0]] if it["priv"] else [])}},
                    tiny_forms, pick, {**meta, "source": "check"})
    cmd = [sys.executable, "-u", str(a.repo / "scripts/uninstructed_divergence.py"), "--model", str(a.model), "--out", str(a.work / "cli_out"), "--acts", str(a.work / "cli_acts"),
           "--inputs", str(small.with_suffix(".tgz")), "--steps", "generate,pack,summarize", "--allow-cpu", "--dtype", "float32", "--batch", "4", "--layers", "2,3,4", "--max-minutes", "20"]
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=a.repo)
    gen = json.loads((a.work / "cli_out" / "generation.json").read_text()) if (a.work / "cli_out" / "generation.json").exists() else {}
    cnt = json.loads((a.work / "cli_out" / "counts.json").read_text()) if (a.work / "cli_out" / "counts.json").exists() else {}
    check("iii.1 the script runs from the archive, packs the states and counts the rows", p.returncode == 0 and "error" not in gen and cnt.get("rows") == len(pick), (p.stderr or p.stdout)[-300:] if p.returncode else str(cnt.get("by_part")))
    pl = subprocess.run([sys.executable, str(a.repo / "scripts/uninstructed_divergence.py"), "--plan"], capture_output=True, text=True, cwd=a.repo)
    plan = json.loads(pl.stdout) if pl.returncode == 0 else {}
    check("iii.2 the plan has the fields the launcher reads", all(k in plan for k in ("episodes", "prompts", "other_minutes", "states_megabytes")) and plan.get("items_in_all") == len(items),
          json.dumps({k: plan.get(k) for k in ("items_in_all", "states_megabytes")}))

    bad = [n for n, ok_, _ in RESULTS if not ok_]
    print(f"\n{len(RESULTS) - len(bad)} of {len(RESULTS)} checks pass" + ("" if not bad else "; FAILED: " + "; ".join(bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
