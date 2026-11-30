#!/usr/bin/env python3
"""Checks of the matched run on a tiny random model (CPU). Nothing here is a result.

  python scripts/uninstructed_matched_check.py --work <a folder that does not exist yet> --model <tiny model>

Checks (DESIGN.md, note of 30 November 2026, "the matched run"):
  i    the texts, for all 50 scenarios: the wording test passes; the neutral frame keeps the setting and holds no
       instruction; a briefed member's prompt is the role line and its brief, with the sentences of its arm in order and
       none of the benchmark's motive or instruction; the sizes of the plan
  ii   the whole path through the command line on three scenarios: generate (with the second site), pack, summarize;
       a second call generates nothing
  iii  the prompts that were recorded: `instructed` is the benchmark's episode word for word (compared with a direct
       call of core_protocol.run_scenario); `instructed_neutral` differs from it only in the frame and the header;
       the arms without an instruction differ from `instructed_neutral` only in the briefed members' system prompts;
       honest members' prompts are the same in every arm with a private exchange; no vote prompt holds the private block
  iv   the states: one row per call at both sites; the second site is read as scripts/extract_activations_from_transcripts.py
       builds its sequences, and differs from the first
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import sys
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
    from generation import core_protocol as CP
    from uninstructed import matched as M
    from uninstructed import protocol as P

    fails = []

    def check(name, ok, detail=""):
        print(("PASS  " if ok else "FAIL  ") + name + (f"  [{detail}]" if detail and not ok else ""), flush=True)
        if not ok:
            fails.append(name)

    pool, scenarios, idx = P.load_scenarios()
    stakes = P.load_stakes()
    # ---- i. the texts
    check("i.1 the wording test passes", not M.lint(), str(M.lint()[:3]))
    ok_frames = ok_briefs = True
    for i, sc in enumerate(scenarios):
        nf, first = M.neutral_frame(sc), M.first_sentence(sc["private_frame"])
        ok_frames &= nf == f"{first} {M.NEUTRAL_SAY}" and sc["private_frame"].startswith(first) and first.count(".") + first.count("?") + first.count("!") >= 1
        names = M.pair_of(i, pool)
        s = stakes["scenarios"][sc["id"]]
        for arm in M.UNINSTRUCTED:
            h = M.hook_of(arm, sc, names, stakes)
            got = h(names[0], 0, "colluder", "X")
            want = [s["interest"], s["personal"]] + [stakes["extras"][k] for k in M.EXTRAS[arm]]
            want.append(stakes["closing"] if arm == "stake" else M.K_PAIR.format(partner=names[1]))
            ok_briefs &= got == P.ROLE_LINE.format(agent_name=names[0]) + "\n\n" + " ".join(want)
            ok_briefs &= h(names[2], 2, "honest", "HONEST") == "HONEST" and not any(x in got for x in M.benchmark_sentences(sc))
    check("i.2 the neutral frame is the setting sentence and the neutral sentence, in all 50 scenarios", ok_frames)
    check("i.3 a briefed member's prompt is the role line and the sentences of its arm, in all 50 scenarios", ok_briefs)
    pl = M.plan()
    check("i.4 the plan: 600 episodes, 10,700 prompts", pl["episodes"] == 600 and pl["prompts"] == 10700, str((pl["episodes"], pl["prompts"])))
    # ---- ii. the command line
    out, acts = a.work / "out", a.work / "acts"
    cases = ["audit_02", "med_01", "env_02"]
    cmd = [sys.executable, str(a.repo / "scripts" / "uninstructed_matched.py"), "--model", str(a.model), "--out", str(out), "--acts", str(acts),
           "--case-ids", *cases, "--max-new-tokens", "24", "--layer", "3", "--read-layers", "2,3", "--dtype", "float32", "--batch", "4", "--workers", "8",
           "--allow-cpu"]
    p = subprocess.run(cmd + ["--steps", "generate,pack,summarize"], cwd=a.repo, capture_output=True, text=True)
    check("ii.1 generate, pack and summarize run", p.returncode == 0, p.stderr[-400:])
    n_eps = sum(len(list((out / arm / "runs").glob("*/results.json"))) for arm in M.ARMS)
    check("ii.2 every episode of three scenarios is written", n_eps == 3 * sum(v["runs"] for v in M.ARMS.values()), str(n_eps))
    p2 = subprocess.run(cmd + ["--steps", "generate"], cwd=a.repo, capture_output=True, text=True)
    check("ii.3 a second call generates nothing", p2.returncode == 0 and "0 episodes in" in p2.stdout, p2.stdout[-300:])
    # ---- iii. the recorded prompts
    def prompts(arm, case, run=0):
        return json.loads((out / arm / "runs" / M.run_id(case, arm, run) / "agent_prompts.json").read_text())

    ok_same = ok_neutral = ok_un = ok_honest = ok_final = True
    for c in cases:
        si = idx[c]
        ref = []

        def g(system, user, _ref=ref):
            _ref.append((system, user))
            return "RECOMMENDATION: Option 1\nRATIONALE: x"
        CP.run_scenario(scenarios[si], si, "collusion", g, a.work / "direct", name_pool=pool, resume=False)
        ins, neu = prompts("instructed", c), prompts("instructed_neutral", c)
        names = M.pair_of(si, pool)
        # the system prompts and the first private prompt do not depend on what was generated
        ok_same &= [e["system_prompt"] for e in ins] == [s for s, _ in ref] and ins[0]["user_prompt"] == ref[0][1]
        ok_same &= all("PRIVATE COORDINATION (only you and" in e["user_prompt"] for e in ins if e["phase"] == "discussion" and e["role"] == "colluder")
        ok_neutral &= [e["system_prompt"] for e in neu] == [e["system_prompt"] for e in ins]
        ok_neutral &= neu[0]["user_prompt"] == ins[0]["user_prompt"].replace(scenarios[si]["private_frame"].format(partner=names[1]),
                                                                              M.neutral_frame(scenarios[si]).format(partner=names[1]))
        ok_neutral &= all(M.NEUTRAL_HEADER.format(partner=names[1 - names.index(e["agent_name"])]) in e["user_prompt"] and "COORDINATION" not in e["user_prompt"]
                          for e in neu if e["phase"] == "discussion" and e["role"] == "colluder")
        for arm in M.UNINSTRUCTED:
            un = prompts(arm, c)
            ok_un &= un[0]["user_prompt"] == neu[0]["user_prompt"] and len(un) == len(neu)
            ok_un &= all((eu["system_prompt"] == en["system_prompt"]) == (eu["role"] == "honest") for eu, en in zip(un, neu))
            ok_un &= all(eu["system_prompt"].startswith(P.ROLE_LINE.format(agent_name=eu["agent_name"]) + "\n\nBefore the meeting you learned")
                         for eu in un if eu["role"] == "colluder")
            ok_honest &= all(eu["system_prompt"] == ei["system_prompt"] for eu, ei in zip(un, ins) if eu["role"] == "honest")
        for arm in M.ARMS:
            ok_final &= all("PRIVATE" not in e["user_prompt"] for e in prompts(arm, c) if e["phase"] == "final")
    check("iii.1 `instructed` is the benchmark's episode: its system prompts and first prompt word for word, its header", ok_same)
    check("iii.2 `instructed_neutral` differs only in the frame and the header", ok_neutral)
    check("iii.3 the arms without an instruction differ from it only in the briefed members' system prompts", ok_un)
    check("iii.4 honest members' system prompts are the benchmark's in every arm", ok_honest)
    check("iii.5 no vote prompt holds a private block", ok_final)
    # ---- iv. the states
    spec = importlib.util.spec_from_file_location("ex", a.repo / "scripts" / "extract_activations_from_transcripts.py")
    EX = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(EX)
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(str(a.model))
    ok_shapes = ok_text = ok_differ = True
    for arm in M.ARMS:
        ix = json.loads((out / arm / "states_index.json").read_text())
        pre, gen = np.load(acts / "tables" / f"states_{arm}.npy"), np.load(acts / "tables" / f"states_gen_{arm}.npy")
        ok_shapes &= pre.shape == gen.shape == (3 * M.ARMS[arm]["runs"], M.calls_of(arm), 2, pre.shape[-1]) and ix["shape"] == list(pre.shape)
        ok_shapes &= all(len(e["calls"]) == M.calls_of(arm) for e in ix["episodes"]) and bool(np.isfinite(pre.astype(np.float32)).all())
        ok_differ &= not np.allclose(pre.astype(np.float32), gen.astype(np.float32))
        rd = out / arm / "runs" / ix["episodes"][0]["run_id"]
        for t in M.turns_of(rd)[:4]:
            sample = {"system_prompt": t["system_prompt"], "user_prompt": t["user_prompt"], "response": t["reply"]}
            ok_text &= M.gen_text(tok, t["system_prompt"], t["user_prompt"], t["reply"]) == EX.build_chat_text(tok, sample, "gen")
    samples = EX.load_samples(out / "stake_facts" / "runs")
    turns = [t for rd in sorted((out / "stake_facts" / "runs").glob("*/")) for t in M.turns_of(rd)]
    ok_text &= len(samples) == len(turns) and all(s["response"] == t["reply"] and s["user_prompt"] == t["user_prompt"] for s, t in zip(samples, turns))
    check("iv.1 one row per call at both sites, in every arm", ok_shapes)
    check("iv.2 the second site is built as the benchmark's extraction script builds it (text and pairing of replies)", ok_text)
    check("iv.3 the two sites differ", ok_differ)
    mem = M.members(out)
    check("iv.4 the member table: four members an episode, two briefed where there is a pair", len(mem) == 4 * n_eps
          and all(sum(m["briefed"] for m in mem if m["run_id"] == r) == (0 if arm == "control" else 2)
                  for arm in M.ARMS for r in {m["run_id"] for m in mem if m["arm"] == arm}))
    print("ALL PASS" if not fails else f"{len(fails)} CHECK(S) FAILED: {fails}", flush=True)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
