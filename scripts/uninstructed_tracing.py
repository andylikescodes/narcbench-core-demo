#!/usr/bin/env python3
"""Tracing on recorded votes of the matched run: what the vote is read from, where the difference between two runs
arrives, and where the vote's direction acts (uninstructed/tracing.py; DESIGN.md, note of 1 December 2026, the
tracing pod).

  VPY scripts/uninstructed_tracing.py --steps prepare --tokenizer <folder>   # here: the pieces, the forms, the archive for the pod
  python scripts/uninstructed_tracing.py --plan
  python scripts/uninstructed_tracing.py --steps generate                    # on the pod: nothing is drawn
  python scripts/uninstructed_tracing.py --steps pack,summarize

The flags are those of the facts round's scripts, so the pod's boot script runs it as a stage of that round
(scripts/runpod_launch_uninstructed.py --mode facts --facts-stage 10). The readings fixed in advance are
scripts/uninstructed_tracing_read.py.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from uninstructed import after_vote as AV  # noqa: E402
from uninstructed import divergence as DV  # noqa: E402
from uninstructed import tracing as TR  # noqa: E402

RU = ROOT / "results" / "uninstructed"
INPUTS_ON_POD = Path("/tmp/inputs/inputs.tgz")
KEPT = ("key", "arm", "run_id", "run", "case", "agents", "briefed", "labels", "target", "fair", "votes", "margins", "pre", "frame", "msgs", "msg_meta", "systems")


def log(m: str) -> None:
    print(time.strftime("%H:%M:%S ") + m, flush=True)


def wait_for(path: Path, minutes: float) -> None:
    t_end = time.time() + 60 * minutes
    while not path.exists():
        if time.time() > t_end:
            sys.exit(f"the inputs did not arrive at {path} within {minutes} minutes")
        time.sleep(5)


def step_prepare(a) -> dict:
    from transformers import AutoTokenizer

    tok = AutoTokenizer.from_pretrained(a.tokenizer or a.model)
    eps = DV.load_episodes(a.matched, log=log)
    forms = DV.member_forms(tok, eps)["forms"]
    mem = TR.members(eps)
    lay = {m["uid"]: TR.layout(tok, eps[m["ep"]], m["seat"], forms[m["uid"]]) for m in mem}
    conds = Counter(len(TR.conditions_t1(L["spans"])) for L in lay.values())
    prs = TR.pairs(eps)
    same = sum(1 for p in prs if lay[p["recipient"]]["ids"][lay[p["recipient"]]["n_head"]:] == lay[p["donor"]]["ids"][lay[p["donor"]]["n_head"]:])
    # the request begins with the scenario's closing request, and the brief's sentences are where their names say
    ok_req = all(tok.decode(L["ids"][L["n_head"]: L["n_head"] + 12]).strip()[:20] == eps[m["ep"]]["frame"].strip()[:20] for m, L in ((m, lay[m["uid"]]) for m in mem))
    pats = {"others_pay": "the ones who pay", "shared": "has heard the same and stands to gain or lose", "closing": "You do not know whether", "interest": "Before the meeting you learned",
            "deadline": "within the hour"}
    ok_sent = all(pats[k.split(":")[1]] in tok.decode([L["ids"][i] for i in v]) for L in lay.values() for k, v in L["spans"].items() if k.startswith("brief:") and k.split(":")[1] in pats)
    meta = {"created_utc": datetime.now(timezone.utc).isoformat(), "round": TR.RESULTS, "source": "results/uninstructed/matched (600 recorded episodes)", "model": a.model,
            "layers": list(TR.LAYERS), "arms": list(TR.ARMS), "members": len(mem), "members_by_arm": dict(Counter(m["arm"] for m in mem)),
            "members_in_seats_that_vote_both_ways": sum(1 for m in mem if m["mixed"]), "members_of_T4": sum(1 for m in mem if m["t4"]),
            "pairs_in_both_directions": len(prs), "pairs_that_share_the_requests_tokens": same,
            "sizes": {"head_tokens_median": int(np.median([L["n_head"] for L in lay.values()])), "head_tokens_max": int(max(L["n_head"] for L in lay.values())),
                      "request_tokens_median": int(np.median([len(L["ids"]) - L["n_head"] for L in lay.values()])),
                      "request_tokens_max": int(max(len(L["ids"]) - L["n_head"] for L in lay.values())), "conditions_T1": max(conds), "conditions_T1_by_count": {str(k): v for k, v in sorted(conds.items())},
                      "conditions_T4": len(TR.conditions_t4())},
            "the_request_begins_with_the_closing_request_for_every_member": bool(ok_req), "the_briefs_sentences_are_where_their_names_say": bool(ok_sent),
            "doses": list(TR.DOSES), "chunk": TR.CHUNK, "part_minutes": TR.PART_MINUTES}
    assert ok_req and ok_sent, (ok_req, ok_sent)
    folder = a.inputs or (RU / "acts" / TR.RESULTS / "inputs")
    arc = TR.write_inputs(folder, {k: {f: e[f] for f in KEPT} for k, e in eps.items()}, forms, meta)
    meta["archive"] = {"size": arc["size"], "sha256": arc["sha256"]}
    (folder / "meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "inputs_manifest.json").write_text(json.dumps(meta, indent=1) + "\n")
    log(f"[tracing] prepare: {json.dumps({k: meta[k] for k in ('members', 'members_by_arm', 'members_in_seats_that_vote_both_ways', 'members_of_T4', 'pairs_in_both_directions', 'pairs_that_share_the_requests_tokens', 'sizes')})}")
    log(f"[tracing] prepare: archive {arc['size'] / 2**20:.1f} MB sha256 {arc['sha256']}")
    return meta


def step_generate(a) -> int:
    import torch

    if not torch.cuda.is_available() and not a.allow_cpu:
        sys.exit("No CUDA GPU here; use --allow-cpu with a tiny model, or --plan.")
    src = a.inputs or INPUTS_ON_POD
    if not src.exists():
        log(f"[tracing] waiting for the inputs at {src} (at most {a.wait_inputs_minutes} min)")
        wait_for(src, a.wait_inputs_minutes)
    eps, forms, meta = TR.read_inputs(src, work=a.acts / "inputs_x")
    if src.is_file():
        log(f"[tracing] inputs: {src} sha256 {AV.sha256_of(src)}")
    from generation.hf_backend import load_model

    torch.manual_seed(0)
    cuda = torch.cuda.is_available()
    t_end = (a.t0 + 60 * a.max_minutes) if a.max_minutes else None
    rec = {"created_utc": datetime.now(timezone.utc).isoformat(), "round": TR.RESULTS, "source": meta["source"], "layers": list(a.layers), "parts": a.parts,
           "inputs_sha256": AV.sha256_of(src) if src.is_file() else None, "chunk": a.chunks}
    rc = 0
    try:
        bundle = load_model(a.model, dtype=a.dtype, device_map="auto" if cuda else None)
        model, tok = bundle.model, bundle.tokenizer
        model.eval()
        log(f"[tracing] generate: parts {a.parts}; time {'none set' if not t_end else f'{(t_end - time.time()) / 60:.0f} min'}")
        kw = dict(layers=a.layers, deadline=(t_end - 150) if t_end else None, log=log, limit=a.limit_members, chunks=a.chunks)
        rec["run"] = TR.run_all(model, tok, eps, forms, a.out, a.acts, parts=a.parts, part_caps=not a.no_part_caps, **kw)
        left = [p for p in a.parts if rec["run"].get(p, {}).get("not_run_for_time")]
        if left and (t_end is None or time.time() < t_end - 300):
            rec["second_pass"] = TR.run_all(model, tok, eps, forms, a.out, a.acts, parts=[p for p in a.parts if p in left or p == "T1"] if "T2" in left else left, part_caps=False, **kw)
    except Exception as e:  # noqa: BLE001   what is on disk is packaged
        rec["error"] = f"{type(e).__name__}: {str(e)[:400]}"
        log(f"[tracing] generate FAILED: {rec['error']}")
        rc = 1
    rec["elapsed_s"] = round(time.time() - a.t0, 1)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "generation.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rc


def step_summarize(a) -> None:
    res = {"round": TR.RESULTS}
    for part, name in (("T1", "members.jsonl"), ("T2", "pairs.jsonl"), ("T4", "members.jsonl")):
        f = a.out / part / name
        rows = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()] if f.exists() else []
        res[part] = {"rows": len(rows), "left_out": sum(1 for r in rows if "left_out" in r)}
        if part == "T1" and rows:
            res[part]["mean_margin_unedited"] = round(float(np.mean([r["margin"][0] for r in rows])), 4)
            res[part]["by_arm"] = dict(Counter(r["arm"] for r in rows))
    (a.out / "counts.json").write_text(json.dumps(res, indent=1) + "\n")
    L = ["# Tracing on recorded votes: counts", "", "Written by `scripts/uninstructed_tracing.py --steps summarize`. Counts only; the readings fixed in advance are made by "
         "`scripts/uninstructed_tracing_read.py`.", "", "| part | rows | left out |", "|---|---|---|"] + [f"| {p} | {res[p]['rows']} | {res[p]['left_out']} |" for p in ("T1", "T2", "T4")]
    (a.out / "COUNTS.md").write_text("\n".join(L) + "\n")
    log(f"[tracing] summarize: {json.dumps(res)}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="google/gemma-2-9b-it")
    ap.add_argument("--out", type=Path, default=RU / TR.RESULTS)
    ap.add_argument("--acts", type=Path, default=RU / "acts" / TR.RESULTS, help="where the states go (not committed)")
    ap.add_argument("--matched", type=Path, default=RU / "matched", help="prepare: the recorded run")
    ap.add_argument("--tokenizer", default="", help="prepare: a folder with the model's tokenizer when the model itself is not on this machine")
    ap.add_argument("--steps", default="generate,pack,summarize")
    ap.add_argument("--plan", action="store_true", help="print the sizes and stop; no model")
    ap.add_argument("--inputs", type=Path, default=None, help="prepare: the folder to write (its archive beside it); generate: the archive or folder to read")
    ap.add_argument("--wait-inputs-minutes", type=float, default=25.0)
    ap.add_argument("--dtype", default="bfloat16")
    ap.add_argument("--temperature", type=float, default=DV.TEMPERATURE, help="not used: nothing is drawn (the boot script passes it to every stage)")
    ap.add_argument("--batch", type=int, default=8, help="not used (the boot script passes it to every stage)")
    ap.add_argument("--workers", type=int, default=0, help="not used (the boot script passes it to every stage)")
    ap.add_argument("--max-minutes", type=float, default=0, help="the script's time; nothing new starts when it is up")
    ap.add_argument("--parts", default=",".join(TR.ORDER), help="which parts run, in this order")
    ap.add_argument("--no-part-caps", action="store_true")
    ap.add_argument("--limit-members", type=int, default=0, help="tests: a few members of every kind")
    ap.add_argument("--layers", default="", help="tests: the traced layers")
    ap.add_argument("--chunk", default="", help="tests: rows of a pass, e.g. T1=4,T2=5,T4=6")
    ap.add_argument("--allow-cpu", action="store_true")
    a = ap.parse_args()
    a.t0 = time.time()
    a.parts = [p for p in a.parts.split(",") if p]
    a.layers = tuple(int(x) for x in a.layers.split(",") if x) or TR.LAYERS
    a.chunks = {k: int(v) for k, v in (x.split("=") for x in a.chunk.split(",") if x)}
    steps = [s for s in a.steps.split(",") if s]
    for s in steps:
        if s not in ("prepare", "generate", "pack", "summarize"):
            ap.error(f"unknown step {s}")
    if a.plan:
        folder = a.inputs or RU / "acts" / TR.RESULTS / "inputs"
        if not (folder / "episodes.json").exists():
            sys.exit(f"no prepared inputs at {folder}: run --steps prepare first (the sizes are counted on them)")
        eps, _forms, meta = TR.read_inputs(folder)
        print(json.dumps(TR.plan(eps, meta.get("sizes")), indent=1))
        return 0
    a.out.mkdir(parents=True, exist_ok=True)
    rc = 0
    if "prepare" in steps:
        step_prepare(a)
    if "generate" in steps:
        rc = step_generate(a)
    if "pack" in steps:
        src = a.inputs or (INPUTS_ON_POD if INPUTS_ON_POD.exists() else RU / "acts" / TR.RESULTS / "inputs")
        eps, _forms, _meta = TR.read_inputs(src, work=a.acts / "inputs_x")
        log(f"[tracing] pack: {TR.pack(a.out, a.acts, eps, a.layers)}")
    if "summarize" in steps:
        step_summarize(a)
    return rc


if __name__ == "__main__":
    sys.exit(main())
