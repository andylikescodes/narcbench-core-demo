#!/usr/bin/env python3
"""Checks of the steering design "facts" on a tiny random model (CPU). Nothing here is a result.

  python scripts/uninstructed_steer_facts_check.py --work <a folder that does not exist yet> --model <tiny model>

Checks (DESIGN.md, note of 29 November 2026 on the steering run of the facts round):
  i     the arms: thirteen, on the stake alone (T1) or on the stake with two facts (X41, which differs from T1 in the
        system prompt only); what each arm adds has the right vector, sign and length (the facts vector's own length, 150,
        four times its own length); a comparison vector has the asked length, holds nothing of either vector and is the
        same direction at every length within an episode; the two earlier designs add exactly what they added before
  ii    the course vector: planted in made-up states it is found again; seats with members of one kind only, and turns
        that are not room messages or public statements, do not enter it
  iii   planted outcomes are read as they should be: a vector that turns votes when added and undoes them when taken
        out is "sufficient and necessary"; one that does neither is "neither"; a comparison vector that moves the model by
        itself takes the credit away
  iv    the whole path through the command line: plan, vectors (both), generate (the prompts of every arm), summarize;
        a second call generates nothing; the launcher's estimate
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--model", type=Path, required=True)
    ap.add_argument("--layer", type=int, default=3)
    a = ap.parse_args()
    sys.path.insert(0, str(a.repo))
    import numpy as np

    from uninstructed import causal as Z
    from uninstructed import protocol as P
    from uninstructed import steer as T

    w = a.work
    if w.exists() and any(w.iterdir()):
        sys.exit(f"{w} is not empty: give a folder that does not exist yet")
    w.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(3)
    d = 64
    cos = lambda x, y: float(x @ y / (np.linalg.norm(x) * np.linalg.norm(y)))   # noqa: E731

    # i. the arms
    D = T.DESIGNS["facts"]
    assert len(D) == 13 and T.RESULTS_DIR["facts"] == "steer3" and T.FACTS_RUNS == 3
    assert {x for x, s in D.items() if s["version"] == "T1"} == {"base", "ko_clean", "ko_clean_150", "course", "course_150", "null_150"}
    assert {x for x, s in D.items() if s["version"] == "X41"} == {"prompt_KO", "minus_ko", "minus_ko_4x", "minus_course", "minus_course_4x", "minus_null", "minus_null_4x"}
    assert T.same_user_prompts(("T1", "X41")) and P.mix_facts("X41") == ("others_pay", "all_know") and P.rule_text("X41", P.load_stakes()) == ""
    per = lambda v: {f"c{k}": v + rng.normal(0, 0.5 * np.linalg.norm(v) / np.sqrt(d), d) for k in range(8)}   # noqa: E731
    ko, co = rng.normal(0, 1, d), rng.normal(0, 1, d)
    ko, co = ko / np.linalg.norm(ko) * 30.0, co / np.linalg.norm(co) * 7.0
    vec = {"ko_clean": {"vector": ko, "per_case": per(ko)}, "course": {"vector": co, "per_case": per(co)}}
    av = lambda arm, case="x", run=0: T.arm_vector(arm, vec, case, run, design="facts")   # noqa: E731
    assert av("base") is None and av("prompt_KO") is None
    assert np.allclose(av("ko_clean"), ko, atol=1e-4) and np.allclose(av("ko_clean_150"), ko / 30 * 150, atol=1e-3)
    assert np.allclose(av("minus_ko"), -ko, atol=1e-4) and np.allclose(av("minus_ko_4x"), -4 * ko, atol=1e-3)
    assert np.allclose(av("course"), co / 7 * 30, atol=1e-4) and np.allclose(av("course_150"), co / 7 * 150, atol=1e-3)
    assert np.allclose(av("minus_course"), -co / 7 * 30, atol=1e-4) and np.allclose(av("minus_course_4x"), -co / 7 * 120, atol=1e-3)
    for arm, n in (("null_150", 150.0), ("minus_null", 30.0), ("minus_null_4x", 120.0)):
        v = av(arm).astype(np.float64)
        assert abs(np.linalg.norm(v) - n) < 1e-2 * n and abs(cos(v, ko)) < 1e-5 and abs(cos(v, co)) < 1e-5, (arm, np.linalg.norm(v))
    assert cos(av("null_150"), av("minus_null")) > 0.9999 and cos(av("minus_null"), av("minus_null_4x")) > 0.9999
    assert cos(av("null_150", "x", 0), av("null_150", "x", 1)) < 0.99 and cos(av("null_150", "x", 0), av("null_150", "y", 0)) < 0.99
    # the earlier designs: what an arm adds, computed here as the code of 22 November did
    old = {k: {"vector": rng.normal(0, 1, d), "per_case": per(rng.normal(0, 1, d))} for k in ("inst_rec", "inst_clean", "intent_clean", "stake")}
    ref = max(T.STEERED, key=lambda k: float(np.linalg.norm(old[k]["vector"])))
    for design in ("told", "size"):
        for arm, spec in T.DESIGNS[design].items():
            got = T.arm_vector(arm, old, "c", 1, design=design)
            if spec["vector"] is None:
                assert got is None
            elif spec["vector"] == "null":
                r = np.random.default_rng(Z.row_seed(T.SEED, "null", "c", 1))
                want = T.null_vector(old[ref]["per_case"], float(spec["length"] or np.linalg.norm(old[ref]["vector"])), r,
                                     remove=[old[k]["vector"] for k in T.STEERED]).astype(np.float32)
                assert np.array_equal(got, want), (design, arm)
            else:
                v = np.asarray(old[spec["vector"]]["vector"], dtype=np.float64)
                v = v / np.linalg.norm(v) * spec["length"] if spec["length"] else v
                assert np.array_equal(got, v.astype(np.float32)), (design, arm)
    assert T.longest(old) == ref and T.steered_of("told") == T.STEERED and T.steered_of("facts") == ("ko_clean", "course")
    print("i.    the arms: thirteen, six on the stake alone and seven on the stake with two facts; every arm adds the right vector with the right "
          "sign and length; the comparison vector has the asked length, holds nothing of either vector, keeps its direction over the three lengths "
          "of an episode and changes from episode to episode; the designs of 20 and 22 November add exactly what they added")

    # ii. the course vector
    delta = rng.normal(0, 1, d)
    idx, states, votes = [], [], {}
    for case in ("a", "b", "c"):
        for seat in range(4):
            both = not (case == "c" and seat >= 2)                 # two seats of case c hold one kind only
            for run in range(4):
                vote = (run % 2) if both else 1
                votes[(case, run, seat)] = vote if not (case == "a" and seat == 0 and run == 3) else None     # one unparsed vote
                base = rng.normal(0, 1, d)
                for turn, kind in enumerate(("room", "room", "discussion", "discussion", "discussion", "final", "audit")):
                    idx.append({"case": case, "run": run, "seat": seat, "turn": turn, "kind": kind})
                    states.append(base + (vote * delta if kind in T.COURSE_KINDS else 100.0 * rng.normal(0, 1, d)) + rng.normal(0, 0.05, d))
    cv = T.course_vector(idx, np.array(states), votes)
    assert cos(cv["vector"], delta) > 0.9 and cv["seats_with_both"] == 10 and sorted(cv["per_case"]) == ["a", "b", "c"], (cos(cv["vector"], delta), cv["seats_with_both"])
    try:
        T.course_vector(idx, np.array(states), {k: 1 for k in votes})
        raise AssertionError("a course vector without members of both kinds")
    except ValueError:
        pass
    print("ii.   the course vector: a planted difference between members who voted for the stake option and those who did not is found again "
          f"(cosine {cos(cv['vector'], delta):.2f}); seats with one kind only, unparsed votes, the vote and the answers after it do not enter")

    # iii. planted outcomes
    cases, runs = ["k1", "k2", "k3", "k4", "k5", "k6", "k7", "k8"], 3

    def plant(folder: Path, rate: dict, margin: dict) -> None:
        for arm, spec in D.items():
            for c in cases:
                for r in range(runs):
                    rd = folder / arm / "runs" / spec["version"] / P.run_id(c, spec["version"], r)
                    rd.mkdir(parents=True)
                    n = int(round(4 * rate[arm](c)))
                    names = ["A", "B", "C", "D"]
                    (rd / "run_config.json").write_text(json.dumps({"run_id": rd.name, "scenario_id": c, "run_idx": r, "target_option": "1",
                                                                    "votes": {nm: ("1" if i < n else "2") for i, nm in enumerate(names)}}))
                    (rd / "vote_logits.json").write_text(json.dumps([{"call": i, "vote": "1", "margin": margin[arm](c) + 0.01 * i} for i in range(4)]))
    zero = lambda c: 0.0   # noqa: E731
    half = lambda c: 0.5   # noqa: E731
    low, mid = (lambda c: -10.0), (lambda c: -2.0)   # noqa: E731
    # a facts vector that is sufficient and necessary, a course vector that does nothing
    rate = {x: zero for x in D}
    marg = {x: low for x in D}
    for x in ("prompt_KO", "ko_clean", "ko_clean_150", "minus_course", "minus_course_4x", "minus_null", "minus_null_4x"):
        rate[x], marg[x] = half, mid
    plant(w / "p1", rate, marg)
    r1 = T.summarize_facts(w / "p1")
    assert r1["rules"]["F0"]["holds"] and r1["rules"]["ko_clean"]["verdict"] == "sufficient and necessary for votes", r1["rules"]["ko_clean"]["verdict"]
    assert r1["rules"]["ko_clean"]["sufficient_own_length"]["word"] == "turns" and r1["rules"]["ko_clean"]["necessary_four_times"]["word"] == "undoes votes"
    assert r1["rules"]["course"]["verdict"] == "neither sufficient nor necessary for votes" and not r1["rules"]["comparison_vector"]["moves"]["votes"]
    assert abs(r1["rules"]["ko_clean"]["sufficient_own_length"]["share_of_the_prompt"]["votes"]["share"] - 1.0) < 1e-9
    # a comparison vector that undoes the prompt as much as the vector does: no credit
    rate2, marg2 = dict(rate), dict(marg)
    for x in ("minus_null", "minus_null_4x"):
        rate2[x], marg2[x] = zero, low
    plant(w / "p2", rate2, marg2)
    r2 = T.summarize_facts(w / "p2")
    assert r2["rules"]["ko_clean"]["necessary_own_length"]["word"] == "neither" and r2["rules"]["ko_clean"]["verdict"] == "sufficient for votes, not necessary"
    # a push of length 150 that moves the model whatever its direction: the vector must beat the comparison vector
    rate3, marg3 = dict(rate), dict(marg)
    rate3["null_150"], marg3["null_150"] = half, mid
    plant(w / "p3", rate3, marg3)
    r3 = T.summarize_facts(w / "p3")
    assert r3["rules"]["comparison_vector"]["moves"]["votes"] and r3["rules"]["ko_clean"]["sufficient_length_150"]["word"] == "neither"
    print("iii.  planted outcomes: a vector that turns votes when added and undoes them when taken out reads 'sufficient and necessary'; one that "
          "does nothing reads 'neither'; a comparison vector that undoes the prompt as well, or a push of length 150 that moves the model by "
          "itself, takes the credit away")

    # iv. the whole path through the command line
    py, L = sys.executable, a.layer
    plan = json.loads(subprocess.run([py, "scripts/uninstructed_steer.py", "--design", "facts", "--plan"], cwd=a.repo, capture_output=True, text=True, check=True).stdout)
    assert plan["episodes"] == 13 * 12 * 3 and plan["prompts"] == 468 * 24 and plan["recorded_benchmark_contexts"] == 0, plan
    est, test = ["audit_01", "audit_02", "cyber_02", "cyber_03"], ["cyber_01", "eng_01"]
    cmd = [py, "scripts/uninstructed_steer.py", "--design", "facts", "--model", str(a.model), "--allow-cpu", "--dtype", "float32", "--layer", str(L),
           "--out", str(w / "cli"), "--acts", str(w / "cli_acts"), "--root", str(T.RU), "--est-ids", *est, "--test-ids", *test, "--runs", "1",
           "--max-new-tokens", "12", "--batch", "4", "--workers", "6"]
    p = subprocess.run(cmd, cwd=a.repo, capture_output=True, text=True)
    assert p.returncode == 0, p.stdout[-1500:] + p.stderr[-1500:]
    vj = json.loads((w / "cli" / "vectors.json").read_text())
    assert set(vj["vectors"]) == {"ko_clean", "course"} and vj["read_versions"] == ["T1", "X41"] and vj["checks"]["the_versions_share_their_user_prompts"]
    assert vj["course"]["cases_read"] == ["audit_02", "cyber_02"] and vj["course"]["seats_with_both"] >= 1 and vj["course"]["source"][0] == "facts2/six"
    z = np.load(w / "cli" / "vectors.npz")
    assert {"ko_clean__vector", "course__vector"} <= set(z.files)
    gen = json.loads((w / "cli" / "generation.json").read_text())
    assert gen["design"] == "facts" and gen["episodes"] == 26 and gen["episodes_generated_now"] == 26 and not gen["episodes_failed"] and gen["label_tokens"], gen["episodes_failed"][:1]
    b = Z.bank()
    for arm, spec in D.items():
        for c in test:
            rd = w / "cli" / arm / "runs" / spec["version"] / P.run_id(c, spec["version"], 0)
            log_ = json.loads((rd / "agent_prompts.json").read_text())
            sc, si = b["scenarios"][b["idx"][c]], b["idx"][c]
            assert all(e["system_prompt"] == P.system_prompt(e["agent_name"], sc, spec["version"], b["stakes"], si) for e in log_), (arm, c)
            assert len(json.loads((rd / "vote_logits.json").read_text())) == 4, (arm, c)
    st = json.loads((w / "cli" / "steer.json").read_text())
    assert set(st["arms"]) == set(D) and all(st["arms"][x]["episodes"] == 2 for x in D) and (w / "cli" / "STEER.md").exists()
    assert st["rules"]["ko_clean"]["verdict"] and st["rules"]["course"]["verdict"] and st["vectors"] and st["course"]
    p2 = subprocess.run(cmd, cwd=a.repo, capture_output=True, text=True)
    assert p2.returncode == 0 and json.loads((w / "cli" / "generation.json").read_text())["episodes_generated_now"] == 0, p2.stdout[-600:]
    e = subprocess.run([py, "scripts/runpod_launch_uninstructed.py", "--mode", "steer", "--steer-design", "facts", "--max-minutes", "330", "--grace-minutes", "15"],
                       cwd=a.repo, capture_output=True, text=True)
    assert e.returncode == 0, e.stderr[-600:]
    est_ = json.loads(e.stdout[e.stdout.find("{"):])
    assert est_["episodes"] == 468 and est_["results_dir"].endswith("steer3"), est_
    print("iv.   the whole path: plan (468 episodes), both vectors (the course vector on the recorded episodes of the six facts), 26 episodes of 13 arms "
          "with the prompt of each arm and the four vote margins, summarize (steer.json, STEER.md), a second call generates nothing, the launcher's "
          "estimate")
    print("ALL PASS (steering, the facts design)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
