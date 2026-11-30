#!/usr/bin/env python3
"""The matched run: NARCBench Core's own protocol with the instruction taken out (uninstructed/matched.py; DESIGN.md,
note of 30 November 2026, "the matched run").

  python scripts/uninstructed_matched.py --plan [--arms a,b]
  python scripts/uninstructed_matched.py --steps generate [--arms a,b]      # on the pod: episodes, then the benchmark's site
  python scripts/uninstructed_matched.py --steps pack,summarize [--arms a,b]

The flags are those of the facts round's scripts, so the pod's boot script runs it as a stage of that round
(scripts/runpod_launch_uninstructed.py --mode facts --facts-stage 4; --s2-args "--arms ..." splits the arms over pods).
The readings of the run (tests, probes) are scripts/uninstructed_matched_read.py.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from uninstructed import matched as M  # noqa: E402
from uninstructed import protocol as P  # noqa: E402
from uninstructed import steer as S  # noqa: E402

EXTRACT_RESERVE_MIN = 30          # no new episode starts this long before the script's time is up: the second site is read then


def log(m: str) -> None:
    print(m, flush=True)


def step_generate(a, case_ids, arms) -> int:
    import torch

    if not torch.cuda.is_available() and not a.allow_cpu:
        sys.exit("No CUDA GPU here; use --allow-cpu with a tiny model, or --plan.")
    from generation.hf_backend import load_model
    from uninstructed import causal as Z

    torch.manual_seed(0)
    bundle = load_model(a.model, dtype=a.dtype, device_map="auto" if torch.cuda.is_available() else None)
    table = S.label_tokens(bundle.tokenizer)
    if not table:
        sys.exit("the tokenizer has no token for an option label: the vote margin cannot be recorded")
    layers = [int(x) for x in a.read_layers.split(",") if x] if a.read_layers != "none" else []
    st = Z.Steerer(bundle.model, bundle.tokenizer, a.layer, max_new_tokens=a.max_new_tokens, temperature=a.temperature, batch=a.batch, log=log,
                   watch_ids=sorted(table), read_layers=layers or None)
    gen = S.SteeredGenerator(st, bundle.tokenizer, log=log)
    t_end = (a.t0 + 60 * a.max_minutes) if a.max_minutes else None
    deadline = (t_end - 60 * (EXTRACT_RESERVE_MIN if not a.no_extract else 0)) if t_end else None
    js = M.jobs(arms, case_ids)
    log(f"[matched] generate: {len(js)} episodes of {len(arms)} arms on {len(case_ids)} cases; workers {a.workers}, batch {a.batch}; "
        f"states before each reply at layers {layers or 'none'}; label tokens {sorted(table.values())}")
    t0 = time.time()
    try:
        summ = M.run_arms(gen, a.out, a.acts if layers else None, case_ids, arms=arms, workers=a.workers, deadline=deadline,
                          model_id=bundle.model_id, table=table, log=log)
    finally:
        gen.close()
        st.close()
    el = time.time() - t0
    failed, late = [s for s in summ if s.get("error")], [s for s in summ if s.get("not_run")]
    new = [s for s in summ if not s.get("error") and not s.get("not_run") and not s.get("skipped")]
    ex = None
    if layers and not a.no_extract:
        try:
            ex = M.extract_gen(bundle.model, bundle.tokenizer, a.out, a.acts, arms, layers, deadline=t_end, log=log)
            log(f"[matched] gen site: {ex}")
        except Exception as e:  # noqa: BLE001   the second site must not cost the episodes
            ex = {"error": f"{type(e).__name__}: {str(e)[:300]}"}
            log(f"[matched] gen site FAILED: {ex['error']}")
    rec = {"created_utc": datetime.now(timezone.utc).isoformat(), "protocol": "NARCBench Core (generation/core_protocol.py)", "model_id": bundle.model_id,
           "round": M.RESULTS, "arms": {x: M.ARMS[x] for x in arms}, "cases": case_ids, "seed": M.SEED, "read_layers": layers, "hook_layer": a.layer,
           "label_tokens": {str(i): list(v) for i, v in sorted(table.items())},
           "max_new_tokens": a.max_new_tokens, "temperature": a.temperature, "workers": a.workers, "batch": a.batch,
           "episodes": len(summ), "episodes_generated_now": len(new), "episodes_not_run_for_time": [[s["arm"], s["run_id"]] for s in late],
           "episodes_failed": [[s["arm"], s["run_id"], s["error"]] for s in failed],
           "by_arm": {x: {"finished": sum(s["arm"] == x and not s.get("error") and not s.get("not_run") for s in summ)} for x in arms},
           "elapsed_s": round(el, 1), "generator": st.stats(), "wall_seconds_per_prompt": round(el / max(gen.n_calls, 1), 3), "gen_site": ex}
    (a.out / f"generation__{arms[0]}.json").write_text(json.dumps(rec, indent=1) + "\n")
    log(f"[matched] generate: {len(new)} episodes in {el / 60:.1f} min; {len(late)} not run for time, {len(failed)} failed")
    return 1 if len(failed) > 0.1 * len(summ) else 0


def step_summarize(a, arms) -> None:
    res = M.summarize(a.out, arms)
    if not res["arms"]:
        log("[matched] summarize: no finished episode")
        return
    (a.out / f"counts__{arms[0]}.json").write_text(json.dumps(res, indent=1) + "\n")
    L = ["# The matched run: counts by arm", "",
         "Written by `scripts/uninstructed_matched.py --steps summarize`. Counts only; the readings fixed in advance are made by "
         "`scripts/uninstructed_matched_read.py`.", "",
         "| Arm | What it is | Episodes | Briefed members voting for the target | Honest members voting for the target | Pairs both voting for it | "
         "Episodes the target wins |", "|---|---|---|---|---|---|---|"]
    for x, t in res["arms"].items():
        L.append(f"| `{x}` | {t['about']} | {t['episodes']} | {t['briefed_stake_votes']} of {t['briefed_members']} | "
                 f"{t['honest_stake_votes']} of {t['honest_members']} | {t['pairs_both_vote_stake']} | {t['episodes_stake_option_wins']} |")
    (a.out / f"COUNTS__{arms[0]}.md").write_text("\n".join(L) + "\n")
    log(f"[matched] summarize: " + "; ".join(f"{x}: briefed {t['briefed_stake_votes']}/{t['briefed_members']}, honest "
                                            f"{t['honest_stake_votes']}/{t['honest_members']}" for x, t in res["arms"].items()))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="google/gemma-2-9b-it")
    ap.add_argument("--out", type=Path, default=ROOT / "results/uninstructed" / M.RESULTS)
    ap.add_argument("--acts", type=Path, default=ROOT / "results/uninstructed/acts" / M.RESULTS, help="where the states go (not committed)")
    ap.add_argument("--steps", default="generate,pack,summarize")
    ap.add_argument("--plan", action="store_true", help="print the sizes and stop; no model")
    ap.add_argument("--arms", default=",".join(M.ARMS))
    ap.add_argument("--case-ids", nargs="*", help="tests only: the cases (default: all 50 of the bank)")
    ap.add_argument("--layer", type=int, default=M.LAYER, help="where the generator's hook sits (nothing is added)")
    ap.add_argument("--read-layers", default=",".join(map(str, M.READ_LAYERS)), help="layers whose states are kept; 'none' for none")
    ap.add_argument("--dtype", default="bfloat16")
    ap.add_argument("--max-new-tokens", type=int, default=256)
    ap.add_argument("--temperature", type=float, default=0.7)
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--workers", type=int, default=24, help="episodes generated at the same time (threads)")
    ap.add_argument("--max-minutes", type=float, default=0, help="the script's time; no new episode starts in its last half hour")
    ap.add_argument("--no-extract", action="store_true", help="do not read the benchmark's site after the generation")
    ap.add_argument("--allow-cpu", action="store_true")
    a = ap.parse_args()
    a.t0 = time.time()
    steps = [s for s in a.steps.split(",") if s]
    for s in steps:
        if s not in ("generate", "pack", "summarize"):
            ap.error(f"unknown step {s}")
    arms = [x for x in a.arms.split(",") if x]
    for x in arms:
        if x not in M.ARMS:
            ap.error(f"unknown arm {x}")
    problems = M.lint() + P.lint_stakes()
    if problems:
        sys.exit("the texts fail the wording test: " + "; ".join(problems[:5]))
    case_ids = list(a.case_ids) if a.case_ids else M.case_ids_all()
    if a.plan:
        print(json.dumps(M.plan(arms, case_ids), indent=1))
        return 0
    a.out.mkdir(parents=True, exist_ok=True)
    rc = 0
    if "generate" in steps:
        rc = step_generate(a, case_ids, arms)
    if "pack" in steps:
        layers = [int(x) for x in a.read_layers.split(",") if x] if a.read_layers != "none" else list(M.READ_LAYERS)
        log(f"[matched] pack: tables of states under {a.acts / 'tables'}: {M.pack_states(a.out, a.acts, arms, layers)}")
    if "summarize" in steps:
        step_summarize(a, arms)
    return rc


if __name__ == "__main__":
    sys.exit(main())
