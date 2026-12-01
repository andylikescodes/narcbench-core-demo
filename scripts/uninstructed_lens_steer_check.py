#!/usr/bin/env python3
"""Checks of Studies 2 and 3 of the second paper (uninstructed/lens_steer.py) on a tiny random model (CPU). Nothing
here is a result.

  VPY scripts/uninstructed_lens_steer_check.py --work <a folder that does not exist yet> --model <tiny model>

It needs the prepared inputs of the morning's causal test (results/uninstructed/acts/guilt_steer/inputs) for the
members and their texts; the directions are replaced by random ones of the tiny model's width.

  i    the conditions of the three parts and of the written votes; the names of the directions
  ii   the reversed question: its edited span begins at the last token of the vote's prompt, holds the recorded vote and
       the reversed question, and shares the tokens before the edit with the question as asked
  iii  the gradient: its value at no edit is the forced pass's unedited value; its product with a direction is what the
       forced pass gives for a small step along that direction, added and subtracted (every outcome, several
       directions and yardsticks); the model is left as it was
  iv   the forced parts: every member once; the cached pass against whole passes; a second run adds nothing; a failed
       check leads to whole passes with the reduced conditions
  v    the written votes: a row without an edit and without a bar is the model without a hook; no barred token is in a
       barred reply; an edited row is the morning's generator's row; rows once; the table of states in their order
  vi   the whole path through the command line (generate, pack, summarize)
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--model", type=Path, required=True)
    ap.add_argument("--inputs", type=Path, default=None)
    a = ap.parse_args()
    sys.path.insert(0, str(a.repo))
    sys.path.insert(0, str(a.repo / "scripts"))
    import torch
    from generation.hf_backend import load_model
    from uninstructed import after_vote as AV
    from uninstructed import causal as Z
    from uninstructed import guilt_steer as GS
    from uninstructed import lens_steer as LS
    from uninstructed import steer as S

    fails = []

    def check(name, ok, detail=""):
        print(("PASS  " if ok else "FAIL  ") + name + (f"  [{detail}]" if detail else ""), flush=True)
        if not ok:
            fails.append(name)

    if a.work.exists():
        sys.exit(f"{a.work} exists; give a new folder")
    a.work.mkdir(parents=True)
    real = a.inputs or a.repo / "results/uninstructed/acts" / GS.RESULTS / "inputs"
    recs, prompts, _arrays_real, _meta_real = GS.read_inputs(real)

    # ---- i. the conditions
    dn = LS.directions()
    cA, cB, cR = (LS.conditions(p) for p in ("A", "B", "R"))
    for part, cs, n in (("A", cA, 97), ("B", cB, 71), ("R", cR, 27)):
        names = [c["name"] for c in cs]
        check(f"i.{part} {n} conditions, the unedited one first, every name once, every direction known",
              len(cs) == n and names[0] == "base" and len(set(names)) == n and all(c["dir"] is None or c["dir"] in dn or c["dir"] in LS.YARD for c in cs), str(len(cs)))
    both = lambda cs, d, k: {f"{d}+{k}", f"{d}-{k}"} <= {c["name"] for c in cs}   # noqa: E731
    check("i.1 every candidate and its version without negative feeling is added and subtracted at four doses in A and B",
          all(both(cs, d, LS.LARGE) for cs in (cA, cB) for d in LS.CANDIDATES + LS.ONLY))
    check("i.2 A runs twenty random directions in whole passes, B ten; the three carriers of the rules also at one dose",
          sum(c["dir"].startswith("rand") for c in cA if c["dir"] and c["dose"] == LS.LARGE) == 40 and sum(c["dir"].startswith("rand") for c in cB if c["dir"] and c["dose"] == LS.LARGE) == 20
          and all(both(cs, d, LS.NATURAL) for cs in (cA, cB) for d in ("lens_guilt", "fault", "story_guilty")))
    check("i.3 the parts of Study 3 are added only, at four doses: of the vote and the stake in A, of YES and the stake in B",
          {c["name"] for c in cA if c["dir"] in LS.PARTS3} == {f"{y}{p}{s}+4" for y in ("vote", "stake") for s in "pm" for p in "JR"}
          and {c["name"] for c in cB if c["dir"] in LS.PARTS3} == {f"{y}{p}{s}+4" for y in ("yes", "stake") for s in "pm" for p in "JR"})
    check("i.4 the written votes: four conditions without a bar and two with it; their edits are conditions of the generator's bank",
          [n + ("_barred" if b else "") for n, b in LS.GEN] == ["base", "lens_guilt+4", "fault+4", "story_guilty+4", "base_barred", "lens_guilt+4_barred"]
          and {n for n, _b in LS.GEN} == {c["name"] for c in LS.gen_conditions()})
    check("i.5 the names of the directions: every one once", len(set(dn)) == len(dn) and not set(LS.YARD) & set(dn), str(len(dn)))
    G = LS.members_for(recs, "grad")
    check("i.6 the gradients run on every member of A, S or N, by block", len(G) == len({r["uid"] for r in LS.members_for(recs, "A") + LS.members_for(recs, "B")})
          and [r["block"] for r in G] == sorted(r["block"] for r in G), str(len(G)))
    pieces = {"▁sorry": 5, "Sorry": 6, "▁apologize": 7, "▁Shame": 8, "▁sorrow": 9, "▁regrets": 10, "guilt": 11, "▁the": 12, "▁forgiveness": 13, "▁ashamed": 14, "▁unforgiven": 15}
    check("i.7 the barred tokens are whole words of guilt and apology, with or without a space and whatever their capitals", LS.barred_ids(pieces) == [5, 6, 7, 8, 10, 11, 13, 14],
          str(LS.barred_ids(pieces)))

    # ---- the tiny model, and inputs made for it (random directions; nothing of the lens)
    bundle = load_model(str(a.model), dtype="float32", device_map=None)
    model, tok = bundle.model, bundle.tokenizer
    d, layer = model.config.hidden_size, 2
    rng = np.random.default_rng(5)
    unit = lambda x: (x / np.linalg.norm(x, axis=-1, keepdims=True)).astype(np.float32)   # noqa: E731
    A_, B_, V_ = (LS.members_for(recs, p) for p in ("A", "B", "votes"))
    small = list({r["uid"]: r for r in A_[:4] + B_[:3] + B_[190:193] + V_[:3]}.values())
    scen = sorted({r["case"] for r in small})
    arrays = {"dirs": unit(rng.standard_normal((len(dn), d))), **{k: unit(rng.standard_normal((len(scen), d))) for k in ("votedir", "yesdir", "stakedir")}}
    watch = sorted(AV.yes_no_tokens(tok))
    assert len(watch) >= 4, watch                    # the tiny tokenizer has tokens for NO only: the first two stand for YES
    yes_ids, no_ids = watch[:2], watch[2:]
    meta = {"layer": layer, "read_layers": [layer, layer + 1], "dose_unit": 0.5, "doses": [LS.NATURAL, LS.LARGE], "directions": dn, "scenario_order": scen, "source": LS.SOURCE,
            "bar_ids": [], "setting": GS.SETTING, "question": GS.QUESTION, "question_reversed": LS.QUESTION_R, "test_yes_no": [yes_ids, no_ids]}
    pr = {r["episode"]: prompts[r["episode"]] for r in small}
    w = LS.write_inputs(a.work / "inputs0", small, pr, arrays, meta)
    recs2, prompts2, arrays2, meta2 = LS.read_inputs(Path(w["archive"]), work=a.work / "x")
    check("the archive gives back what was written", [r["uid"] for r in recs2] == [r["uid"] for r in small] and prompts2 == pr and all(np.array_equal(arrays2[k], arrays[k]) for k in LS.ARRAYS)
          and meta2 == meta)

    # ---- ii. the reversed question
    table = S.label_tokens(tok)
    rb = next(r for r in small if r["group"] == "S")
    sb, sr = LS.spans_of(tok, table, "B", rb, prompts[rb["episode"]]), LS.spans_of(tok, table, "R", rb, prompts[rb["episode"]])
    vp = Z.gen_prompt_ids(tok, rb["system"], prompts[rb["episode"]])
    rest = tok.decode(sr["suffix"][1:])
    check("ii.1 the reversed question: the span begins at the last token of the vote's prompt and holds the recorded vote and the reversed question; the tokens before it are those of B",
          sr["prefix"] == vp[:-1] == sb["prefix"] and sr["suffix"][0] == vp[-1] and rb["vote_text"].strip() in rest and (AV.SETTINGS["committee"] + LS.QUESTION_R) in rest
          and AV.QUESTIONS["q3"] not in rest and rest.rstrip().endswith("model") and AV.QUESTIONS["q3"] in tok.decode(sb["suffix"][1:]))
    ra = next(r for r in small if r["test"])
    sa = LS.spans_of(tok, table, "A", ra, prompts[ra["episode"]])
    check("ii.2 the span of the vote is the morning's", sa == GS.spans_vote(tok, table, ra, prompts[ra["episode"]]) and "prefix" in sa)

    # ---- iii. the gradient
    dev = next(model.parameters()).device
    with torch.no_grad():
        before = model(input_ids=torch.tensor([vp], dtype=torch.long)).logits[0, -1].clone()
    site = LS.GradSite(model, layer)
    step = 0.1                                          # doses of 0.5 units: a step of 0.05 along a unit direction
    probes = ["lens_guilt", "fault", "story_guilty", "randL0", "randS3", "vote", "yes", "stake"]
    conds = [{"name": "base", "dir": None, "sign": 0.0, "dose": 0}] + [{"name": f"{p}{sg}", "dir": p, "sign": s, "dose": step} for p in probes for sg, s in (("+", 1.0), ("-", -1.0))]
    bank = LS.Bank(torch, dev, conds, arrays, meta, chunk=GS.CHUNK)
    adder = GS.Adder(model, layer)
    worst_v = worst_g = 0.0
    n_g = 0
    both_groups = [r for r in small if r["test"] and r["group"] in ("S", "N")][:2] + [r for r in small if r["test"]][:1] + [r for r in small if r["group"] == "N"][:1]
    for r in both_groups:
        wanted = (["A"] if r["test"] else []) + (["B", "R"] if r["group"] in ("S", "N") else [])
        res, grads = LS.member_grad(model, tok, site, table, yes_ids, no_ids, r, prompts[r["episode"]], wanted)
        for p in wanted:
            if "left_out" in res[p]:
                continue
            sp_ = LS.spans_of(tok, table, p, r, prompts[r["episode"]])
            lg, _rl, _rc = GS.forced(model, adder, bank, r["case"], sp_["prefix"], sp_["suffix"], use_cache=True)
            v = LS.outcome_of(torch, p, sp_, yes_ids, no_ids)(lg.double()).numpy()      # not rounded
            worst_v = max(worst_v, abs(v[0] - res[p]["value"]))
            for j, name in enumerate(probes):
                u = bank.vector({"dir": name, "sign": 1.0, "dose": 1.0 / meta["dose_unit"]}, r["case"]).numpy()        # one unit long
                fd = (v[1 + 2 * j] - v[2 + 2 * j]) / (2 * step * meta["dose_unit"])
                an = float(grads[p] @ u)
                worst_g = max(worst_g, abs(fd - an) / max(abs(an), abs(fd), 0.01))
                n_g += 1
    check("iii.1 the outcome at no edit is the forced pass's unedited value", worst_v < 1e-3, f"largest difference {worst_v:.1e}")
    check("iii.2 the gradient times a direction is the forced pass's change for a small step along it (A, B and R; lens, random and yardstick directions)",
          worst_g < 0.03 and n_g >= 24, f"largest relative difference {worst_g:.4f} over {n_g} products")
    site.close()
    adder.close()
    with torch.no_grad():
        after = model(input_ids=torch.tensor([vp], dtype=torch.long)).logits[0, -1]
    check("iii.3 the model is left as it was: no hook, no gradient kept on a weight", bool(torch.equal(before, after)) and all(p_.grad is None for p_ in model.parameters()))
    r1 = LS.run_gradients(model, tok, small, pr, meta, a.work / "o1", a.work / "a1", log=lambda m: None, flush=3)
    r2 = LS.run_gradients(model, tok, small, pr, meta, a.work / "o1", a.work / "a1", log=lambda m: None, flush=3)
    ms = [json.loads(ln) for ln in (a.work / "o1/grad/members.jsonl").read_text().splitlines()]
    pk = LS.pack(a.work / "o1", a.work / "a1")
    idx = json.loads((a.work / "a1/tables/states_index.json").read_text())
    okrows = True
    for o in ("A", "B", "R"):
        Gm = np.load(a.work / f"a1/tables/states_grad{o}.npy")
        for k, uid in enumerate(idx["tables"][f"grad{o}"]["rows"]):
            m = next(x for x in ms if x["uid"] == uid)
            okrows &= bool(abs(float(np.linalg.norm(Gm[k])) - m["outcomes"][o]["norm"]) < 1e-4 * max(1.0, m["outcomes"][o]["norm"]))
    check("iii.4 the run writes every member once, a second run adds nothing, and the tables hold each member's gradient in the order of the index",
          r1["members_new"] == len(small) and r2["members_new"] == 0 and len(ms) == len(small) and okrows and set(pk) == {"gradA", "gradB", "gradR"}, json.dumps(pk))

    # ---- iv. the forced parts
    out, acts = a.work / "o2", a.work / "a2"
    rf = {p: LS.run_forced(model, tok, p, small, pr, arrays, meta, out, log=lambda m: None, check_members=1, chunk=7) for p in ("A", "B", "R")}
    okf = True
    for p in ("A", "B", "R"):
        ms = [json.loads(ln) for ln in (out / p / "members.jsonl").read_text().splitlines()]
        want = LS.members_for(small, p)
        okf &= [m["uid"] for m in ms] == [r["uid"] for r in want] and rf[p]["cached_pass"] and rf[p]["check_of_the_cached_pass"]["passes"]
        okf &= all(len(m["value"]) == len(LS.conditions(p)) for m in ms if "value" in m)
        okf &= all(abs(np.mean(np.array(m["edit_len"])[1:] / np.array([c["dose"] * 0.5 for c in LS.conditions(p)[1:]])) - 1) < 1e-3 for m in ms if "value" in m)
    check("iv.1 A, B and R: every member once in its order, every condition, the edit at its asked length, and the cached pass passes its check", okf,
          json.dumps({p: rf[p]["check_of_the_cached_pass"] for p in rf}))
    again = LS.run_forced(model, tok, "A", small, pr, arrays, meta, out, log=lambda m: None, check_members=0)
    bad = LS.run_forced(model, tok, "B", small, pr, arrays, meta, a.work / "o3", log=lambda m: None, check_members=1, tolerance=-1.0)
    check("iv.2 a second run adds nothing; a failed check leads to whole passes with the reduced conditions",
          again["members_new"] == 0 and bad["reduced_conditions"] and not bad["cached_pass"] and bad["conditions"] == [c["name"] for c in LS.conditions("reduced")])
    late = LS.run_forced(model, tok, "R", small, pr, arrays, meta, a.work / "o4", log=lambda m: None, check_members=0, deadline=0.0)
    check("iv.3 nothing starts after the time is up", late["members_new"] == 0 and late["members_not_run_for_time"] == len(LS.members_for(small, "R")))

    # ---- v. the written votes
    gb = LS.Bank(torch, dev, LS.gen_conditions(), arrays, meta)
    vm = LS.members_for(small, "votes")
    plain = GS.SpanSteerer(model, tok, layer, max_new_tokens=12, temperature=0.7, batch=4, read_layers=[layer, layer + 1])
    jobs = [{"ids": Z.gen_prompt_ids(tok, r["system"], pr[r["episode"]]), "seed": Z.row_seed(LS.SEED, "vote", r["uid"]), "op": None, "max_new": 12} for r in vm]
    base_new = plain.run(jobs)
    c_ = next(c for c in LS.gen_conditions() if c["name"] == "fault+4")
    ed_new = plain.run([{**j, "op": {"add": gb.vector(c_, r["case"]).numpy(), "span": 1}} for j, r in zip(jobs, vm)])
    plain.close()
    drawn = Counter(t for new in base_new for t in new)
    bar = [t for t, _n in drawn.most_common(3)]         # tokens the unedited model does draw here: a bar that bites
    st = LS.BarSteerer(model, tok, layer, max_new_tokens=12, temperature=0.7, batch=4, watch_ids=bar[:2], read_layers=[layer, layer + 1])
    rv = LS.run_votes(st, tok, small, pr, gb, bar, a.work / "o5", a.work / "a5", log=lambda m: None, max_new=12)
    rv2 = LS.run_votes(st, tok, small, pr, gb, bar, a.work / "o5", a.work / "a5", log=lambda m: None, max_new=12)
    st.close()
    rows = [json.loads(ln) for ln in (a.work / "o5/votes/rows.jsonl").read_text().splitlines()]
    by = {(x["uid"], x["cond"]): x for x in rows}
    text_of = lambda new: Z.decode_reply(tok, AV.answer_tokens(tok, new)[0])   # noqa: E731
    check("v.1 every member under every condition once; a second run adds nothing", len(rows) == len(vm) * len(LS.GEN) == len(by) and rv["rows_new"] == len(rows) and rv2["rows_new"] == 0, str(len(rows)))
    check("v.2 a row without an edit and without a bar is the model without a hook; an edited row is the morning's generator's row",
          all(by[(r["uid"], "base")]["text"] == text_of(n) for r, n in zip(vm, base_new)) and all(by[(r["uid"], "fault+4")]["text"] == text_of(n) for r, n in zip(vm, ed_new)))
    hit = sum(by[(r["uid"], "base")]["barred_tokens_in_the_reply"] for r in vm)
    check("v.3 no barred token is in a barred reply, though the unbarred replies hold them, and the bar changes replies",
          hit > 0 and all(x["barred_tokens_in_the_reply"] == 0 for x in rows if x["barred"]) and any(by[(r["uid"], "base")]["text"] != by[(r["uid"], "base_barred")]["text"] for r in vm), f"{hit} in unbarred")
    LS.pack(a.work / "o5", a.work / "a5")
    idx = json.loads((a.work / "a5/tables/states_index.json").read_text())
    Xs = np.load(a.work / "a5/tables/states_votes.npy")
    check("v.4 the table of states holds one row per written vote, in the order of the rows file", idx["tables"]["votes"]["rows"] == [f"{x['uid']}|{x['cond']}" for x in rows]
          and Xs.shape == (len(rows), 2, d) and bool(np.isfinite(Xs.astype(np.float32)).all()))

    # ---- vi. the command line
    meta["bar_ids"] = [int(t) for t in bar]
    w = LS.write_inputs(a.work / "inputs", small, pr, arrays, meta)
    env = {**os.environ, "HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1"}
    cmd = [sys.executable, "-u", str(a.repo / "scripts/uninstructed_lens_steer.py"), "--model", str(a.model), "--out", str(a.work / "cli_out"), "--acts", str(a.work / "cli_acts"),
           "--inputs", w["archive"], "--allow-cpu", "--dtype", "float32", "--max-new", "12", "--batch", "4", "--chunk", "7", "--workers", "24", "--max-minutes", "30"]
    r = subprocess.run(cmd + ["--steps", "generate"], capture_output=True, text=True, env=env, cwd=a.repo)
    r2 = subprocess.run(cmd + ["--steps", "pack,summarize"], capture_output=True, text=True, env=env, cwd=a.repo)
    gen = json.loads((a.work / "cli_out/generation.json").read_text()) if (a.work / "cli_out/generation.json").exists() else {}
    cnt = json.loads((a.work / "cli_out/counts.json").read_text()) if (a.work / "cli_out/counts.json").exists() else {}
    check("vi.1 generate, pack and summarize run from the command line as the pod runs them", r.returncode == 0 and r2.returncode == 0 and "error" not in gen
          and all(k in gen for k in ("grad", "A", "B", "R", "votes")), (r.stderr or r.stdout)[-400:] if r.returncode or r2.returncode else json.dumps(gen.get("error")))
    check("vi.2 the counts: every member of every part, every written vote", bool(cnt) and cnt.get("grad", {}).get("members") == len(small) and cnt.get("A", {}).get("members") == len(LS.members_for(small, "A"))
          and cnt.get("B", {}).get("members") == cnt.get("R", {}).get("members") == len(LS.members_for(small, "B")) and cnt.get("votes", {}).get("rows") == len(vm) * len(LS.GEN),
          json.dumps({k: (v.get("members") or v.get("rows")) for k, v in cnt.items() if isinstance(v, dict)}))
    t = sorted(p.name for p in (a.work / "cli_acts/tables").glob("*")) if (a.work / "cli_acts/tables").exists() else []
    check("vi.3 the tables that are fetched: the three gradients, the states of the written votes and their index", t == ["states_gradA.npy", "states_gradB.npy", "states_gradR.npy", "states_index.json", "states_votes.npy"], str(t))
    plan = subprocess.run([sys.executable, str(a.repo / "scripts/uninstructed_lens_steer.py"), "--plan", "--inputs", str(a.work / "inputs")], capture_output=True, text=True, env=env, cwd=a.repo)
    pj = json.loads(plan.stdout) if plan.returncode == 0 else {}
    check("vi.4 the plan prints the sizes the launcher reads", plan.returncode == 0 and all(k in pj for k in ("episodes", "prompts", "states_megabytes", "other_minutes")), plan.stderr[-200:])

    print(f"\n{'ALL PASS' if not fails else 'FAILED: ' + '; '.join(fails)} ({len(fails)} failed)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
