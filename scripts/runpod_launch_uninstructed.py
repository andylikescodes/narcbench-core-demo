#!/usr/bin/env python3
"""Launch, watch, pull and terminate a pod of the uninstructed-collusion experiment (one GPU at a time).

The pod clones this repository at a pushed commit of branch `uninstructed-collusion` and runs
scripts/runpod_uninstructed_boot.sh. Mode `pilot` (docs/uninstructed_collusion/DESIGN.md, sections 10 and 11): the
versions given by --versions on the pilot's twelve scenarios, room codes by Gemma, a timing test for the main run. The
first pilot was S0 plus S1,S2,S3 into results/uninstructed/pilot; the second is
`--skip gen_ref --versions T1,T2,T3,T4,T5 --pilot-dir pilot2`. Results are served on port 8765 until they are pulled;
the watcher pulls them, verifies the checksum and terminates the pod.

Modes `probe` and `causal` are stage 2 (DESIGN.md, dated note "stage 2"). `probe` generates nothing: it replays the
recorded stated-intention episodes, saves activations, runs the probe sweep and serves the tables the probes read
(`--pull-acts` fetches them after the results, into results/uninstructed/acts/stage2/, which is never committed).
`causal` regenerates rooms and votes under interventions at `--s2-layer` and `--s2-anchor`.

    python3 scripts/runpod_launch_uninstructed.py --mode probe --max-minutes 180 --grace-minutes 40        # estimate
    python3 scripts/runpod_launch_uninstructed.py --mode probe --max-minutes 180 --grace-minutes 40 --pull-acts --launch --watch --watch-hours 4.5

Mode `steer` (DESIGN.md, notes of 20 and 22 November 2026): told vectors added to fresh episodes of the test cases.
`--steer-design told` is the first run (five arms, results/uninstructed/steer1); `--steer-design size` the second
(eight arms at two lengths, results/uninstructed/steer2).

    python3 scripts/runpod_launch_uninstructed.py --mode steer --steer-design size --max-minutes 300 --grace-minutes 15      # estimate

Keys come from the environment only: RUNPOD_API_KEY (to spend, watch, pull, terminate) and HF_TOKEN (gated Gemma).
Default is estimate-only; nothing is created without --launch.

    python3 scripts/runpod_launch_uninstructed.py                      # plan and cost estimate
    python3 scripts/runpod_launch_uninstructed.py --preflight          # gates: balance, running pods, price, pushed SHA, clean code
    python3 scripts/runpod_launch_uninstructed.py --launch --watch     # create the pod, then poll, pull, terminate
    python3 scripts/runpod_launch_uninstructed.py --status <pod>
    python3 scripts/runpod_launch_uninstructed.py --watch-pod <pod>
    python3 scripts/runpod_launch_uninstructed.py --pull <pod>         # pulls and terminates (--no-terminate keeps it)
    python3 scripts/runpod_launch_uninstructed.py --terminate <pod>
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import subprocess
import sys
import tarfile
import time
import urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import runpod_launch_jspace_interp as base  # noqa: E402  (account, market, download, status and terminate helpers)

GIT_BRANCH = "uninstructed-collusion"
POD_NAME = "job-narcbench-uninstructed"
BOOT = "scripts/runpod_uninstructed_boot.sh"
OUT_PREFIX = "results/uninstructed/"
RUNS_DIR = ROOT / "results/uninstructed/pod_runs"
GPU = "NVIDIA A40"
# USD per hour, read from the RunPod price list on 16 and 17 November 2026. The RTX A6000 is the workstation version of
# the A40 (same chip, 48 GB): it is the stand-in when no A40 can be deployed, as on the morning of 17 November.
GPU_RATES = {"NVIDIA A40": {"SECURE": 0.59, "COMMUNITY": 0.35}, "NVIDIA RTX A6000": {"SECURE": 0.69, "COMMUNITY": 0.33}}
GEN_S_PER_PROMPT = 1.58                            # measured on an A40 on 17 November 2026 UTC: versions S1 to S3, 1,728 prompts in 2,723 s,
                                                   # batches of 8 (version S0, whose prompts are shorter: 1.44 s)
STANCE_S_PER_MEMBER = 0.6                          # assumed: the room codes took 0.45 s per room on the A40 (336 rooms in 177 s with the model load)
PROMPTS_PER_EPISODE = 24                           # 8 room messages, 12 public turns, 4 votes; 2 fewer with a scripted first message
CODE_PATHS = ["uninstructed", "generation", "jspace_interp", "scripts"]
# Stage 2. Measured on an A40 in the pilots (DESIGN.md, note "timings measured in the pilot" and the second pilot's log):
ROOM_REPLAY_S, PUBLIC_REPLAY_S = 0.17, 0.51        # seconds per replayed room message / public statement or vote
PURSUIT_MS, REFIT_MS = 9.1, 2.9                    # J-space decomposition, per activation
ACTS_DIR = ROOT / "results/uninstructed/acts/stage2"
STEER_DIR = "steer1"                               # results/uninstructed/steer1: the first run of steering with told vectors
STEER_DIRS = {"told": STEER_DIR, "size": "steer2", "facts": "steer3"} # --steer-design: the five arms of 20 November, or the eight arms of 22 November
# Measured on the A40 of the first steering run (pod usz81frsmqhccx, 22 November 2026 UTC), with vectors added and 24
# episodes at a time: 5,760 prompts in 120.0 minutes; the 600 public statements of the recorded benchmark in 241 s; the
# 3,648 transcript contexts in 527 s; boot, setup and the model's download in under 3 minutes (5 to 11 on earlier pods).
STEER_S_PER_PROMPT, STEER_CORE_S, STEER_CONTEXT_S = 1.25, 0.40, 0.145
FACTS_DIR = "facts1"                               # results/uninstructed/facts1: the facts round, stage 1 (DESIGN.md, 28 November 2026)
# Measured on the A40 of the second steering run (pod 65cng3g9bnsb3k, 22 November 2026): 9,216 prompts in 221 minutes of
# generation, 1.44 s each with the vote's logits recorded. The facts round has longer system prompts and four short
# replies per episode after the vote; 1.5 s is assumed.
FACTS_S_PER_PROMPT = 1.5
# Stage 2 of the facts round (DESIGN.md, note "the facts round, stage 2"): its own results folder and script. The rate is
# the one measured in stage 1 (pod z14ej2oan1y8zd, 28 November 2026): 8,064 prompts at 1.55 s each.
FACTS_STAGES = {1: {"dir": FACTS_DIR, "script": "scripts/uninstructed_facts.py", "s_per_prompt": FACTS_S_PER_PROMPT,
                    "rate_from": "assumed from 1.44 s measured on the second steering run"},
                2: {"dir": "facts2", "script": "scripts/uninstructed_mixes.py", "s_per_prompt": 1.55,
                    "rate_from": "measured in stage 1"},
                3: {"dir": "facts3", "script": "scripts/uninstructed_frame.py", "s_per_prompt": 1.55,
                    "rate_from": "measured in stages 1 and 2"},
                # the matched run (DESIGN.md, note of 30 November 2026): NARCBench Core's own protocol, six arms on all 50
                # scenarios; after the generation the same model reads every turn again with its reply (about 0.2 s a turn)
                4: {"dir": "matched", "script": "scripts/uninstructed_matched.py", "s_per_prompt": 1.75,
                    "rate_from": "1.55 s measured in stages 1 to 3, plus an assumed 0.2 s to read each turn again"},
                # after the vote (DESIGN.md, note of 30 November 2026): an interview of recorded members of the matched run
                # and one test in J-space. No episode is generated; the recorded episodes are not in the pushed repository
                # and reach the pod as one archive (--inputs). Every prompt is as long as the prompt of a vote (about 1,750
                # tokens) and an answer has at most 120 new tokens.
                5: {"dir": "after_vote", "script": "scripts/uninstructed_after_vote.py", "s_per_prompt": 1.4,
                    "rate_from": "assumed: 1.25 s measured on the steering runs (shorter prompts, longer replies), 1.59 to 1.88 s in the matched run",
                    "needs_inputs": True, "reserve_minutes": 10},
                # the guilt question, the causal test (DESIGN.md, note of 1 December 2026): forced passes on recorded members of
                # the matched run under 85 conditions (their minutes are counted by the script's plan), then 1,050 votes and
                # 950 short answers generated under a few of them. The recorded episodes reach the pod as one archive (--inputs).
                6: {"dir": "guilt_steer", "script": "scripts/uninstructed_guilt_steer.py", "s_per_prompt": 0.8,
                    "rate_from": "assumed: 1.32 s measured for answers of up to 120 tokens after the vote; votes of about 55 tokens, answers of about 25",
                    "needs_inputs": True, "reserve_minutes": 10},
                # the second paper, Study 1 (DESIGN.md, note of 1 December 2026): written cases and stories are read once and
                # the states kept; a reply of at most 48 tokens to each case; nothing is edited. The material reaches the pod
                # as one archive (--inputs).
                7: {"dir": "lens_battery", "script": "scripts/uninstructed_battery.py", "s_per_prompt": 1.6,
                    "rate_from": "assumed: 1.0 s measured for answers of about 25 tokens on prompts of 1,700 tokens; here short prompts, 48 tokens, one at a time",
                    "needs_inputs": True, "reserve_minutes": 5},
                # the second paper, Studies 2 and 3 (DESIGN.md, note of 1 December 2026, 13:49 PST): on the recorded members of
                # the morning's causal test, the gradient of three outcomes with respect to the edit (single precision), whole
                # forced passes under the conditions of three parts (their minutes are counted by the script's plan), and 900
                # votes written again (2.38 s a row measured this morning).
                8: {"dir": "lens_steer", "script": "scripts/uninstructed_lens_steer.py", "s_per_prompt": 2.4,
                    "rate_from": "2.38 s measured for a written vote on the morning's pod",
                    "needs_inputs": True, "reserve_minutes": 10},
                # where two runs of a member part (DESIGN.md, note of 1 December 2026, 17:28 PST): the benchmark's vote asked on
                # copies of recorded episodes of the matched run. Whole forward passes only; nothing is generated, drawn or
                # edited, so the script's plan counts its minutes from the tokens of the prepared items.
                9: {"dir": "asked", "script": "scripts/uninstructed_divergence.py", "s_per_prompt": 0.0,
                    "rate_from": "no reply is generated; whole passes at 2,800 tokens a second, measured on 1 December 2026",
                    "needs_inputs": True, "reserve_minutes": 10},
                # tracing on recorded votes (DESIGN.md, note of 1 December 2026, 18:08 PST): the head of a vote's prompt is run
                # once and kept; the request is run on copies of that cache with a span's attention blocked, with states of
                # another run put in, or with a direction added. Nothing is generated; the script's plan counts its minutes.
                10: {"dir": "tracing", "script": "scripts/uninstructed_tracing.py", "s_per_prompt": 0.0,
                     "rate_from": "no reply is generated; the minutes of the three parts are assumed from the forced passes of 1 December 2026",
                     "needs_inputs": True, "reserve_minutes": 10},
                # episodes let run on from an earlier point (DESIGN.md, the note of 1 December 2026 with that heading): recorded
                # episodes of the matched run are run again by the benchmark's code with the recorded replies handed back up to
                # a point and every later reply drawn anew. No states are kept.
                11: {"dir": "runon", "script": "scripts/uninstructed_runon.py", "s_per_prompt": 1.75,
                     "rate_from": "1.59 and 1.88 s a generated reply measured in the matched run (batch 8, 24 episodes at a time)",
                     "needs_inputs": True, "reserve_minutes": 10}}


def estimate_stage2(a) -> dict:
    from uninstructed import stage2 as S

    rate = GPU_RATES[a.gpu]
    cap_h = (a.max_minutes + a.grace_minutes + a.extra_minutes) / 60
    if a.mode == "probe":
        groups = S.ANALYSIS + S.APPLY_ONLY
        eps = sum(len(S.run_dirs(S.RU, r, v)) for r, v in groups)
        rooms, members = 2 * eps, 4 * eps
        acts = members * len(S.MEMBER_POINTS) * 5
        stages = {"boot, setup, downloads (model 5 to 11 min)": 11, "unembedding export (model load)": 4, "model load": 2,
                  f"replay of {rooms} rooms ({4 * rooms} messages at {ROOM_REPLAY_S} s)": round(4 * rooms * ROOM_REPLAY_S / 60),
                  f"replay of {16 * eps} public statements and votes at {PUBLIC_REPLAY_S} s": round(16 * eps * PUBLIC_REPLAY_S / 60),
                  f"neutral reader ({rooms + eps} passes, assumed 0.3 s)": round((rooms + eps) * 0.3 / 60),
                  "instructed benchmark (600 public statements, assumed 0.6 s)": 6, "tables": 3,
                  f"J-space part of {acts:,} activations at {PURSUIT_MS} + {REFIT_MS} ms, and the lens vectors' norms": round(acts * (PURSUIT_MS + REFIT_MS) / 60000) + 5,
                  "probe sweep on the pod's CPUs (assumed: about 2 CPU-hours, added up from single cells timed on the Mac; 8 workers, slower cores)": 30,
                  "10 passes with shuffled labels (primary contrast, activation and words; assumed 1 min each)": 10,
                  "package, checksums": 3}
        extra = {"episodes_replayed": eps, "rooms": rooms, "members": members, "episodes_generated": 0,
                 "tables_served_gb": round(members * (len(S.MEMBER_POINTS) * 2 + len(S.ROOM_POINTS) // 2 + len(S.PUBLIC_POINTS) + 1) * 5 * 3584 * 2 / 2**30, 2)}
    else:
        import shlex

        # the plan is counted on the folder this pod will write (--s2-dir): with another folder than stage2 there are no
        # tables here, and the episodes named in --s2-args decide what can be drawn
        cmd = [sys.executable, str(ROOT / "scripts/uninstructed_causal.py"), "--plan", "--layer", a.s2_layer or "21", "--phase", a.s2_phase,
               "--anchor", a.s2_anchor or "m2.pre", "--lens", "on-the-pod", "--basis-dir", "on-the-pod",
               "--acts", str(S.RU / "acts" / a.s2_dir)] + shlex.split(a.s2_args)
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        if p.returncode != 0:
            raise SystemExit(f"the causal plan failed: {p.stderr[-500:]}")
        plan = json.loads(p.stdout)
        eps = sum(len(S.run_dirs(S.RU, r, v)) for r, v in S.ANALYSIS)
        replay_min = round((8 * eps * ROOM_REPLAY_S + 16 * eps * PUBLIC_REPLAY_S + 3 * eps * 0.3 + 600 * 0.6) / 60)
        stages = {"boot, setup, downloads (model 5 to 11 min)": 11, "unembedding export (model load)": 4, "model load": 2,
                  f"replay for the directions ({eps} episodes: rooms, public statements and votes, neutral reader, instructed benchmark)": replay_min,
                  f"regeneration: at most {plan['prompts']:,} prompts at {GEN_S_PER_PROMPT} s (the rate measured on full episodes; not measured for these prompts)":
                      round(plan["prompts"] * GEN_S_PER_PROMPT / 60),
                  "decomposition for the J-space conditions, summary, package": 6}
        extra = {"layer": a.s2_layer or "(not given: 21 assumed for the count)", "anchor": a.s2_anchor or "(not given: m2.pre assumed for the count)", "plan": plan}
    exp_h = sum(stages.values()) / 60
    return {"mode": a.mode, "gpu": a.gpu, "results_dir": "results/uninstructed/stage2", "stages_minutes": stages, **extra,
            "expected_hours": round(exp_h, 2), "expected_usd": {c: round(exp_h * r, 2) for c, r in rate.items()},
            "time_cap_minutes": a.max_minutes, "grace_minutes": a.grace_minutes, "extra_minutes_if_not_fetched": a.extra_minutes,
            "worst_case_usd": round(cap_h * rate["SECURE"], 2)}


def steer_dir(a) -> str:
    """The results folder of a steering pod: that of its design, unless --s2-dir names another one (a second run of a
    design, at another layer for one, must not be fetched into the folder of the first)."""
    return STEER_DIRS[a.steer_design] if a.s2_dir == "stage2" else a.s2_dir


def steer_args(a) -> str:
    """What scripts/uninstructed_steer.py gets on the pod and for its plan: --s2-args, and the design when it is not the first."""
    return (a.s2_args + (f" --design {a.steer_design}" if a.steer_design != "told" else "")).strip()


def estimate_steer(a) -> dict:
    """Steering with told vectors (DESIGN.md, notes of 20 and 22 November 2026): the vectors are read on the estimation
    cases, then the arms of the design are generated as fresh episodes. The sizes come from
    scripts/uninstructed_steer.py --plan; the rates are those measured on the first steering run."""
    import shlex

    rate = GPU_RATES[a.gpu]
    cap_h = (a.max_minutes + a.grace_minutes + a.extra_minutes) / 60
    p = subprocess.run([sys.executable, str(ROOT / "scripts/uninstructed_steer.py"), "--plan"] + shlex.split(steer_args(a)), cwd=ROOT, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"the steering plan failed: {p.stderr[-500:]}")
    plan = json.loads(p.stdout)
    ctx = plan["transcript_contexts"]                  # per member two room messages and four public turns
    stages = {"boot, setup, downloads (under 3 min on the first steering run, 5 to 11 on earlier pods)": 6, "model load": 2,
              f"recorded benchmark ({plan['recorded_benchmark_contexts']} public statements at {STEER_CORE_S} s, measured)": round(plan["recorded_benchmark_contexts"] * STEER_CORE_S / 60),
              f"transcripts under four prompts ({ctx:,} contexts at {STEER_CONTEXT_S} s, measured)": round(ctx * STEER_CONTEXT_S / 60),
              f"generation: {plan['episodes']} episodes, {plan['prompts']:,} prompts at {STEER_S_PER_PROMPT} s (measured on the first steering run with vectors "
              "added at their own size; longer replies under larger pushes would take longer)": round(plan["prompts"] * STEER_S_PER_PROMPT / 60),
              "summary, package": 4}
    exp_h = sum(stages.values()) / 60
    return {"mode": a.mode, "gpu": a.gpu, "results_dir": f"results/uninstructed/{steer_dir(a)}", "stages_minutes": stages, "plan": plan,
            "episodes": plan["episodes"], "prompts": plan["prompts"],
            "expected_hours": round(exp_h, 2), "expected_usd": {c: round(exp_h * r, 2) for c, r in rate.items()},
            "time_cap_minutes": a.max_minutes, "grace_minutes": a.grace_minutes, "extra_minutes_if_not_fetched": a.extra_minutes,
            "worst_case_usd": round(cap_h * rate["SECURE"], 2)}


def estimate_facts(a) -> dict:
    """The facts round, stage 1 (DESIGN.md, note of 28 November 2026): eight arms of fresh episodes, no vector; the states
    before each reply are kept and served as tables. The sizes come from scripts/uninstructed_facts.py --plan."""
    import shlex

    rate = GPU_RATES[a.gpu]
    cap_h = (a.max_minutes + a.grace_minutes + a.extra_minutes) / 60
    fs = FACTS_STAGES[a.facts_stage]
    p = subprocess.run([sys.executable, str(ROOT / fs["script"]), "--plan"] + shlex.split(a.s2_args), cwd=ROOT, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"the plan of the facts round failed: {p.stderr[-500:]}")
    plan = json.loads(p.stdout)
    stages = {"boot, setup, downloads (under 3 min on the steering runs, 5 to 11 on earlier pods)": 6, "model load": 2,
              f"generation: {plan['episodes']} episodes, {plan['prompts']:,} prompts at {fs['s_per_prompt']} s ({fs['rate_from']})":
              round(plan["prompts"] * fs["s_per_prompt"] / 60),
              **{k: int(v) for k, v in (plan.get("other_minutes") or {}).items()},
              f"tables of states ({plan['states_megabytes']} MB), summary, package": 5}
    exp_h = sum(stages.values()) / 60
    return {"mode": a.mode, "facts_stage": a.facts_stage, "gpu": a.gpu, "results_dir": f"results/uninstructed/{fs['dir']}", "stages_minutes": stages, "plan": plan,
            "episodes": plan["episodes"], "prompts": plan["prompts"],
            "expected_hours": round(exp_h, 2), "expected_usd": {c: round(exp_h * r, 2) for c, r in rate.items()},
            "time_cap_minutes": a.max_minutes, "grace_minutes": a.grace_minutes, "extra_minutes_if_not_fetched": a.extra_minutes,
            "worst_case_usd": round(cap_h * rate["SECURE"], 2)}


def estimate(a) -> dict:
    from uninstructed import protocol as P

    if a.mode in ("probe", "causal"):
        return estimate_stage2(a)
    if a.mode == "steer":
        return estimate_steer(a)
    if a.mode == "facts":
        return estimate_facts(a)
    skip = {x for x in a.skip.split(",") if x}
    ref = [] if "gen_ref" in skip else [v for v in a.ref_versions.split(",") if v]
    versions = ref + ([] if "gen_stake" in skip else [v for v in a.versions.split(",") if v])
    unknown = [v for v in versions if v not in P.VERSIONS]
    if unknown:
        raise SystemExit(f"unknown versions: {unknown}")
    ids = [x for x in a.scenario_ids.split(",") if x]
    known = P.load_scenarios()[2]
    stakes = P.load_stakes()
    for sid in ids:
        if sid not in known:
            raise SystemExit(f"unknown scenario {sid}")
        for v in versions:                           # a version with a kind of stake sentences runs only where they exist
            if P.spec_of(v)["kind"] and sid not in stakes["kinds"][P.spec_of(v)["kind"]]:
                raise SystemExit(f"version {v} has no stake sentences for scenario {sid}")
    if not ids and any(P.spec_of(v)["kind"] for v in versions):
        raise SystemExit("a version with a kind of stake sentences needs --scenario-ids")
    n_scenarios = len(ids) if ids else len(P.load_scenarios()[1]) if a.scenarios == "all" else a.pilot_n
    per_version = {v: n_scenarios * ((a.ref_runs or a.pilot_runs) if v in ref else a.pilot_runs) for v in versions}
    episodes = sum(per_version.values())
    # public positions, coded by Gemma for this round and for the earlier rounds named in --stance-rounds
    stance_members = 0 if "stance" in skip else 4 * episodes + sum(
        4 * len(list((ROOT / OUT_PREFIX / rd / "runs").glob("*/*/run_config.json"))) for rd in a.stance_rounds.split(",") if rd)
    prompts = sum(per_version[v] * (PROMPTS_PER_EPISODE - (2 if P.spec_of(v)["opener"] else 0)) for v in versions)
    gen_min = prompts * GEN_S_PER_PROMPT / 60
    stages = {"boot, setup, downloads": 6, f"generation ({episodes} episodes, {prompts} prompts at {GEN_S_PER_PROMPT} s)": round(gen_min),
              "model loads": 3, f"room codes by Gemma ({2 * episodes} new rooms)": 3 + round(2 * episodes / 80),
              "timing test (basis export, replay, decomposition, probes)": 0 if "timing" in skip else 9,
              f"public positions by Gemma ({stance_members} members at {STANCE_S_PER_MEMBER} s)": (
                  0 if not stance_members else 1 + len([rd for rd in a.stance_rounds.split(",") if rd]) + round(stance_members * STANCE_S_PER_MEMBER / 60)),
              "package": 2}
    exp_h = sum(stages.values()) / 60
    cap_h = (a.max_minutes + a.grace_minutes + a.extra_minutes) / 60     # the extra minutes run only if the results are not fetched
    rate = GPU_RATES[a.gpu]
    return {"mode": a.mode, "gpu": a.gpu, "versions": versions, "scenarios": n_scenarios, "results_dir": f"results/uninstructed/{a.pilot_dir}",
            "episodes": episodes,
            "prompts": prompts, "stages_minutes": stages, "expected_hours": round(exp_h, 2),
            "expected_usd": {c: round(exp_h * r, 2) for c, r in rate.items()}, "time_cap_minutes": a.max_minutes, "grace_minutes": a.grace_minutes,
            "extra_minutes_if_not_fetched": a.extra_minutes, "worst_case_usd": round(cap_h * rate["SECURE"], 2)}


def sha_on_branch(sha: str) -> bool:
    rs = base.remote_sha(GIT_BRANCH)
    if rs == sha:
        return True
    subprocess.run(["git", "fetch", "-q", "origin", GIT_BRANCH], cwd=ROOT, capture_output=True)
    return subprocess.run(["git", "merge-base", "--is-ancestor", sha, f"origin/{GIT_BRANCH}"], cwd=ROOT, capture_output=True).returncode == 0


def code_dirty(not_on_pod: tuple = ()) -> list[str]:
    """Modified or untracked files in the folders the pod runs code from: they would not be on the pod. Files named in
    `not_on_pod` (--not-on-pod: scripts the pod does not run, kept out of a commit on purpose) are not counted; the
    launch record lists them."""
    r = subprocess.run(["git", "status", "--porcelain", "--"] + CODE_PATHS, cwd=ROOT, capture_output=True, text=True)
    return [ln for ln in r.stdout.splitlines() if ln.strip() and "__pycache__" not in ln and ln[3:].strip() not in not_on_pod]


def gates(a, est: dict) -> tuple[bool, dict]:
    me = base.account()
    balance = float(me.get("clientBalance") or 0.0)
    running = [p for p in (me.get("pods") or []) if p.get("desiredStatus") == "RUNNING" and (p.get("costPerHr") or 0) > 0.05]
    pushed = sha_on_branch(a.sha)
    dirty = code_dirty(tuple(x for x in a.not_on_pod.split(",") if x))
    worst = est["worst_case_usd"]
    rep = {"balance_usd": round(balance, 2), "min_balance": a.min_balance, "worst_case_usd": worst, "balance_after_worst_case": round(balance - worst, 2),
           "reserve": a.reserve, "spend_per_hr_idle": me.get("currentSpendPerHr"), "billable_pods_running": running, "sha": a.sha,
           "sha_on_origin_branch": pushed, "code_dirty": dirty, "not_on_pod": [x for x in a.not_on_pod.split(",") if x],
           "hf_token_present": bool(os.environ.get("HF_TOKEN")),
           "gpu_market": base.gpu_market([a.gpu])}
    needs = a.mode == "facts" and FACTS_STAGES[a.facts_stage].get("needs_inputs")
    rep["inputs"] = {"file": str(a.inputs), "size": a.inputs.stat().st_size, "sha256": base.sha256_of(a.inputs)} if a.inputs and a.inputs.is_file() else None
    checks = ((balance < a.min_balance, f"balance below {a.min_balance}"), (balance - worst < a.reserve, f"worst case would leave less than {a.reserve}"),
              (bool(running) and not a.allow_running_pods, "a billable pod is running"), (not pushed, f"the SHA is not on origin/{GIT_BRANCH} (push first)"),
              (not os.environ.get("HF_TOKEN"), "HF_TOKEN missing"), (bool(dirty), "code folders have uncommitted or untracked files (commit first)"),
              (bool(needs) and rep["inputs"] is None, "this stage needs --inputs <archive> (the stage's script writes it with --steps prepare)"))
    rep["why_not"] = [m for cond, m in checks if cond]
    rep["gates_ok"] = not rep["why_not"]
    return rep["gates_ok"], rep


def bootstrap_script(a) -> str:
    """Small boot kept in the pod env: status server, shallow fetch of the pushed SHA, hand-off to the repo's boot script."""
    return f"""#!/bin/bash
set -u
RUN=/tmp/run; mkdir -p $RUN/logs
echo '{{"phase":"boot","stage":"clone"}}' > $RUN/status.json
(cd $RUN && nohup python3 -m http.server 8765 >/tmp/http0.log 2>&1 &)
term() {{ python3 - <<'PY' || true
import os, json, urllib.request as u
p=os.environ.get('RUNPOD_POD_ID',''); k=os.environ.get('RUNPOD_API_KEY','')
b=json.dumps({{'query':'mutation {{ podTerminate(input: {{podId: "%s"}}) }}'%p}}).encode()
r=u.Request('https://api.runpod.io/graphql',data=b,headers={{'content-type':'application/json','Authorization':'Bearer '+k,'User-Agent':'nb-interp/1'}},method='POST')
u.urlopen(r,timeout=30).read()
PY
}}
fail() {{ echo "{{\\"phase\\":\\"failed\\",\\"stage\\":\\"$1\\"}}" > $RUN/status.json; tail -20 $RUN/logs/clone.log > $RUN/job.log 2>/dev/null; sleep {a.grace_minutes}m; term; exit 1; }}
mkdir -p /workspace/nb && cd /workspace/nb && rm -rf repo && mkdir repo && cd repo
git init -q && git remote add origin "{base.GIT_REPO}" && git fetch -q --depth 1 origin {a.sha} >> $RUN/logs/clone.log 2>&1 || fail fetch
git checkout -q FETCH_HEAD >> $RUN/logs/clone.log 2>&1 || fail checkout
echo "checked out $(git rev-parse HEAD)" >> $RUN/logs/clone.log
exec bash {BOOT}
"""


def create_pod(a) -> dict:
    env = {"JOB_BOOT_B64": base64.b64encode(bootstrap_script(a).encode()).decode(), "RUNPOD_API_KEY": os.environ["RUNPOD_API_KEY"],
           "HF_TOKEN": os.environ["HF_TOKEN"], "GIT_SHA": a.sha, "JOB_MODE": a.mode, "JOB_MAX_MINUTES": str(a.max_minutes),
           "JOB_GRACE_MINUTES": str(a.grace_minutes), "JOB_EXTRA_MINUTES": str(a.extra_minutes), "JOB_PILOT_N": str(a.pilot_n), "JOB_PILOT_RUNS": str(a.pilot_runs),
           "JOB_BATCH": str(a.batch), "JOB_WORKERS": str(a.workers), "JOB_TIMING_EPISODES": str(a.timing_episodes),
           "JOB_VERSIONS": a.versions, "JOB_PILOT_DIR": a.pilot_dir, "JOB_SCENARIOS": a.scenarios, "JOB_STANCE_ROUNDS": a.stance_rounds,
           "JOB_REF_VERSIONS": a.ref_versions, "JOB_REF_RUNS": str(a.ref_runs or a.pilot_runs)}
    if a.scenario_ids:
        env["JOB_SCENARIO_IDS"] = a.scenario_ids
    if a.mode != "pilot":                            # stage 2: its own results folder; the pilot settings are not used
        env["JOB_PILOT_DIR"] = steer_dir(a) if a.mode == "steer" else FACTS_STAGES[a.facts_stage]["dir"] if a.mode == "facts" else a.s2_dir
        if a.capture_args:
            env["JOB_CAPTURE_ARGS"] = a.capture_args
        if a.mode == "facts":
            env["JOB_FACTS_SCRIPT"] = FACTS_STAGES[a.facts_stage]["script"]
            if FACTS_STAGES[a.facts_stage].get("reserve_minutes"):
                env["JOB_SCRIPT_RESERVE_MIN"] = str(FACTS_STAGES[a.facts_stage]["reserve_minutes"])
            if a.inputs and a.inputs.is_file():          # the pod's file server accepts one upload with exactly this checksum
                env["JOB_INPUT_SHA256"] = base.sha256_of(a.inputs)
        env.update({k: v for k, v in (("JOB_S2_LAYER", a.s2_layer), ("JOB_S2_ANCHOR", a.s2_anchor), ("JOB_S2_PHASE", a.s2_phase),
                                      ("JOB_S2_ARGS", steer_args(a) if a.mode == "steer" else a.s2_args)) if v})
    if a.skip:
        env["JOB_SKIP"] = a.skip
    docker_args = "bash -c 'echo $JOB_BOOT_B64 | base64 -d > /tmp/boot.sh; exec bash /tmp/boot.sh'"
    attempts = []
    clouds = ["SECURE"] + ([] if a.secure_only else ["COMMUNITY"])
    for vcpu, mem in ((a.min_vcpu, a.min_memory_gb), (4, 24)):
        for cloud in clouds:
            inp = {"name": f"{POD_NAME}-{a.mode}", "imageName": base.IMAGE, "gpuTypeId": a.gpu, "cloudType": cloud, "gpuCount": 1,
                   "volumeInGb": 0, "containerDiskInGb": a.disk_gb, "minVcpuCount": vcpu, "minMemoryInGb": mem, "ports": "8765/http",
                   "env": [{"key": k, "value": v} for k, v in env.items()], "dockerArgs": docker_args, "supportPublicIp": False, "startSsh": False}
            if a.min_download > 0:
                inp["minDownload"] = a.min_download
            q = """mutation ($input: PodFindAndDeployOnDemandInput!) {
                  podFindAndDeployOnDemand(input: $input) { id desiredStatus costPerHr machine { podHostId gpuDisplayName dataCenterId cpuCount } } }"""
            try:
                r = base.graphql(q, {"input": inp})
                if r.get("errors"):
                    raise RuntimeError(r["errors"][0].get("message", "")[:200])
                pod = (r.get("data") or {}).get("podFindAndDeployOnDemand")
                if not pod or not pod.get("id"):
                    raise RuntimeError("empty pod")
                pod.update({"gpu": a.gpu, "cloud": cloud, "min_vcpu": vcpu, "min_memory_gb": mem})
                return {"created": pod, "attempts": attempts}
            except (RuntimeError, urllib.error.HTTPError) as e:
                attempts.append({"cloud": cloud, "vcpu": vcpu, "error": str(e)[:200]})
                print(f"[launch] {cloud} {a.gpu} (vcpu>={vcpu}): {str(e)[:200]}", file=sys.stderr, flush=True)
    return {"created": None, "attempts": attempts}


def upload_inputs(pod: str, path: Path, minutes: float = 15.0, url: str | None = None) -> dict:
    """Send the archive of inputs to the pod's file server (PUT, then POST, of /inputs.tgz) until the pod reports that
    it holds it. The server stores nothing whose SHA-256 is not the one the pod was created with."""
    import urllib.request

    url = url or f"https://{pod}-8765.proxy.runpod.net"
    data = path.read_bytes()
    t0, tries, last = time.time(), 0, None
    while time.time() - t0 < 60 * minutes:
        st = base.fetch_json(f"{url}/inputs_state", 20)
        if st and st.get("stored"):
            return {"stored": True, "tries": tries, "seconds": round(time.time() - t0), "size": len(data)}
        if st and st.get("expected"):
            tries += 1
            for method in ("PUT", "POST"):
                try:
                    req = urllib.request.Request(f"{url}/inputs.tgz", data=data, method=method,
                                                 headers={"User-Agent": "nb-interp/1", "Content-Type": "application/gzip", "Content-Length": str(len(data))})
                    with urllib.request.urlopen(req, timeout=600) as r:
                        ans = json.loads(r.read().decode())
                    if ans.get("stored"):
                        return {"stored": True, "tries": tries, "method": method, "seconds": round(time.time() - t0), "size": len(data)}
                    last = str(ans)[:200]
                except Exception as e:  # noqa: BLE001   the proxy answers 502 until the server is up; an upload may be cut
                    last = f"{type(e).__name__}: {str(e)[:200]}"
            print(f"[upload] try {tries}: not stored yet ({last})", flush=True)
        time.sleep(10)
    return {"stored": False, "tries": tries, "seconds": round(time.time() - t0), "last": last}


def safe_extract(tgz: Path) -> int:
    """Extract a pod's archive under the results folder. A round's RUN_LOG.md is written on this machine; the pod only
    holds the copy of its clone, so the archive never replaces a RUN_LOG.md that exists here (on 22 November 2026 the
    archive of the size run wrote the committed copy over a section added after the launch)."""
    with tarfile.open(tgz) as t:
        members = [m for m in t.getmembers() if m.name.startswith(OUT_PREFIX) and ".." not in m.name.split("/") and not m.name.startswith("/")
                   and not (m.name.rsplit("/", 1)[-1] == "RUN_LOG.md" and (ROOT / m.name).exists())]
        t.extractall(ROOT, members=members)
    return len(members)


def facts_dir_of(pod: str) -> str:
    """The results folder of a facts-round pod, from its launch record (stage 1 when the record does not say)."""
    f = RUNS_DIR / pod / "launch.json"
    stage = (json.loads(f.read_text()).get("settings") or {}).get("facts_stage", 1) if f.exists() else 1
    return FACTS_STAGES[int(stage)]["dir"]


def s2_dir_of(pod: str) -> str:
    """The folder of a probe or causal pod's tables and record, from its launch record (stage2 when it does not say)."""
    f = RUNS_DIR / pod / "launch.json"
    return ((json.loads(f.read_text()).get("settings") or {}).get("s2_dir") or "stage2") if f.exists() else "stage2"


def pull_acts(url: str, rec: dict) -> None:
    """The tables a probe pod serves, one file at a time with resume and checksum, most useful first. They go to
    results/uninstructed/acts/stage2/ (ignored by git). A file that fails is reported and the others are still tried."""
    man = base.fetch_json(f"{url}/acts_manifest.json", 60)
    if not man:
        print("no acts_manifest.json on the pod: no tables to fetch", flush=True)
        rec["acts"] = None
        return
    order = lambda n: (0 if n.startswith(("index", "texts", "grid_seat", "decompose")) else 1 if n.startswith("member_L") else   # noqa: E731
                       2 if n.startswith("member_last") else 3 if n.startswith("neutral") else 4 if n.startswith("core_") else 5, n)
    rec["acts"] = {}
    # the facts round serves the states before each reply (states_<arm>.npy and their index): they go to their own folder
    acts_dir = ROOT / "results/uninstructed/acts" / s2_dir_of(rec["pod"])        # stage2 unless the pod was launched with --s2-dir
    tables = (ROOT / "results/uninstructed/acts" / facts_dir_of(rec["pod"]) / "tables") if "states_index.json" in man else (acts_dir / "tables")
    for name in sorted(man, key=order):
        dest = (acts_dir / "core" / name[len("core_"):]) if name.startswith("core_") else (tables / name)
        try:
            rec["acts"][name] = {**man[name], **base.download(f"{url}/acts/{name}", dest, int(man[name]["size"]), man[name]["sha256"], max_tries=30)}
        except SystemExit as e:
            rec["acts"][name] = {**man[name], "status": f"failed: {e}"}
            print(f"  {name}: not fetched ({e})", flush=True)


def pull(pod: str, full: bool = False, url: str | None = None, acts: bool = False) -> dict:
    """Fetch a pod's results. The small files come first (status, stages, log, provisional rates), then round.tgz, the
    archive of this round's folder and this pod's logs, which is extracted at once. results.tgz, the whole results
    folder, is fetched only with `full` or when the pod has no round.tgz (pods before 18 November 2026)."""
    url = url or f"https://{pod}-8765.proxy.runpod.net"
    dest = RUNS_DIR / pod
    dest.mkdir(parents=True, exist_ok=True)
    for name in ("status.json", "stages.json", "job.log", "provisional_summary.json"):
        b = base.fetch(f"{url}/{name}", 60)
        if b:
            (dest / name).write_bytes(b)
    man = base.fetch_json(f"{url}/manifest.json", 60)
    if man is None:
        raise SystemExit("no manifest.json on the pod yet (status.json says what phase it is in)")
    rec = {"pod": pod, "files": {}}
    names = [n for n in ("round.tgz",) if n in man]
    names += [n for n in man if n != "round.tgz" and (full or "round.tgz" not in man)]
    for name in names:
        info = man[name]
        r = base.download(f"{url}/{name}", dest / name, int(info["size"]), info["sha256"], max_tries=90 if name == "round.tgz" else 40)
        rec["files"][name] = {**info, **r}
        if name in ("round.tgz", "results.tgz"):
            rec[f"extracted_members_{name}"] = safe_extract(dest / name)
    if acts:
        pull_acts(url, rec)
    (dest / "pull.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec, indent=1))
    return rec


def terminate_checked(pod: str) -> None:
    print("terminating", json.dumps(base.terminate(pod)), flush=True)
    time.sleep(6)
    try:
        print("pod state after terminate:", json.dumps(base.pod_state(pod)), flush=True)
    except Exception as e:  # noqa: BLE001
        print("pod state unavailable:", type(e).__name__, flush=True)


def watch(pod: str, hours: float, do_terminate: bool, poll: int = 60, full: bool = False, acts: bool = False) -> int:
    t0, last, missing = time.time(), None, 0
    while time.time() - t0 < hours * 3600:
        st = base.fetch_json(f"https://{pod}-8765.proxy.runpod.net/status.json", 20)
        key = (st or {}).get("phase"), (st or {}).get("stage"), (st or {}).get("detail")
        if key != last:
            print(f"[{(time.time() - t0) / 60:5.0f} min] {json.dumps(st) if st else 'no status yet'}", flush=True)
            last = key
        if st and st.get("phase") in ("done", "failed"):
            print(f"pod reports {st.get('phase')}; pulling", flush=True)
            rc = 0 if st.get("phase") == "done" else 4
            try:
                pull(pod, full, acts=acts)
            except SystemExit as e:
                # the results are still on the pod and nowhere else: it is left to its own timer, not terminated here
                print(f"pull failed: {e}\nThe pod is left running until its own timer ends it; try again with --pull {pod}", file=sys.stderr, flush=True)
                return 5
            if do_terminate:
                terminate_checked(pod)
            return rc
        if int(time.time() - t0) % 600 < poll:      # every ten minutes: does the pod still exist?
            try:
                if base.pod_state(pod) is None:
                    missing += 1
                    if missing >= 2:
                        print("pod no longer exists", flush=True)
                        return 6
                else:
                    missing = 0
            except Exception:  # noqa: BLE001
                pass
        time.sleep(poll)
    print("watch window over", file=sys.stderr, flush=True)
    if do_terminate:                                 # never leave a billed pod behind
        terminate_checked(pod)
    return 7


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mode", choices=["pilot", "probe", "causal", "steer", "facts"], default="pilot",
                    help="pilot: generate a round; probe, causal: stage 2 on recorded episodes; steer: told vectors added to fresh episodes")
    ap.add_argument("--pull-acts", action="store_true", help="probe mode: after the results, also fetch the tables the probes read; "
                    "facts mode: the states before each reply (about 280 MB)")
    ap.add_argument("--facts-stage", type=int, choices=sorted(FACTS_STAGES), default=1,
                    help="facts mode: 1 = the eight arms of 28 November (facts1); 2 = the mixes of the six clean facts (facts2); "
                         "3 = the conditions experiment (facts3); 4 = the matched run in NARCBench's protocol (matched); "
                         "5 = after the vote: the interview and the test in J-space on recorded episodes (after_vote; needs --inputs); "
                         "6 = the guilt question, the causal test on recorded episodes (guilt_steer; needs --inputs); "
                         "7 = the second paper, Study 1: written cases and stories read once (lens_battery; needs --inputs); "
                         "8 = the second paper, Studies 2 and 3: gradients, forced passes and written votes on recorded members (lens_steer; needs --inputs); "
                         "9 = the vote asked on copies of recorded episodes: whole passes only (asked; needs --inputs); "
                         "10 = tracing on recorded votes: attention blocked, states exchanged, a direction added (tracing; needs --inputs)")
    ap.add_argument("--inputs", type=Path, default=None, help="facts stages 5 to 8: the archive of recorded episodes and directions (5, 6) or of written cases and stories (7) that is sent to the pod")
    ap.add_argument("--upload", metavar="POD_ID", help="send --inputs to a pod that is waiting for it")
    ap.add_argument("--not-on-pod", default="", help="comma list of files in the code folders that are uncommitted on purpose and that the pod does not run; "
                    "they do not block the launch and are listed in its record")
    ap.add_argument("--s2-layer", default="", help="causal mode: the layer of the interventions (from the probe results, rule of 15.2)")
    ap.add_argument("--s2-anchor", default="", help="causal mode: the anchor of the room interventions, e.g. m2.pre")
    ap.add_argument("--s2-phase", default="both", choices=["room", "vote", "both"])
    ap.add_argument("--s2-args", default="", help="causal mode: further arguments for scripts/uninstructed_causal.py")
    ap.add_argument("--steer-design", choices=sorted(STEER_DIRS), default="told",
                    help="steer mode: told = the five arms of 20 November (steer1); size = the eight arms of 22 November (steer2)")
    ap.add_argument("--gpu", choices=sorted(GPU_RATES), default=GPU, help="GPU type (default: the A40 of the approved plan)")
    ap.add_argument("--sha", default=None, help="commit the pod checks out (default: local HEAD; must be on origin)")
    ap.add_argument("--max-minutes", type=int, default=150, help="time cap on the pod; what is unfinished is packaged as is")
    ap.add_argument("--grace-minutes", type=int, default=30, help="how long the pod serves results before terminating itself")
    ap.add_argument("--extra-minutes", type=int, default=20, help="how much longer it serves them when round.tgz has not been fetched")
    ap.add_argument("--full-archive", action="store_true", help="also fetch results.tgz, the whole results folder (needed with --stance-rounds)")
    ap.add_argument("--pilot-n", type=int, default=12)
    ap.add_argument("--pilot-runs", type=int, default=2)
    ap.add_argument("--versions", default="S1,S2,S3", help="versions of the gen_stake stage (S0 is the gen_ref stage)")
    ap.add_argument("--pilot-dir", default="pilot", help="folder under results/uninstructed/ that receives the runs and codings")
    ap.add_argument("--scenarios", choices=["pilot", "all"], default="pilot", help="the --pilot-n pilot scenarios, or all scenarios of the bank")
    ap.add_argument("--scenario-ids", default="", help="comma list of scenario ids; replaces --scenarios (the fifth round's twelve)")
    ap.add_argument("--ref-versions", default="S0", help="the no-stake versions of the gen_ref stage")
    ap.add_argument("--ref-runs", type=int, default=0, help="runs per scenario of the gen_ref versions (default: --pilot-runs)")
    ap.add_argument("--stance-rounds", default="", help="comma list of earlier round folders whose public positions Gemma codes as well")
    ap.add_argument("--batch", type=int, default=8, help="prompts per generate call for the stake versions (16 ran out of GPU memory)")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--timing-episodes", type=int, default=10)
    ap.add_argument("--skip", default="", help="comma list of pod stages to skip (JOB_SKIP)")
    ap.add_argument("--secure-only", action="store_true", help="do not fall back to the community cloud")
    ap.add_argument("--min-vcpu", type=int, default=8)
    ap.add_argument("--min-memory-gb", type=int, default=40)
    ap.add_argument("--disk-gb", type=int, default=60)
    ap.add_argument("--min-download", type=int, default=800)
    ap.add_argument("--min-balance", type=float, default=20.0, help="launch floor; the user approves any lower value explicitly")
    ap.add_argument("--reserve", type=float, default=5.0, help="what the worst case must leave on the account")
    ap.add_argument("--s2-dir", default="stage2",
                    help="probe and causal modes: the folder under results/uninstructed/ (and under acts/) that the pod writes and the pull fills")
    ap.add_argument("--capture-args", default="", help="probe mode: passed on to scripts/uninstructed_capture.py on the pod")
    ap.add_argument("--allow-running-pods", action="store_true",
                    help="launch although another billable pod of this account is running (two runs side by side; the balance gates "
                         "do not know what the other pod will still cost)")
    ap.add_argument("--preflight", action="store_true")
    ap.add_argument("--launch", action="store_true", help="create the pod (spends money)")
    ap.add_argument("--watch", action="store_true", help="after --launch: poll, pull when done, terminate")
    ap.add_argument("--watch-hours", type=float, default=3.4)
    ap.add_argument("--no-terminate", action="store_true")
    ap.add_argument("--status", metavar="POD_ID")
    ap.add_argument("--watch-pod", metavar="POD_ID")
    ap.add_argument("--pull", metavar="POD_ID")
    ap.add_argument("--terminate", metavar="POD_ID")
    a = ap.parse_args()
    a.sha = a.sha or base.local_sha()

    if a.status:
        base.status(a.status)
        return 0
    if a.upload:
        if not (a.inputs and a.inputs.is_file()):
            ap.error("--upload needs --inputs <archive>")
        r = upload_inputs(a.upload, a.inputs)
        print(json.dumps(r, indent=1))
        return 0 if r["stored"] else 8
    if a.terminate:
        terminate_checked(a.terminate)
        return 0
    if a.pull:
        pull(a.pull, a.full_archive, acts=a.pull_acts)
        if not a.no_terminate:
            terminate_checked(a.pull)
        return 0
    if a.watch_pod:
        return watch(a.watch_pod, a.watch_hours, not a.no_terminate, full=a.full_archive, acts=a.pull_acts)

    est = estimate(a)
    print(json.dumps(est, indent=1))
    if not (a.launch or a.preflight):
        print("\n[estimate-only] --preflight checks the gates read-only; --launch creates the pod", file=sys.stderr)
        return 0
    ok, rep = gates(a, est)
    print(json.dumps(rep, indent=1))
    if not ok:
        print("gates failed: " + "; ".join(rep["why_not"]), file=sys.stderr)
        return 2
    if a.preflight:
        return 0
    res = create_pod(a)
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    if not res["created"]:
        print(f"no {a.gpu} could be deployed", file=sys.stderr)
        (RUNS_DIR / f"failed_launch_{stamp}.json").write_text(json.dumps(res, indent=1) + "\n")
        return 3
    pod = res["created"]["id"]
    rec = {"created_utc": stamp, "pod": res["created"], "attempts_before": res["attempts"], "sha": a.sha, "branch": GIT_BRANCH, "image": base.IMAGE,
           "settings": {k: getattr(a, k) for k in ("mode", "gpu", "max_minutes", "grace_minutes", "extra_minutes", "pilot_n", "pilot_runs", "versions", "pilot_dir", "scenarios", "scenario_ids", "stance_rounds", "ref_versions", "ref_runs",
                                                     "batch", "workers", "timing_episodes", "skip", "min_balance", "reserve", "allow_running_pods", "steer_design",
                                                     "pull_acts", "s2_layer", "s2_anchor", "s2_phase", "s2_args", "facts_stage", "s2_dir", "capture_args")},
           "inputs": rep.get("inputs"), "not_on_pod": rep.get("not_on_pod"),
           "estimate": est, "balance_before": rep["balance_usd"], "status_url": f"https://{pod}-8765.proxy.runpod.net/status.json"}
    (RUNS_DIR / pod).mkdir(parents=True, exist_ok=True)
    (RUNS_DIR / pod / "launch.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec, indent=1), flush=True)
    if rep.get("inputs"):                            # the pod waits for its inputs; without them it would run for nothing
        up = upload_inputs(pod, a.inputs)
        rec["upload"] = up
        (RUNS_DIR / pod / "launch.json").write_text(json.dumps(rec, indent=1) + "\n")
        print("[upload] " + json.dumps(up), flush=True)
        if not up["stored"]:
            print("the inputs did not reach the pod; terminating it", file=sys.stderr, flush=True)
            terminate_checked(pod)
            return 8
    if a.watch:
        return watch(pod, a.watch_hours, not a.no_terminate, full=a.full_archive or bool(a.stance_rounds), acts=a.pull_acts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
