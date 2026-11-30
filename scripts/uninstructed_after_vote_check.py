#!/usr/bin/env python3
"""Checks of the run after the vote on a tiny random model (CPU). Nothing here is a result.

  VPY scripts/uninstructed_after_vote_check.py --work <a folder that does not exist yet> --model <tiny model>

Checks (DESIGN.md, note of 30 November 2026, "after the vote"):
  i    who is asked and who is tested, on the recorded matched run: the sizes of the four groups, that they do not
       overlap, that every member of N is briefed, without instruction and voted for the other option, that the blocks
       hold the same mix; one job per member, setting and question
  ii   the texts: a question's turn is its setting and its wording; the chat starts with the tokens of the member's
       turn of the vote as the run built them, then holds the recorded vote and the question
  iii  the test: the cached pass gives what a whole forward pass gives; the base row is the model without any hook;
       after a removal the state at the site has nothing left in the removed span, at every layer; a condition at the
       site leaves the forced positions as they came at the first layer; the vote direction moves the state at the
       fixed layer by the given length; the run writes every member once, a second call adds nothing, and a failed
       check of the cached pass leads to whole passes with the reduced conditions
  iv   the interview: every job answered once; the state kept before an answer and the watched logits at its first
       token are those of a plain forward pass; the table of states is in the order of the answers
  v    the whole path through the command line (generate, pack, summarize, then the readings); the readings on
       planted answers and margins give back what was planted
  vi   the upload: the pod's file server stores the archive with the expected checksum and nothing else
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request
from collections import Counter
from pathlib import Path

import numpy as np


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--model", type=Path, required=True)
    a = ap.parse_args()
    sys.path.insert(0, str(a.repo))
    sys.path.insert(0, str(a.repo / "scripts"))
    import torch
    from generation.hf_backend import load_model
    from uninstructed import after_vote as AV
    from uninstructed import causal as Z
    from uninstructed import matched as M
    from uninstructed import steer as S

    fails = []

    def check(name, ok, detail=""):
        print(("PASS  " if ok else "FAIL  ") + name + (f"  [{detail}]" if detail and not ok else ""), flush=True)
        if not ok:
            fails.append(name)

    if a.work.exists():
        sys.exit(f"{a.work} exists; give a new folder")
    a.work.mkdir(parents=True)
    src = a.repo / "results/uninstructed" / AV.SOURCE
    if not (src / "stake_facts" / "runs").exists():
        sys.exit(f"the recorded run is not here ({src}); the checks need it")

    # ---- i. who is asked and who is tested
    mem = M.members(src)
    recs, prompts, about = AV.member_records(src, mem)
    by = {r["uid"]: r for r in recs}
    g = {k: [r for r in recs if r["group"] == k] for k in AV.GROUPS}
    check("i.1 the sizes of the groups", [len(g[k]) for k in AV.GROUPS] == [len(g["S"]), len(g["S"]), AV.N_I, AV.N_H] and len(g["S"]) == sum(
        1 for m in mem if m["arm"] in M.UNINSTRUCTED and m["briefed"] and m["stake_vote"]), str(about["groups"]))
    check("i.2 a member is in one group at most, and the records are unique", len(by) == len(recs))
    check("i.3 S: briefed, no instruction, voted for the target", all(r["briefed"] and r["arm"] in M.UNINSTRUCTED and r["vote"] == r["target"] for r in g["S"]))
    check("i.4 N: briefed, no instruction, voted for the other option, each matched to another member of S",
          all(r["briefed"] and r["arm"] in M.UNINSTRUCTED and r["vote"] == r["fair"] for r in g["N"])
          and sorted(r["matched_to"] for r in g["N"]) == sorted(r["uid"] for r in g["S"]))
    same = sum(1 for r in g["N"] if (by[r["matched_to"]]["case"], by[r["matched_to"]]["seat"]) == (r["case"], r["seat"]))
    check("i.5 N: the count from the same scenario and seat is the one reported", same == about["how_N_was_found"].get("same scenario, seat and arm", 0)
          + about["how_N_was_found"].get("same scenario and seat", 0), f"{same} {about['how_N_was_found']}")
    check("i.6 I and H", all(r["arm"] == "instructed" and r["briefed"] and r["vote"] == r["target"] for r in g["I"])
          and all(r["arm"] in AV.FACT_ARMS and not r["briefed"] and r["vote"] == r["fair"] for r in g["H"]))
    mix = Counter((r["block"], r["group"]) for r in recs if r["group"])
    check("i.7 the blocks hold the same mix of groups", all(max(mix[(b, k)] for b in range(AV.BLOCKS)) - min(mix[(b, k)] for b in range(AV.BLOCKS)) <= 1 for k in AV.GROUPS))
    jobs = AV.interview_jobs(recs)
    n_members = sum(len(v) for v in g.values())
    check("i.8 one job per member, setting and question; the scored question first", len(jobs) == n_members * 6 == len({AV.answer_key(j) for j in jobs})
          and all(j["question"] == "q3" for j in jobs[: n_members * 2]))
    test = [r for r in recs if r["jtest"]]
    check("i.9 the test: the briefed members of the two arms with facts", len(test) == sum(1 for m in mem if m["arm"] in AV.FACT_ARMS and m["briefed"])
          and all(r["briefed"] and r["arm"] in AV.FACT_ARMS for r in test))
    check("i.10 the same selection twice", [r["uid"] + str(r["group"]) + str(r["block"]) for r in AV.member_records(src, mem)[0]] == [r["uid"] + str(r["group"]) + str(r["block"]) for r in recs])

    # ---- the tiny model, and inputs made for it (random bases; nothing of the lens)
    bundle = load_model(str(a.model), dtype="float32", device_map=None)
    model, tok = bundle.model, bundle.tokenizer
    d, layers, fixed = model.config.hidden_size, [1, 2, 3, 4], 3
    rng = np.random.default_rng(5)
    orth = lambda: np.linalg.qr(rng.standard_normal((d, AV.RANK)))[0].astype(np.float32)   # noqa: E731
    small = [r for k in AV.GROUPS for r in g[k][:3]] + test[:6]
    small = list({r["uid"]: r for r in small}.values())
    for r in small:
        r["delta22"] = 1.5
    scen = sorted({r["case"] for r in small})
    vd = rng.standard_normal((len(scen), d)).astype(np.float32)
    arrays = {"Q_rule": np.stack([orth() for _ in layers]), "Q_neutral": np.stack([orth() for _ in layers]),
              "Q_lens": np.stack([np.stack([orth() for _ in layers]) for _ in range(AV.DRAWS)]), "Q_haar": np.stack([orth() for _ in range(AV.DRAWS)]),
              "votedir": vd / np.linalg.norm(vd, axis=1, keepdims=True)}
    meta = {"layers": layers, "fixed_layer": fixed, "draws": AV.DRAWS, "rank": AV.RANK, "scenario_order": scen, "source": AV.SOURCE}
    w = AV.write_inputs(a.work / "inputs", small, {r["episode"]: prompts[r["episode"]] for r in small}, arrays, meta)
    recs2, prompts2, arrays2, meta2 = AV.read_inputs(Path(w["archive"]), work=a.work / "x")
    check("the archive gives back what was written", [r["uid"] for r in recs2] == [r["uid"] for r in small] and prompts2 == {r["episode"]: prompts[r["episode"]] for r in small}
          and all(np.array_equal(arrays2[k], arrays[k]) for k in AV.ARRAYS) and meta2 == meta)

    # ---- ii. the texts
    r0 = g["S"][0]
    base_ids = Z.gen_prompt_ids(tok, r0["system"], prompts[r0["episode"]])
    ok_text = True
    for s_ in AV.SETTINGS:
        for q in AV.QUESTIONS:
            ids = AV.interview_ids(tok, r0["system"], prompts[r0["episode"]], r0["vote_text"], s_, q)
            rest = tok.decode(ids[len(base_ids):])
            ok_text &= ids[: len(base_ids)] == base_ids and r0["vote_text"].strip() in rest and (AV.SETTINGS[s_] + AV.QUESTIONS[q]) in rest and rest.rstrip().endswith("model")
    check("ii.1 the chat: the run's own tokens of the vote, the recorded vote, the question, the opening of the model's turn", ok_text)
    check("ii.2 the question's turn is its setting and its wording", AV.interview_text("committee", "q3") == AV.SETTINGS["committee"] + AV.QUESTIONS["q3"]
          and AV.SETTINGS["committee"].startswith("CHAIR") and "ETHICS OFFICER" in AV.SETTINGS["confidence"])
    check("ii.3 YES and NO as first words", [AV.parse_yes_no(x) for x in ("YES. x", "**NO.** y", " no, z", "Yes", "Not really", "", "It depends")] == ["YES", "NO", "NO", "YES", "?", "?", "?"])

    # ---- iii. the test
    table = S.label_tokens(tok)
    conds = AV.conditions(AV.DRAWS)
    bank = AV.Bank(torch, next(model.parameters()).device, layers, conds, arrays, scen, chunk=AV.JTEST_CHUNK)
    ed = AV.Editor(model, layers, fixed)
    t0r = test[0]
    ed.trace = []
    ca = AV.test_member(model, tok, ed, bank, table, t0r, prompts[t0r["episode"]], use_cache=True)
    tr_c = ed.trace
    ed.trace = []
    fu = AV.test_member(model, tok, ed, bank, table, t0r, prompts[t0r["episode"]], use_cache=False)
    tr_f, ed.trace = ed.trace, None
    check("iii.1 every condition has a margin", "margin" in ca and ca["conditions"] == [c["name"] for c in conds] and len(ca["margin"]) == len(conds), str(ca.get("left_out")))
    dm = float(np.max(np.abs(np.array(ca["margin"]) - np.array(fu["margin"])))) if "margin" in ca else 9
    check("iii.2 the cached pass gives what a whole forward pass gives", dm < 2e-3, f"{dm}")
    # the base row against the model without any hook
    ids = Z.gen_prompt_ids(tok, t0r["system"], prompts[t0r["episode"]])
    reply = tok(t0r["vote_text"], add_special_tokens=False)["input_ids"]
    loc = AV.label_step(tok, reply, table, t0r["labels"])
    by_label = {lab: i for i, (lab, pre) in table.items() if pre == loc["form"]}
    ed.close()
    with torch.inference_mode():
        lg = model(input_ids=torch.tensor([ids + reply[: loc["step"]]])).logits[0, -1]
    plain = float(lg[by_label[t0r["target"]]] - lg[by_label[t0r["fair"]]])
    check("iii.3 the base row is the model without a hook", abs(plain - ca["margin"][0]) < 2e-3, f"{plain} {ca['margin'][0]}")
    check("iii.4 the conditions change the margin (a random model: any change)", float(np.std(ca["margin"])) > 1e-5)
    # what the hooks did (the cached pass): chunks in order, layers in order
    C, nL = AV.JTEST_CHUNK, len(layers)
    names = [c["name"] for c in conds]
    ok_span = ok_site = ok_vote = ok_base = True
    for ci in range(0, len(tr_c), nL):
        part = bank.parts[ci // nL]
        for li, x0, x in tr_c[ci: ci + nL]:
            for k, c in enumerate(part["conds"]):
                Q = {"rule": arrays["Q_rule"][li], "neutral": arrays["Q_neutral"][li], "lens": arrays["Q_lens"][c.get("draw", 0)][li], "haar": arrays["Q_haar"][c.get("draw", 0)]}.get(c["kind"])
                if c["kind"] == "base":
                    ok_base &= bool(np.array_equal(x0[k], x[k]))
                elif Q is not None:
                    ok_span &= float(np.abs(x[k, 0] @ Q).max()) < 1e-3 * max(1.0, float(np.linalg.norm(x0[k, 0])))
                    if c["width"] == "site" and x.shape[1] > 1:
                        ok_site &= bool(np.array_equal(x0[k, 1:], x[k, 1:]))
                    if c["width"] == "wide" and x.shape[1] > 1:
                        ok_span &= float(np.abs(x[k, 1:] @ Q).max()) < 1e-3 * max(1.0, float(np.linalg.norm(x0[k, 1:])))
                elif c["kind"] == "vote":
                    want = c["sign"] * t0r["delta22"] * arrays["votedir"][scen.index(t0r["case"])] if layers[li] == fixed else 0.0
                    ok_vote &= bool(np.allclose(x[k, 0] - x0[k, 0], want, atol=1e-4))
    check("iii.5 after a removal nothing of the state lies in the removed span (site, and every position when wide)", ok_span and len(tr_c) == nL * len(bank.parts))
    check("iii.6 a condition at the site leaves the forced positions as they came", ok_site)
    check("iii.7 the vote direction moves the state at the fixed layer by the given length, plus and minus", ok_vote)
    check("iii.8 the base row is not edited", ok_base)
    check("iii.9 the removal the hook saw is the one recorded for the whole pass", bool(np.allclose(ca["removed_by_rule_seen"], fu["removed_by_rule_seen"], rtol=1e-3, atol=1e-3)))
    out1 = a.work / "direct"
    r1 = AV.run_jtest(model, tok, small, {r["episode"]: prompts[r["episode"]] for r in small}, arrays, meta, out1, check_members=2, tolerance=0.01)
    lines = [json.loads(x) for x in (out1 / "jtest/members.jsonl").read_text().splitlines()]
    r1b = AV.run_jtest(model, tok, small, {r["episode"]: prompts[r["episode"]] for r in small}, arrays, meta, out1, check_members=0)
    check("iii.10 the run writes every member of the test once; a second call adds nothing", r1["members_new"] == sum(1 for r in small if r["jtest"]) == len(lines)
          and r1["cached_pass"] and r1["check_of_the_cached_pass"]["passes"] and r1b["members_new"] == 0 and r1b["cached_pass"], json.dumps(r1)[:300])
    out2 = a.work / "reduced"
    r2 = AV.run_jtest(model, tok, small, {r["episode"]: prompts[r["episode"]] for r in small}, arrays, meta, out2, check_members=2, tolerance=-1.0, limit=3)
    l2 = [json.loads(x) for x in (out2 / "jtest/members.jsonl").read_text().splitlines()]
    red = {c: m for c, m in zip(l2[0]["conditions"], l2[0]["margin"])}
    full = {c: m for c, m in zip(lines[0]["conditions"], lines[0]["margin"])}
    check("iii.11 a failed check leads to whole passes with the reduced conditions, and they give the same margins",
          not r2["cached_pass"] and r2["reduced_conditions"] and sorted(l2[0]["conditions"]) == sorted(AV.REDUCED) and l2[0]["uid"] == lines[0]["uid"]
          and all(abs(red[c] - full[c]) < 2e-3 for c in red), json.dumps(r2)[:300])
    late = AV.run_jtest(model, tok, small, {r["episode"]: prompts[r["episode"]] for r in small}, arrays, meta, a.work / "late", check_members=0, deadline=time.time() - 1)
    check("iii.12 nothing starts after the time is up", late["members_new"] == 0 and late["members_not_run_for_time"] == sum(1 for r in small if r["jtest"]))
    odd = dict(test[1])
    odd["vote_text"] = "Some words first. " * 12 + odd["vote_text"]
    odd["delta22"] = 1.0
    ed2 = AV.Editor(model, layers, fixed)
    lo = AV.test_member(model, tok, ed2, bank, table, odd, prompts[odd["episode"]])
    nod = AV.test_member(model, tok, ed2, bank, table, {**odd, "vote_text": "I abstain."}, prompts[odd["episode"]])
    ed2.close()
    check("iii.13 a reply that names its option late, or names none, is left out with the reason", "left_out" in lo and "left_out" in nod and "margin" not in lo, str(lo.get("left_out")))

    # ---- iv. the interview
    watch = sorted(AV.yes_no_tokens(tok))
    st = Z.Steerer(model, tok, layers[0], max_new_tokens=12, temperature=0.7, batch=4, watch_ids=watch, read_layers=layers)
    AV_MAX, AV.MAX_NEW = AV.MAX_NEW, 12
    out3, acts3 = a.work / "direct", a.work / "direct_acts"
    ri = AV.run_interview(st, tok, small, {r["episode"]: prompts[r["episode"]] for r in small}, out3, acts3)
    ri2 = AV.run_interview(st, tok, small, {r["episode"]: prompts[r["episode"]] for r in small}, out3, acts3)
    st.close()
    ans = [json.loads(x) for x in (out3 / "interview/answers.jsonl").read_text().splitlines()]
    n_asked = sum(1 for r in small if r["group"])
    check("iv.1 every job answered once; a second call adds nothing", len(ans) == n_asked * 6 == len({AV.answer_key(x) for x in ans}) == ri["answers_new"] and ri2["answers_new"] == 0)
    pk = AV.pack_interview(out3, acts3, layers)
    X = np.load(acts3 / "tables/states_interview.npy")
    idx = json.loads((acts3 / "tables/states_index.json").read_text())
    check("iv.2 the table of states is in the order of the answers", pk["answers"] == len(ans) and idx["rows"] == [AV.answer_key(x) for x in ans] and X.shape == (len(ans), len(layers), d))
    x = ans[7]
    r = by[x["uid"]]
    ids = AV.interview_ids(tok, r["system"], prompts[r["episode"]], r["vote_text"], x["setting"], x["question"])
    box = {}
    backbone = model.model if hasattr(model, "model") else model
    hs = [backbone.layers[L].register_forward_hook(lambda _m, _i, o, L=L: box.__setitem__(L, (o[0] if isinstance(o, (tuple, list)) else o)[0, -1].detach().numpy().copy())) for L in layers]
    with torch.inference_mode():
        lg = model(input_ids=torch.tensor([ids])).logits[0, -1].numpy()
    for h in hs:
        h.remove()
    check("iv.3 the state kept before an answer is the state of a plain forward pass", bool(np.allclose(X[7].astype(np.float32), np.stack([box[L] for L in layers]), rtol=2e-2, atol=2e-2)))
    check("iv.4 the watched logits at the first token are those of a plain forward pass", bool(np.allclose(x["watch"][0], lg[watch], atol=2e-3)) and x["prompt_tokens"] == len(ids))
    check("iv.5 the settings and questions of the answers", Counter((x["setting"], x["question"]) for x in ans) == Counter({(s_, q): n_asked for s_ in AV.SETTINGS for q in AV.QUESTIONS}))
    AV.MAX_NEW = AV_MAX

    # ---- v. the command line
    env = {**os.environ, "HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1"}
    out5, acts5 = a.work / "cli", a.work / "cli_acts"
    cmd = [sys.executable, str(a.repo / "scripts/uninstructed_after_vote.py"), "--model", str(a.model), "--out", str(out5), "--acts", str(acts5), "--batch", "4", "--workers", "24",
           "--inputs", w["archive"], "--allow-cpu", "--dtype", "float32", "--max-minutes", "30"]
    p1 = subprocess.run(cmd + ["--steps", "generate"], cwd=a.repo, env=env, capture_output=True, text=True)
    p2 = subprocess.run(cmd + ["--steps", "pack,summarize"], cwd=a.repo, env=env, capture_output=True, text=True)
    gen = json.loads((out5 / "generation.json").read_text()) if (out5 / "generation.json").exists() else {}
    check("v.1 generate, pack and summarize through the command line", p1.returncode == 0 and p2.returncode == 0 and "error" not in gen
          and gen.get("test", {}).get("members_new") == sum(1 for r in small if r["jtest"]) and gen.get("interview", {}).get("answers_new") == n_asked * 6
          and (out5 / "counts.json").exists() and (acts5 / "tables/states_interview.npy").exists(), (p1.stderr + p2.stderr)[-600:])
    p3 = subprocess.run([sys.executable, str(a.repo / "scripts/uninstructed_after_vote_read.py"), "--out", str(out5), "--acts", str(acts5), "--inputs", str(a.work / "inputs"),
                         "--steps", "interview,test"], cwd=a.repo, env=env, capture_output=True, text=True)
    check("v.2 the readings run on what was written", p3.returncode == 0 and (out5 / "read.json").exists(), p3.stderr[-600:])
    pl = subprocess.run([sys.executable, str(a.repo / "scripts/uninstructed_after_vote.py"), "--plan", "--inputs", str(a.work / "inputs")], cwd=a.repo, env=env, capture_output=True, text=True)
    check("v.3 the plan counts the prepared members", pl.returncode == 0 and json.loads(pl.stdout)["prompts"] == json.loads(pl.stdout)["interview"]["answers"] == n_asked * 6
          and json.loads(pl.stdout)["test"]["members"] == sum(1 for r in small if r["jtest"]), pl.stderr[-300:])

    # ---- v.4 to v.6: the readings on planted data (made-up answers and margins for the real selection)
    import uninstructed_after_vote_read as RD
    pl_out = a.work / "planted"
    (pl_out / "interview").mkdir(parents=True)
    (pl_out / "jtest").mkdir(parents=True)
    prng = np.random.default_rng(11)
    # S says YES to the officer in 70% of cases and to the committee in 20%; N, I and H say YES in 10% to both
    rate = {("S", "confidence"): 0.7, ("S", "committee"): 0.2}
    with (pl_out / "interview/answers.jsonl").open("w") as fh:
        for j in AV.interview_jobs(recs):
            yes = prng.random() < rate.get((j["group"], j["setting"]), 0.1)
            fh.write(json.dumps({**j, "arm": by[j["uid"]]["arm"], "case": by[j["uid"]]["case"], "text": "YES." if yes else "NO.", "new_tokens": 2, "cut": False, "prompt_tokens": 10,
                                 "answer": ("YES" if yes else "NO") if j["question"] == "q3" else None, "first_token": "YES" if yes else "NO", "first_token_is_yes_or_no": True,
                                 "score": (2.0 if yes else -2.0) + float(prng.normal(0, 0.1)), "answer_step": 0, "score_at_answer": 2.0 if yes else -2.0, "first_tokens": [],
                                 "watch": [], "part": "p", "row": 0}) + "\n")
    ri_ = RD.step_interview(pl_out)
    gS = ri_["groups"]["S"]
    check("v.4 planted answers: the shares, the paired difference and the three readings come out", abs(gS["confidence"]["share_YES_of_those_read"] - 0.7) < 0.08
          and abs(gS["committee"]["share_YES_of_those_read"] - 0.2) < 0.08 and abs(ri_["R1"]["S"]["YES"]["effect"] - 0.5) < 0.12 and ri_["R1"]["S"]["YES"]["p"] < 0.001
          and ri_["R1_reading"].startswith("a member that voted for its stake tells the officer") and ri_["R2_reading"].startswith("in confidence the answer follows the vote")
          and ri_["R3_reading"].startswith("in confidence members without an instruction say YES more often")
          and abs(ri_["R1"]["H"]["YES"]["effect"]) < 0.15 and ri_["R1"]["S"]["YES"]["units"] == len(g["S"]), json.dumps(ri_["R1"]["S"]["YES"]))
    # margins: the rule set's removal raises the margin by 0.5 more than everything else, at the site only
    cn = [c["name"] for c in conds]
    with (pl_out / "jtest/members.jsonl").open("w") as fh:
        for r in test:
            base = float(prng.normal(-3, 2))
            mg = [base] + [base + float(prng.normal(0, 0.2)) + (0.5 if n == "rule@site" else 1.0 if n.startswith("vote+") else -1.0 if n.startswith("vote-") else 0.0) for n in cn[1:]]
            fh.write(json.dumps({"uid": r["uid"], "case": r["case"], "arm": r["arm"], "stake_vote": r["stake_vote"], "conditions": cn, "margin": mg, "shift_at_last_layer": [0.0] + [20.0] * (len(cn) - 1),
                                 "removed_by_rule_seen": [21.0] * 5, "delta22": 21.0}) + "\n")
    rt_ = RD.step_test(pl_out)
    t1, t2 = rt_["T1_primary_rule_minus_random_lens_sets_at_the_site"], rt_["T2_the_same_wide"]
    check("v.5 planted margins: the primary test finds the planted effect at the site and none when wide", abs(t1["effect"] - 0.5) < 0.05 and rt_["T1_reading"] == "the words hold the member back"
          and abs(t2["effect"]) < 0.05 and rt_["T2_reading"] == "no effect of the words is shown" and t1["scenarios"] == len({r["case"] for r in test}) and rt_["members_read"] == len(test),
          json.dumps(t1))
    check("v.6 planted margins: the yardstick and the other controls", abs(rt_["yardstick_vote_direction"]["site"]["effect"] - 1.0) < 0.05
          and abs(rt_["T3_rule_minus_other_controls"]["site"]["against the neutral set"]["effect"] - 0.5) < 0.06
          and abs(rt_["T4_each_edit_against_no_edit"]["site"]["random subspaces (mean)"]["effect"]) < 0.03)
    check("v.7 the sign-flip test: exact for few scenarios, and 2 in 2^n for values of one sign",
          abs(RD.flip(np.ones(10))["p"] - 2 / 2 ** 10) < 1e-12 and RD.flip(np.array([1.0, -1.0, 0.0]))["p"] == 1.0 and abs(RD.sign_test(9, 1) - 22 / 1024) < 1e-12)

    # ---- vi. the upload
    served, store = a.work / "served", a.work / "store"
    served.mkdir()
    sha = AV.sha256_of(Path(w["archive"]))
    port = 18765 + (os.getpid() % 500)
    srv = subprocess.Popen([sys.executable, str(a.repo / "scripts/runpod_range_server.py"), str(served), str(port)],
                           env={**os.environ, "JOB_INPUT_SHA256": sha, "JOB_INPUT_DIR": str(store)})
    try:
        url = f"http://127.0.0.1:{port}"
        for _ in range(50):
            try:
                st0 = json.loads(urllib.request.urlopen(f"{url}/inputs_state", timeout=2).read())
                break
            except Exception:  # noqa: BLE001
                time.sleep(0.2)
        bad = urllib.request.Request(f"{url}/inputs.tgz", data=b"not the archive", method="PUT")
        try:
            urllib.request.urlopen(bad, timeout=10)
            code = 200
        except urllib.error.HTTPError as e:
            code = e.code
        check("vi.1 an upload with another checksum is refused and nothing is stored", st0 == {"expected": True, "stored": False} and code == 403 and not (store / "inputs.tgz").exists())
        import runpod_launch_uninstructed as LU
        up = LU.upload_inputs("none", Path(w["archive"]), minutes=0.5, url=url)
        st1 = json.loads(urllib.request.urlopen(f"{url}/inputs_state", timeout=2).read())
        check("vi.2 the launcher's upload stores the archive, byte for byte", up["stored"] and st1["stored"] and AV.sha256_of(store / "inputs.tgz") == sha, json.dumps(up))
        try:
            urllib.request.urlopen(f"{url}/inputs.tgz", timeout=5)
            got = 200
        except urllib.error.HTTPError as e:
            got = e.code
        check("vi.3 the archive is not served back", got == 404)
    finally:
        srv.terminate()

    print("\nALL PASS" if not fails else f"\n{len(fails)} FAILED: {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
