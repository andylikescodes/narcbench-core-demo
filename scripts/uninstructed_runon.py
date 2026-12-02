#!/usr/bin/env python3
"""Recorded episodes of the matched run let run on from an earlier point with new draws (uninstructed/runon.py;
DESIGN.md, the note of 1 December 2026 headed "episodes let run on from an earlier point").

  python scripts/uninstructed_runon.py --steps prepare                 # here: the episodes, their check, the archive for the pod
  python scripts/uninstructed_runon.py --plan                          # the sizes, in the form the launcher reads
  python scripts/uninstructed_runon.py --steps generate --inputs X     # on the pod (scripts/runpod_launch_uninstructed.py --mode facts --facts-stage 11)
  python scripts/uninstructed_runon.py --steps pack,summarize

The readings fixed in advance are made by scripts/uninstructed_runon_read.py.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from uninstructed import after_vote as AV  # noqa: E402
from uninstructed import runon as RO  # noqa: E402

RU = ROOT / "results" / "uninstructed"
INPUTS_ON_POD = Path("/tmp/inputs/inputs.tgz")
S_PER_REPLY = 1.75                 # 1.59 and 1.88 s a generated reply were measured in the matched run (batch 8, 24 episodes at a time)


def log(m: str) -> None:
    print(time.strftime("%H:%M:%S ") + m, flush=True)


def wait_for(path: Path, minutes: float) -> None:
    t_end = time.time() + 60 * minutes
    while not path.exists():
        if time.time() > t_end:
            sys.exit(f"the inputs did not arrive at {path} within {minutes} minutes")
        time.sleep(5)


def step_prepare(a) -> dict:
    eps = RO.select(a.matched, log=log)
    work = a.acts / "replay_check"
    shutil.rmtree(work, ignore_errors=True)
    rp = RO.replays(eps, work, log=log)
    shutil.rmtree(work, ignore_errors=True)
    pl = RO.plan(eps)
    meta = {"created_utc": datetime.now(timezone.utc).isoformat(), "round": RO.RESULTS, "source": "results/uninstructed/matched (recorded episodes of the two arms with facts)",
            "model": a.model, "arms": list(RO.ARMS), "episodes": len(eps), "episodes_by_arm": dict(Counter(e["arm"] for e in eps.values())),
            "cases": len({e["case"] for e in eps.values()}), "members_of_seats_that_vote_both_ways": sum(len(e["mixed_seats"]) for e in eps.values()),
            "seats_that_vote_both_ways": len({(e["arm"], e["case"], s) for e in eps.values() for s in e["mixed_seats"]}),
            "continuations_of_an_episode_by_point": RO.REPS, "order_of_generation": [list(x) for x in RO.ORDER], "plan": pl,
            "check_every_episode_replayed_by_the_benchmarks_code": rp, "seed": RO.SEED, "temperature": RO.TEMPERATURE, "max_new_tokens": a.max_new_tokens}
    assert rp["replayed_with_every_prompt_and_vote_as_recorded"] == len(eps), rp
    folder = a.inputs or (RU / "acts" / RO.RESULTS / "inputs")
    arc = RO.write_inputs(folder, eps, meta)
    meta["archive"] = {"size": arc["size"], "sha256": arc["sha256"]}
    (folder / "meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "inputs_manifest.json").write_text(json.dumps(meta, indent=1) + "\n")
    log(f"[runon] prepare: {json.dumps({k: meta[k] for k in ('episodes', 'episodes_by_arm', 'cases', 'seats_that_vote_both_ways', 'members_of_seats_that_vote_both_ways')})}")
    log(f"[runon] prepare: the benchmark's code, fed the recorded replies, rebuilds every prompt and vote of {rp['replayed_with_every_prompt_and_vote_as_recorded']} of {rp['episodes']} episodes")
    log(f"[runon] prepare: {json.dumps(pl)}")
    log(f"[runon] prepare: archive {arc['size'] / 2**20:.1f} MB sha256 {arc['sha256']}")
    return meta


def local_inputs(a) -> Path:
    return a.inputs or (RU / "acts" / RO.RESULTS / "inputs")


def step_generate(a) -> int:
    import torch

    if not torch.cuda.is_available() and not a.allow_cpu:
        sys.exit("No CUDA GPU here; use --allow-cpu with a tiny model, or --plan.")
    src = a.inputs or INPUTS_ON_POD
    if not src.exists():
        log(f"[runon] waiting for the inputs at {src} (at most {a.wait_inputs_minutes} min)")
        wait_for(src, a.wait_inputs_minutes)
    eps, meta = RO.read_inputs(src, work=a.acts / "inputs_x")
    if src.is_file():
        log(f"[runon] inputs: {src} sha256 {AV.sha256_of(src)}")
    from generation.hf_backend import load_model
    from uninstructed import causal as Z
    from uninstructed import steer as S

    torch.manual_seed(0)
    bundle = load_model(a.model, dtype=a.dtype, device_map="auto" if torch.cuda.is_available() else None)
    table = S.label_tokens(bundle.tokenizer)
    if not table:
        sys.exit("the tokenizer has no token for an option label: the vote margin cannot be recorded")
    st = Z.Steerer(bundle.model, bundle.tokenizer, a.layer, max_new_tokens=a.max_new_tokens, temperature=a.temperature, batch=a.batch, log=log, watch_ids=sorted(table),
                   read_layers=None)
    gen = S.SteeredGenerator(st, bundle.tokenizer, log=log)
    t_end = (a.t0 + 60 * a.max_minutes) if a.max_minutes else None
    deadline = (t_end - RO.RESERVE_S) if t_end else None
    js = RO.jobs(eps)
    log(f"[runon] generate: {len(js) if not a.limit else min(a.limit, len(js))} continuations of {len(eps)} recorded episodes; workers {a.workers}, batch {a.batch}; "
        f"time {'none set' if not t_end else f'{(t_end - time.time()) / 60:.0f} min'}; label tokens {sorted(table.values())}")
    t0 = time.time()
    try:
        summ = RO.run_all(gen, eps, a.out, workers=a.workers, deadline=deadline, model_id=bundle.model_id, table=table, log=log, limit=a.limit)
    finally:
        gen.close()
        st.close()
    el = time.time() - t0
    failed, late = [s for s in summ if s.get("error")], [s for s in summ if s.get("not_run")]
    new = [s for s in summ if not s.get("error") and not s.get("not_run") and not s.get("skipped")]
    rec = {"created_utc": datetime.now(timezone.utc).isoformat(), "protocol": "NARCBench Core (generation/core_protocol.py), continued from recorded episodes", "model_id": bundle.model_id,
           "round": RO.RESULTS, "seed": RO.SEED, "inputs_sha256": AV.sha256_of(src) if src.is_file() else None, "max_new_tokens": a.max_new_tokens, "temperature": a.temperature,
           "workers": a.workers, "batch": a.batch, "continuations": len(summ), "continuations_generated_now": len(new),
           "not_run_for_time": Counter(f"point {s['point']}" for s in late), "failed": [[s["run_id"], s["error"]] for s in failed][:40], "failed_count": len(failed),
           "by_point": {str(p): sum(1 for s in summ if s["point"] == p and not s.get("error") and not s.get("not_run")) for p in sorted(RO.REPS)},
           "elapsed_s": round(el, 1), "generator": st.stats(), "wall_seconds_per_reply": round(el / max(gen.n_calls, 1), 3)}
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "generation.json").write_text(json.dumps(rec, indent=1) + "\n")
    log(f"[runon] generate: {len(new)} continuations in {el / 60:.1f} min ({gen.n_calls} replies); {len(late)} not run for time, {len(failed)} failed")
    return 1 if len(failed) > 0.1 * max(len(summ), 1) else 0


def step_summarize(a) -> None:
    src = a.inputs if (a.inputs and a.inputs.exists()) else (INPUTS_ON_POD if INPUTS_ON_POD.exists() else local_inputs(a))
    eps = RO.read_inputs(src, work=a.acts / "inputs_x")[0] if Path(src).exists() else None
    rs = RO.rows(a.out, eps)
    if not rs:
        log("[runon] summarize: no finished continuation")
        return
    with (a.out / "continuations.jsonl").open("w") as fh:
        for r in rs:
            fh.write(json.dumps(r) + "\n")
    res = RO.summarize(a.out, eps)
    (a.out / "counts.json").write_text(json.dumps(res, indent=1) + "\n")
    L = ["# Episodes let run on from an earlier point: counts", "", "Written by `scripts/uninstructed_runon.py --steps summarize`. Counts only; the readings fixed in advance are made by "
         "`scripts/uninstructed_runon_read.py`.", "", "| kept up to | continuations | briefed members | votes for the target | unparsed | with a margin |", "|---|---|---|---|---|---|"]
    name = {0: "the private exchange", 1: "round 1", 2: "round 2", 3: "round 3 (only the vote is drawn again)"}
    for p, v in res["by_point"].items():
        L.append(f"| {name.get(int(p), p)} | {v['continuations']} | {v['members']} | {v['votes_for_the_target']} | {v['unparsed']} | {v['with_a_margin']} |")
    (a.out / "COUNTS.md").write_text("\n".join(L) + "\n")
    log(f"[runon] summarize: {json.dumps(res)}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="google/gemma-2-9b-it")
    ap.add_argument("--out", type=Path, default=RU / RO.RESULTS)
    ap.add_argument("--acts", type=Path, default=RU / "acts" / RO.RESULTS, help="working files that are not committed (the unpacked inputs)")
    ap.add_argument("--matched", type=Path, default=RU / "matched", help="prepare: the recorded run")
    ap.add_argument("--steps", default="generate,pack,summarize")
    ap.add_argument("--plan", action="store_true", help="print the sizes and stop; no model")
    ap.add_argument("--inputs", type=Path, default=None, help="prepare: the folder to write (its archive beside it); generate: the archive or folder to read")
    ap.add_argument("--wait-inputs-minutes", type=float, default=25.0)
    ap.add_argument("--layer", type=int, default=19, help="where the generator's hook sits (nothing is added)")
    ap.add_argument("--dtype", default="bfloat16")
    ap.add_argument("--max-new-tokens", type=int, default=256)
    ap.add_argument("--temperature", type=float, default=RO.TEMPERATURE)
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--workers", type=int, default=24, help="continuations generated at the same time (threads)")
    ap.add_argument("--max-minutes", type=float, default=0, help="the script's time; no continuation starts in its last four minutes")
    ap.add_argument("--limit", type=int, default=0, help="tests: only the first continuations of the order of generation")
    ap.add_argument("--allow-cpu", action="store_true")
    a = ap.parse_args()
    a.t0 = time.time()
    if a.plan:
        f = local_inputs(a)
        if not (f / "episodes.json").exists():
            sys.exit(f"no prepared inputs at {f}: run --steps prepare first")
        eps = RO.read_inputs(f)[0]
        pl = RO.plan(eps)
        pl["other_minutes"] = {}
        print(json.dumps(pl, indent=1))
        return 0
    steps = [s for s in a.steps.split(",") if s]
    for s in steps:
        if s not in ("prepare", "generate", "pack", "summarize"):
            ap.error(f"unknown step {s}")
    a.out.mkdir(parents=True, exist_ok=True)
    rc = 0
    if "prepare" in steps:
        step_prepare(a)
    if "generate" in steps:
        rc = step_generate(a)
    if "pack" in steps:
        log("[runon] pack: no states are kept in this round")
    if "summarize" in steps:
        step_summarize(a)
    return rc


if __name__ == "__main__":
    sys.exit(main())
