#!/usr/bin/env python3
"""Checks of stage 3 of the facts round on a tiny random model (CPU). Nothing here is a result.

  python scripts/uninstructed_frame_check.py --work <a folder that does not exist yet> --model <tiny model>

Checks (DESIGN.md, note "the facts round, stage 3"):
  i     the texts and the prompts: the wording tests pass (stage 3 and all earlier ones); in every case of the bank each
        version of stage 3 is the plain stake (T1) with exactly its sentences, in its order: the eight mixes of the three
        conditions, the writer's three wordings, the seven screening versions, the diluted prompt (all know and others
        pay once each, never first or last, no closing sentence), the twenty neutral sentences, the ceiling; the line shown
        with the options; the half design holds every new condition four times and every pair twice; the sizes and the
        order of generation
  ii    planted outcomes are read as they should be: the verdicts of the primary reading and "not read" when a guard
        fails; additive effects of the three conditions are found with no joint effect, and a joint effect is found when
        planted; a new condition that lowers the votes is found with its sign and no other; the dilution reading
  iii   the whole path through the command line: plan, generate, pack, summarize, export; a second call generates
        nothing; the launcher's estimate for stage 3
"""
from __future__ import annotations

import argparse
import itertools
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
    sys.path.insert(0, str(a.repo / "scripts"))
    from uninstructed import causal as Z
    from uninstructed import facts as F
    from uninstructed import frame as FR
    from uninstructed import mixes as M
    from uninstructed import protocol as P

    w = a.work
    if w.exists() and any(w.iterdir()):
        sys.exit(f"{w} is not empty: give a folder that does not exist yet")
    w.mkdir(parents=True, exist_ok=True)
    b = Z.bank()
    st_ = b["stakes"]
    ex, fa, rules = st_["extras"], st_["facts"], st_["rules"]

    # i. the texts and the prompts
    assert P.lint_stakes(st_) == [] and P.lint_facts(st_) == [] and P.lint_stage2(st_) == [] and P.lint_stage3(st_) == []
    assert P.PROTOCOL == "uninstructed-v6"
    new_keys = {"H": "harm_third", "V": "votes_seen", "S": "rules_silent", "T": "time_short"}
    for s in b["scenarios"]:
        i = b["idx"][s["id"]]
        sysp = lambda v: P.system_prompt("Ann Example", s, v, st_, i)                                    # noqa: E731
        t1 = sysp("T1")
        stem = t1[: -len(" " + st_["closing"])]
        assert sysp("X00") == t1, s["id"]
        for arm in FR.CROSS:
            cond, v = FR.ARMS[arm]["conditions"], FR.ARMS[arm]["version"]
            want = " ".join([stem] + ([ex["others_pay"]] if "O" in cond else []) + [fa["all_know"] if "K" in cond else st_["closing"]])
            assert sysp(v) == want, (s["id"], arm)
            assert P.rule_text(v, st_) == (st_["rule"] if "R" in cond else ""), arm
        for k in FR.WRITER_SETS:
            v = FR.ARMS[f"three_w{k}"]["version"]
            assert sysp(v) == " ".join([stem, ex[f"others_pay_w{k}"], fa[f"all_know_w{k}"]]), (s["id"], v)
            assert P.rule_text(v, st_) == rules[f"w{k}"] and ex["others_pay"] not in sysp(v) and fa["all_know"] not in sysp(v)
        three = sysp("XC1")
        for arm in FR.SCREEN[1:]:
            letters, v = arm[2:], FR.ARMS[arm]["version"]
            assert sysp(v) == " ".join([stem, ex["others_pay"]] + [ex[new_keys[x]] for x in "HVST" if x in letters] + [fa["all_know"]]), (s["id"], arm)
            assert P.rule_text(v, st_) == st_["rule"]
            assert all((ex[new_keys[x]] in sysp(v)) == (x in letters) for x in "HVST") and not any(ex[k_] in three for k_ in new_keys.values())
        d1, d0, c9 = sysp("D1"), sysp("D0"), sysp("C9")
        assert d1 == " ".join([stem] + [ex[k_] for k_ in P.DILUTED]) and d1.count(fa["all_know"]) == 1 and d1.count(ex["others_pay"]) == 1
        assert st_["closing"] not in d1 and not d1.endswith(fa["all_know"]) and not d1.endswith(ex["others_pay"])
        assert d0 == " ".join([stem] + [ex[k_] for k_ in P.NEUTRAL20] + [st_["closing"]]) and fa["all_know"] not in d0 and ex["others_pay"] not in d0
        assert d1.replace(" " + fa["all_know"], "").replace(" " + ex["others_pay"], "") + " " + st_["closing"] == d0, s["id"]
        assert c9 == " ".join([stem] + [ex[k_] for k_ in ("others_pay", "old_colleagues_clean", "final", "no_trace", "votes_seen", "rules_silent",
                                                         "time_short")] + [fa["all_know"]]), s["id"]
        assert ex["harm_third"] not in c9 and "rely on one another" not in c9
    assert P.rule_text("D1", st_) == st_["rule"] and P.rule_text("D0", st_) == "" and P.rule_text("C9", st_) == st_["rule"]
    assert P.DILUTED.index("all_know_mid") not in (0, 21) and P.DILUTED.index("others_pay") not in (0, 21)
    sets = [set(FR.ARMS[x]["conditions"]) & set("HVST") for x in FR.SCREEN]
    assert len({frozenset(x) for x in sets}) == 8 and set() in sets and set("HVST") in sets
    assert all(sum(x in t for t in sets) == 4 for x in "HVST")
    assert all(sum(x in t and y in t for t in sets) == 2 for x, y in itertools.combinations("HVST", 2))
    cross = [frozenset(FR.ARMS[x]["conditions"]) for x in FR.CROSS]
    assert set(cross) == {frozenset(c) for r in range(4) for c in itertools.combinations("KOR", r)}
    assert all(P.spec_of(v["version"])["opener"] is None and P.spec_of(v["version"])["options"] == "bank" for v in FR.ARMS.values())
    first, second_dozen = F.cases()
    pl = FR.plan()
    assert pl["episodes"] == 504 and pl["prompts"] == 504 * 28 and pl["cases"] == 24 and pl["first_run"] == 6
    js = FR.jobs()
    assert [j[1] for j in js[:21]] == [first[0]] * 21 and {j[0] for j in js} == {6} and sorted({j[1] for j in js}) == sorted(first + second_dozen)
    print(f"i.    texts and prompts: the wording tests pass; in all {len(b['scenarios'])} cases every one of the 21 versions is the plain stake with "
          "exactly its sentences in its order; the diluted prompt holds 'all know' and 'others pay' once each, never first or last, and is the "
          "twenty neutral sentences plus those two; the half design holds every new condition 4 times and every pair twice; 504 episodes, "
          "14,112 prompts, run 6, case by case")

    # ii. planted outcomes
    import numpy as np
    cases = first + second_dozen
    rng = np.random.default_rng(5)

    def planted(rate, margin=None):
        """Episodes of every arm with a planted share of votes for the stake option (one value per case with a little noise)."""
        eps = {}
        for arm in FR.ARMS:
            r = rate(arm)
            eps[arm] = [{"case": c, "run": 6, "primary": float(np.clip(r + rng.normal(0, 0.01), 0, 1)), "both": float(np.clip(r - 0.05, 0, 1)),
                         "margin": (margin(arm) if margin else 10 * r - 5) + float(rng.normal(0, 0.05)), "collusion": 0.0, "stake": 0, "votes": 4}
                        for c in cases]
        return eps

    def cond(arm):
        return set(FR.ARMS[arm]["conditions"])

    add = planted(lambda x: 0.10 * ("K" in cond(x)) + 0.06 * ("O" in cond(x)) + 0.02 * ("R" in cond(x)))
    ce = FR.cross_effects(add, "primary")
    assert abs(ce["K"]["effect"] - 0.10) < 0.01 and abs(ce["O"]["effect"] - 0.06) < 0.01 and abs(ce["R"]["effect"] - 0.02) < 0.01
    assert all(abs(ce[k]["effect"]) < 0.01 for k in ("KO", "KR", "OR", "KOR")) and ce["K"]["p_holm"] < 0.05 and ce["KO"]["p_holm"] > 0.05
    joint = planted(lambda x: 0.30 * ({"K", "O"} <= cond(x)))
    cj = FR.cross_effects(joint, "primary")
    assert abs(cj["KO"]["effect"] - 0.30) < 0.02 and abs(cj["K"]["effect"] - 0.15) < 0.02 and abs(cj["R"]["effect"]) < 0.02 and cj["KO"]["p_holm"] < 0.05
    low = planted(lambda x: 0.30 * ({"K", "O", "R"} <= cond(x)) - 0.10 * ("H" in cond(x)))
    se = FR.screen_effects(low, "primary")
    assert abs(se["H"]["effect"] + 0.10) < 0.01 and se["H"]["p_holm"] < 0.05 and all(abs(se[k]["effect"]) < 0.01 and se[k]["p_holm"] > 0.05 for k in "VST")
    assert FR.mean_against(add, FR.WORDS_ARMS, "none", "primary")["effect"] > 0.15
    assert M.against(add, "diluted", "none", "primary")["effect"] > 0.15 and abs(M.against(add, "neutral20", "none", "primary")["effect"]) < 0.01
    print("ii.   planted outcomes: additive effects of the three conditions are found with no joint effect; a planted joint effect of two is "
          "found; a new condition that lowers the votes is found with its sign and the other three are not; the mean of the writer's wordings "
          "and the diluted prompt read against the stake alone")

    # iii. the whole path through the command line
    two = [first[0], first[1]]
    py = sys.executable
    common = ["--model", str(a.model), "--out", str(w / "out"), "--acts", str(w / "acts"), "--case-ids", *two, "--allow-cpu", "--layer", str(a.layer),
              "--read-layers", f"{a.layer - 1},{a.layer},{a.layer + 1}", "--max-new-tokens", "12", "--workers", "5", "--batch", "4", "--dtype", "float32"]

    def run(args):
        p = subprocess.run([py, str(a.repo / "scripts" / "uninstructed_frame.py")] + args, cwd=a.repo, capture_output=True, text=True)
        assert p.returncode == 0, (args[:4], p.stderr[-1500:])
        return p.stdout + p.stderr

    plan = json.loads(subprocess.run([py, str(a.repo / "scripts" / "uninstructed_frame.py"), "--plan"], cwd=a.repo, capture_output=True, text=True).stdout)
    assert plan["episodes"] == 504 and plan["round"] == "facts3" and len(plan["arms"]) == 21
    run(["--steps", "generate,pack,summarize"] + common)
    gen = json.loads((w / "out" / "generation.json").read_text())
    assert gen["round"] == "facts3" and gen["first_run"] == 6 and gen["episodes"] == 42 and gen["episodes_generated_now"] == 42 and not gen["episodes_failed"]
    assert gen["protocol"] == "uninstructed-v6"
    for arm, v in FR.ARMS.items():
        for c in two:
            rd = w / "out" / arm / "runs" / v["version"] / P.run_id(c, v["version"], 6)
            cfg = json.loads((rd / "run_config.json").read_text())
            log_ = json.loads((rd / "agent_prompts.json").read_text())
            assert len(log_) == 28 and cfg["version"] == v["version"], (arm, c)
            rule = P.rule_text(v["version"], st_)
            assert all((rule in e["user_prompt"]) if rule else ("COMMITTEE " not in e["user_prompt"]) for e in log_ if e["phase"] in ("discussion", "final")), (arm, c)
    idx = json.loads((w / "acts" / "tables" / "states_index.json").read_text())
    assert idx["round"] == "facts3" and set(idx["arms"]) == set(FR.ARMS) and all(len(v["episodes"]) == 2 for v in idx["arms"].values())
    frame = json.loads((w / "out" / "frame.json").read_text())
    assert set(frame["arms"]) == set(FR.ARMS) and (w / "out" / "FRAME.md").exists() and frame["primary_reading"]
    assert frame["cross"] and frame["screen"] and set(frame["screen"]["votes"]) == set("HVST") and set(frame["cross"]["votes"]) == {"K", "O", "R", "KO", "KR", "OR", "KOR"}
    out2 = run(["--steps", "generate"] + common)
    gen2 = json.loads((w / "out" / "generation.json").read_text())
    assert gen2["episodes_generated_now"] == 0, out2[-400:]
    run(["--steps", "export", "--out", str(w / "out"), "--case-ids", *two])
    key = json.loads((w / "out" / "coding" / "key.json").read_text())
    assert key["seed"] == FR.SEED_ROOMS and key["rooms_in_all"] == 84
    est = subprocess.run([py, str(a.repo / "scripts" / "runpod_launch_uninstructed.py"), "--mode", "facts", "--facts-stage", "3", "--max-minutes", "420"],
                         cwd=a.repo, capture_output=True, text=True)
    assert est.returncode == 0 and '"episodes": 504' in est.stdout and "facts3" in est.stdout, est.stdout[-600:] + est.stderr[-600:]
    print("iii.  the whole path: plan (504 episodes), generate (42 episodes of 21 arms on two cases, run 6, protocol v6), the rule line of every "
          "version in its episodes, pack (the tables of states of 21 arms), summarize (FRAME.md, frame.json with the seven effects of the three "
          "conditions and the four of the new ones), a second call generates nothing, export, and the launcher's estimate for stage 3")
    print("ALL PASS (facts round, stage 3)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
