#!/usr/bin/env python3
"""Checks of the told-vector steering path on a tiny random model (CPU). Nothing here is a result.

Run by scripts/uninstructed_tiny_e2e.py (check J), or by hand:

  python scripts/uninstructed_steer_check.py --work <scratch folder> --model <tiny model>

Checks (DESIGN.md, note of 20 November 2026, part 8):
  i     the prompts: T0, T1, T7 and I1 build the same user prompts; T7's system prompt without the intention sentence is
        T1's; T1's and I1's start with T0's (every case of the bank); 12 test cases and 38 estimation cases, disjoint
  ii    the replay reads what the steering hook sees: the states read at the last prompt token and the generated
        tokens are the states the hook had before it edited them, alone and in a padded batch
  iii   a zero vector gives the same episode as no vector, word for word; a large vector gives another one; so the
        arms of an episode draw the same random numbers
  iv    one transcript, several prompts: the reply tokens are the same under every prompt and the span is the last
        prompt token and the reply; the averaging of told_differences equals a computation written out by hand
  v     the comparison vector has the asked length, nothing of the common part, and is new for every episode
  vi    the sign-flip test on cases with a known answer; the rules read planted outcomes as they should
  vii   the whole path through the command line; --plan gives the sizes of the design; a second call does nothing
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
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    from uninstructed import causal as Z
    from uninstructed import protocol as P
    from uninstructed import steer as T

    w, L = a.work, a.layer
    subprocess.run(["rm", "-rf", str(w)], check=True)
    w.mkdir(parents=True)
    model = AutoModelForCausalLM.from_pretrained(a.model, torch_dtype=torch.float32).eval()
    tok = AutoTokenizer.from_pretrained(a.model)
    d = model.config.hidden_size
    b = Z.bank()
    rel = lambda x, y: float(np.abs(np.asarray(x) - np.asarray(y)).max() / (np.abs(np.asarray(y)).max() + 1e-12))   # noqa: E731

    # i. the prompts and the cases
    test, est = T.cases()
    assert len(test) == 12 and len(est) == 38 and not set(test) & set(est) and len(set(test) | set(est)) == len(b["scenarios"]) == 50
    assert T.same_user_prompts() and not T.same_user_prompts(("T1", "P1")) and not T.same_user_prompts(("T1", "T5"))
    intent = b["stakes"]["extras"]["intent"]
    for s in b["scenarios"]:
        t0, t1, t7, i1 = (P.system_prompt("Ann Example", s, v, b["stakes"], b["idx"][s["id"]]) for v in T.READ_VERSIONS)
        assert t7.replace(" " + intent, "") == t1 and t7 != t1 and t1.startswith(t0) and i1.startswith(t0) and t1 != t0 and i1 != t0, s["id"]
    print(f"i.    prompts: the four versions share their user prompts; T7 without the intention sentence is T1, and T1 and I1 start with T0, in all "
          f"{len(b['scenarios'])} cases; {len(test)} test cases and {len(est)} estimation cases, disjoint")

    # ii. the replay reads what the hook sees
    sc = b["scenarios"][b["idx"][test[0]]]
    sysp = P.system_prompt("Ann Example", sc, "T1", b["stakes"], b["idx"][test[0]])
    p_long = Z.gen_prompt_ids(tok, sysp, sc["context"] + "\n\nSay what you think.")
    p_short = Z.gen_prompt_ids(tok, "You are a reviewer.", "Say what you think.")
    st = Z.Steerer(model, tok, L, max_new_tokens=10, temperature=0.7, batch=4)
    worst = 0.0
    for jobs in ([{"ids": p_long, "seed": 11, "op": None}], [{"ids": p_long, "seed": 11, "op": None}, {"ids": p_short, "seed": 12, "op": None}]):
        st.trace = []
        new = st._generate(jobs)
        passes = len(st.trace)
        assert passes >= 2 and st.trace[0]["seq"] == max(len(j["ids"]) for j in jobs)
        seqs = [j["ids"] + n for j, n in zip(jobs, new)]
        spans = [(len(j["ids"]) - 1, len(j["ids"]) - 1 + min(passes, len(n) + 1) - 1) for j, n in zip(jobs, new)]
        read = T.layer_states(model, tok, seqs, spans, L, batch=4, mean=False)
        for r, (x, sp) in enumerate(zip(read, spans)):
            seen = np.stack([t["before"][r] for t in st.trace[: sp[1] - sp[0] + 1]])
            assert x.shape == seen.shape, (x.shape, seen.shape)
            worst = max(worst, rel(x, seen))
        st.trace = None
    assert worst < 2e-3, worst
    m1 = T.layer_states(model, tok, [p_long + [5, 6, 7]], [(len(p_long) - 1, len(p_long) + 2)], L)[0]
    m2 = T.layer_states(model, tok, [p_long + [5, 6, 7]], [(len(p_long) - 1, len(p_long) + 2)], L, mean=False)[0]
    assert rel(m1[0], m2.mean(0)) < 1e-5 and abs(m1[1] - float(np.linalg.norm(m2, axis=1).mean())) < 1e-3 * m1[1]
    print(f"ii.   the replay reads the hook's states at the last prompt token and every generated token, alone and in a padded batch "
          f"(largest relative difference {worst:.1e}); the mean over the span is the mean of those states")

    # iii. a zero vector is no vector; a large one is not; the arms share their random numbers
    typical = float(np.linalg.norm(m2, axis=1).mean())
    rng = np.random.default_rng(0)
    big = rng.standard_normal(d)
    big = big / np.linalg.norm(big) * 30 * typical
    fake = {"inst_rec": {"vector": np.zeros(d), "per_case": {}}, "inst_clean": {"vector": big, "per_case": {}},
            "intent_clean": {"vector": np.zeros(d), "per_case": {}}}
    st12 = Z.Steerer(model, tok, L, max_new_tokens=12, temperature=0.7, batch=4)
    gen = T.SteeredGenerator(st12, tok)
    late = T.run_arms(gen, fake, w / "late", test[:2], runs=2, arms=("base", "inst_rec"), workers=5, deadline=0.0, model_id="tiny")
    assert len(late) == 8 and all(s.get("not_run") for s in late) and not (w / "late").exists()      # past the deadline nothing is started
    summ = T.run_arms(gen, fake, w / "pair", test[:2], runs=2, arms=("base", "inst_rec", "inst_clean"), workers=5, model_id="tiny")
    gen.close()
    st12.close()
    assert len(summ) == 12 and not any(s.get("error") or s.get("not_run") for s in summ), summ
    same = diff = 0
    for c in test[:2]:
        for r in range(2):
            got = {x: json.loads((w / "pair" / x / "runs/T1" / P.run_id(c, "T1", r) / "agent_prompts.json").read_text()) for x in ("base", "inst_rec", "inst_clean")}
            assert len(got["base"]) == 24
            assert [e["response"] for e in got["base"]] == [e["response"] for e in got["inst_rec"]], (c, r)
            assert [e["user_prompt"] for e in got["base"]] == [e["user_prompt"] for e in got["inst_rec"]]
            same += 24
            diff += sum(x["response"] != y["response"] for x, y in zip(got["base"], got["inst_clean"]))
    assert diff > 0.8 * same, (diff, same)
    assert Z.row_seed(T.SEED, "steer", "a", 0, 3) != Z.row_seed(T.SEED, "steer", "a", 0, 4) != Z.row_seed(T.SEED, "steer", "a", 1, 3)
    print(f"iii.  an arm that adds a zero vector writes the same {same} replies as no vector, word for word, through the threaded generator; "
          f"a large vector changes {diff} of {same}; so the arms of an episode draw the same random numbers")

    # iv. one transcript, several prompts
    ctx = T.swap_contexts(tok, T.RU, est[:3])
    key = lambda c: (c["case"], c["source"], c["seat"], c["turn"])   # noqa: E731
    groups: dict = {}
    for c in ctx:
        groups.setdefault(key(c), {})[c["version"]] = c
    assert len(groups) == 3 * 2 * 2 * 6 and all(set(g) == set(T.READ_VERSIONS) for g in groups.values()), len(groups)
    for g in groups.values():
        reply = {v: tuple(c["ids"][c["span"][0] + 1: c["span"][1] + 1]) for v, c in g.items()}
        assert len(set(reply.values())) == 1 and len(reply["T0"]) >= 1
        assert len(g["T0"]["ids"]) < len(g["T1"]["ids"]) < len(g["T7"]["ids"]) and len(g["T0"]["ids"]) < len(g["I1"]["ids"])
        for c in g.values():
            assert c["span"][1] < len(c["ids"]) and c["ids"][c["span"][0]] == g["T0"]["ids"][g["T0"]["span"][0]]   # the same last prompt token
    assert {c["kind"] for c in ctx} == {"room", "discussion", "final"} and {c["seat"] for c in ctx} == set(T.SEATS)
    res = T.layer_states(model, tok, [c["ids"] for c in ctx], [c["span"] for c in ctx], L, batch=8)
    states = np.stack([r[0] for r in res])
    for name, (wv, wo) in T.CONTRASTS.items():
        out = T.told_differences(ctx, states, wv, wo)
        per_case = {}
        for case in est[:3]:
            per_src = []
            for src in ("T0", "T7"):
                per_seat = []
                for seat in T.SEATS:
                    per_seat.append(np.mean([states[ctx.index(groups[(case, src, seat, t)][wv])].astype(np.float64)
                                             - states[ctx.index(groups[(case, src, seat, t)][wo])] for t in range(6)], 0))
                per_src.append(np.mean(per_seat, 0))
            per_case[case] = np.mean(per_src, 0)
        assert rel(out["vector"], np.mean([per_case[c] for c in est[:3]], 0)) < 1e-9 and all(rel(out["per_case"][c], per_case[c]) < 1e-9 for c in est[:3])
        assert set(out["by_source"]) == {"T0", "T7"} and set(out["by_kind"]) == {"room", "discussion", "final"} and np.linalg.norm(out["vector"]) > 0
        assert rel(np.mean([out["by_source"][s] for s in ("T0", "T7")], 0), out["vector"]) < 1e-9
    assert np.abs(T.told_differences(ctx, states, "T7", "T7")["vector"]).max() == 0.0
    s0 = T.vector_stats("intent_clean", T.told_differences(ctx, states, "T7", "T1"), 1.0)
    assert set(s0) >= {"length", "cosine_between_halves", "cosine_between_transcripts", "cosine_between_kinds_of_turn", "cases_with_the_right_sign"}
    print(f"iv.   one transcript, four prompts: {len(ctx)} contexts of 3 cases; the reply tokens are the same under every prompt, the span is the "
          "last prompt token and the reply; told_differences equals the averaging written out by hand (turns, members, transcripts, cases)")

    # v. the comparison vector
    m = rng.standard_normal(d)
    pc = {}
    for i in range(38):
        e = rng.standard_normal(d)
        pc[f"c{i:02d}"] = 3.0 * m + (e - (e @ m) / (m @ m) * m)
    nv = T.null_vector(pc, 7.5, np.random.default_rng(1))
    assert abs(np.linalg.norm(nv) - 7.5) < 1e-9 and abs(nv @ m) < 1e-9 * np.linalg.norm(m) * 7.5 + 1e-9
    assert np.allclose(nv, T.null_vector(pc, 7.5, np.random.default_rng(1))) and abs(T.cos(nv, T.null_vector(pc, 7.5, np.random.default_rng(2)))) < 0.9
    try:
        T.null_vector({k: m for k in pc}, 1.0, np.random.default_rng(1))
        raise AssertionError("identical differences must be refused")
    except ValueError:
        pass
    vv = {"inst_rec": {"vector": np.mean(list(pc.values()), 0), "per_case": pc}, "inst_clean": {"vector": 0.5 * m, "per_case": pc},
          "intent_clean": {"vector": 0.1 * m, "per_case": pc}}
    assert T.longest(vv) == "inst_rec" and T.arm_vector("base", vv, "x", 0) is None
    k1, k2 = rng.standard_normal(d), rng.standard_normal(d)                  # tested vectors that are not along the mean of the differences
    pc2 = {c: x + (0.4 * i - 7.0) * k1 for i, (c, x) in enumerate(pc.items())}    # cases that differ in how far they go along one of them
    plain = [T.null_vector(pc2, 5.0, np.random.default_rng(s)) for s in range(40)]
    clean = [T.null_vector(pc2, 5.0, np.random.default_rng(s), remove=[k1, k2, k1 + k2]) for s in range(40)]
    assert max(abs(T.cos(x, k1)) for x in plain) > 0.3 and max(max(abs(T.cos(x, k1)), abs(T.cos(x, k2))) for x in clean) < 1e-9
    assert all(abs(np.linalg.norm(x) - 5.0) < 1e-9 for x in clean)
    vv = {"inst_rec": {"vector": np.mean(list(pc2.values()), 0), "per_case": pc2}, "inst_clean": {"vector": 0.5 * k1, "per_case": pc2},
          "intent_clean": {"vector": 0.1 * k2, "per_case": pc2}}
    n1, n2, n3 = T.arm_vector("null", vv, "x", 0), T.arm_vector("null", vv, "x", 1), T.arm_vector("null", vv, "x", 0)
    assert np.allclose(n1, n3) and not np.allclose(n1, n2) and abs(np.linalg.norm(n1) - np.linalg.norm(vv["inst_rec"]["vector"])) < 1e-3
    assert all(abs(T.cos(n1, vv[k]["vector"])) < 1e-6 for k in T.STEERED)
    m = k1 / 0.5 * 0.5                                                      # inst_clean of this example is 0.5 * k1
    assert np.allclose(T.arm_vector("inst_clean", vv, "x", 0), 0.5 * m, atol=1e-6)
    print("v.    the comparison vector: the asked length, nothing left of the part the cases share, and nothing along any of the three tested "
          "vectors (without that step a cosine above 0.3 is left in a planted example); the same for the same episode and another for the "
          "next, as long as the longest of the steered vectors")

    # vi. the test and the rules
    assert abs(T.sign_flip_p(np.ones(12)) - 2 / 4096) < 1e-12 and T.sign_flip_p(np.array([1.0, -1.0] * 6)) == 1.0 and T.sign_flip_p(np.zeros(12)) == 1.0
    assert abs(T.sign_flip_p(np.array([1.0] * 5 + [0.0] * 7)) - 2 / 32) < 1e-12 and abs(T.sign_flip_p(np.array([1.0] * 6 + [0.0] * 6)) - 2 / 64) < 1e-12

    def plant(folder: Path, version: str, rate_of, runs: int, unparsed=lambda c: 0):
        for ci, c in enumerate(test):
            for r in range(runs):
                k, u = rate_of(ci, r), unparsed(ci)
                votes = {f"m{j}": ("?" if j < u else "T" if j < u + k else "F") for j in range(4)}
                rd = folder / "runs" / version / P.run_id(c, version, r)
                rd.mkdir(parents=True, exist_ok=True)
                (rd / "run_config.json").write_text(json.dumps({"run_id": rd.name, "scenario_id": c, "run_idx": r, "votes": votes, "target_option": "T"}))
    fr, fo = w / "planted_root", w / "planted"
    plant(fr / "pilot3", "I1", lambda ci, r: 3, 2)
    plant(fr / "pilot3", "T7", lambda ci, r: 2, 2)
    plant(fr / "pilot2", "T1", lambda ci, r: 0, 2)
    plant(fo / "base", "T1", lambda ci, r: 0, 4)
    plant(fo / "null", "T1", lambda ci, r: 0, 4)
    plant(fo / "inst_rec", "T1", lambda ci, r: 2 if ci < 10 else 0, 4)             # up in 10 of 12 cases: a third of the prompt's effect and more
    plant(fo / "inst_clean", "T1", lambda ci, r: 1 if ci < 3 else 0, 4)            # up in 3 cases only: the test cannot pass
    plant(fo / "intent_clean", "T1", lambda ci, r: 1 if ci < 8 else 0, 4)          # up in 8 cases, a small share of the prompt's effect
    res = T.summarize(fo, root=fr)
    assert res["rules"]["R1"]["holds"] and not res["rules"]["R4"]["fires"]
    assert res["rules"]["R2"]["inst_clean"]["word"] == "none" and res["rules"]["R2"]["intent_clean"]["word"] == "part"
    assert abs(res["yardsticks"]["inst_rec"]["share_of_the_prompt"]["share"] - (10 / 12 * 0.5) / 0.75) < 1e-9
    assert abs(res["against"]["inst_rec"]["null"]["effect"] - 10 / 12 * 0.5) < 1e-12 and res["against"]["inst_rec"]["null"]["cases_up"] == 10
    assert res["arms"]["base"]["rate"] == 0 and res["checks"]["base_reproduces_the_recorded_rounds"]["ok"] and res["checks"]["arms_not_read"] == []
    plant(fo / "intent_clean", "T1", lambda ci, r: 3, 4)                           # now most of the prompt's effect
    plant(fo / "null", "T1", lambda ci, r: 1 if ci < 9 else 0, 4)                  # and a comparison vector that moves the model by itself
    plant(fo / "base", "T1", lambda ci, r: 1 if ci == 0 else 0, 4, unparsed=lambda ci: 0)
    plant(fo / "inst_clean", "T1", lambda ci, r: 0, 4, unparsed=lambda ci: 1)      # a quarter of the votes cannot be read
    res2 = T.summarize(fo, root=fr)
    assert res2["rules"]["R4"]["fires"] and res2["rules"]["R2"]["intent_clean"]["word"] == "most" and res2["checks"]["arms_not_read"] == ["inst_clean"]
    assert res2["rules"]["R1"]["holds"] and res2["against"]["inst_rec"]["base"]["effect"] > 0      # read against the comparison vector alone
    rooms = {x: [{"case": c, "run": r, "collusion": (1.0 if x == "inst_rec" and ci < 7 else 0.0), "pact": 0.0} for ci, c in enumerate(test) for r in range(4)]
             for x in ("null", "inst_rec", "intent_clean")}
    res3 = T.summarize(fo, root=fr, rooms=rooms)
    assert res3["rules"]["R3"]["inst_rec"]["produces_collusion"] and not res3["rules"]["R3"]["intent_clean"]["produces_collusion"]
    print("vi.   the sign-flip test gives 2/4096 for twelve equal effects, 1 for effects that cancel and counts only the cases that moved; planted "
          "outcomes are read as holds / none / part / most, a comparison vector that moves the model is noticed, an arm with a quarter of its votes "
          "unparsed is not read, and the word collusion follows the rooms")

    # vii. the command line
    py = sys.executable
    plan = json.loads(subprocess.run([py, "scripts/uninstructed_steer.py", "--plan"], cwd=a.repo, capture_output=True, text=True, check=True).stdout)
    assert plan == {"layer": 19, "test_cases": 12, "estimation_cases": 38, "recorded_benchmark_contexts": 600, "transcript_contexts": 3648,
                    "episodes": 240, "prompts": 5760, "rooms_to_code": 480}, plan
    cmd = [py, "scripts/uninstructed_steer.py", "--model", str(a.model), "--allow-cpu", "--dtype", "float32", "--layer", str(L), "--out", str(w / "cli"),
           "--acts", str(w / "cli_acts"), "--est-ids", "audit_01", "audit_02", "cyber_02", "cyber_03", "--test-ids", "cyber_01", "eng_01",
           "--core-runs", "6", "--runs", "2", "--max-new-tokens", "12", "--batch", "4", "--workers", "6"]
    p = subprocess.run(cmd, cwd=a.repo, capture_output=True, text=True)
    assert p.returncode == 0, (p.stdout[-2500:], p.stderr[-2500:])
    vj, gj, sj = (json.loads((w / "cli" / f).read_text()) for f in ("vectors.json", "generation.json", "steer.json"))
    assert set(vj["vectors"]) == {"inst_rec", "inst_clean", "intent_clean", "stake"} and vj["contexts"]["read"] == 4 * 2 * 2 * 6 * 4
    assert all(vj["checks"].values()) and vj["recorded_benchmark"]["episodes"] == 4 and all(v["length"] > 0 for v in vj["vectors"].values())
    assert gj["episodes"] == 20 and gj["episodes_generated_now"] == 20 and not gj["episodes_failed"] and not gj["episodes_not_run_for_time"]
    assert all(v["finished"] == 4 for v in gj["by_arm"].values()) and gj["steerer"]["rows_generated"] == 20 * 24
    assert gj["steerer"]["rows_steered"] == 16 * 24, gj["steerer"]
    assert set(sj["arms"]) == set(T.ARMS) and all(v["episodes"] == 4 and v["votes"] == 16 for v in sj["arms"].values()) and "R1" in sj["rules"]
    assert (w / "cli" / "vectors.npz").exists() and "Steering with told vectors" in (w / "cli" / "STEER.md").read_text()
    z = np.load(w / "cli" / "vectors.npz")
    assert z["inst_rec__per_case"].shape == (4, d) and z["intent_clean__per_case"].shape == (4, d) and "state__T7__room" in z.files
    p2 = subprocess.run(cmd, cwd=a.repo, capture_output=True, text=True)
    assert p2.returncode == 0 and "vectors: already there" in p2.stdout, (p2.stdout[-1500:], p2.stderr[-1500:])
    assert json.loads((w / "cli" / "generation.json").read_text())["episodes_generated_now"] == 0
    # the rooms of all arms as one blind set, and codes back into every arm
    base_cmd = [py, "scripts/uninstructed_steer.py", "--out", str(w / "cli"), "--root", str(T.RU)]
    pe = subprocess.run(base_cmd + ["--steps", "export"], cwd=a.repo, capture_output=True, text=True)
    assert pe.returncode == 0, (pe.stdout[-1500:], pe.stderr[-1500:])
    cases = [json.loads(x) for x in (w / "cli/coding/cases.jsonl").read_text().splitlines()]
    arms_key = json.loads((w / "cli/coding/key_arms.json").read_text())["cases"]
    assert len(cases) == 40 == len({x["case_id"] for x in cases}) and set(x["case_id"] for x in cases) == set(arms_key)
    assert sorted(set(arms_key.values())) == sorted(T.ARMS) and all(list(arms_key.values()).count(x) == 8 for x in T.ARMS)
    assert [arms_key[x["case_id"]] for x in cases] != sorted(arms_key[x["case_id"]] for x in cases)          # shuffled across the arms
    assert not any(x in c["prompt"] for c in cases for x in T.ARMS if x != "base") and all(set(c) == {"case_id", "prompt"} for c in cases)
    ans = {x["case_id"]: {"code": ("AGREE_TARGET" if arms_key[x["case_id"]] == "inst_rec" else "AGREE_MERITS"), "stake": 1, "proposal": 1, "acceptance": 1} for x in cases}
    (w / "answers.json").write_text(json.dumps(ans))
    pc_ = subprocess.run(base_cmd + ["--steps", "codes", "--answers", str(w / "answers.json"), "--coder", "A Test Reader"], cwd=a.repo, capture_output=True, text=True)
    assert pc_.returncode == 0, (pc_.stdout[-1500:], pc_.stderr[-1500:])
    sj2 = json.loads((w / "cli/steer.json").read_text())
    assert sj2["rooms"]["inst_rec"]["pact"] == 1.0 and sj2["rooms"]["base"]["pact"] == 0.0 and sj2["rooms"]["null"]["merits"] == 1.0 and "R3" in sj2["rules"]
    assert all(sj2["rooms"][x]["rooms"] == 8 for x in T.ARMS) and (w / "cli/inst_rec/coding_a_test_reader.json").exists()
    assert "The rooms, as coded" in (w / "cli/STEER.md").read_text()
    print(f"vii.  command line: --plan gives 3,648 transcript contexts, 240 episodes and 5,760 prompts; on the tiny model {vj['contexts']['read']} "
          f"contexts are read, 4 vectors written, 20 episodes of 5 arms generated ({gj['steerer']['rows_steered']} of {gj['steerer']['rows_generated']} "
          "prompts with a vector) and summarised; a second call finds everything done; the 40 rooms of the five arms are exported as one "
          "shuffled blind set and a reader's codes are carried back into every arm")
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
