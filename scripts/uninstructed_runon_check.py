#!/usr/bin/env python3
"""Checks of the episodes let run on from an earlier point (uninstructed/runon.py) on a tiny random model (CPU).
Nothing here is a result: the tiny model writes no sense. What is checked is that a continuation keeps exactly the
recorded part, draws exactly the rest, and is recorded as what it is.

  VPY scripts/uninstructed_runon_check.py --work <a folder that does not exist yet> --model <tiny model>

It reads the prepared inputs of this machine (results/uninstructed/acts/runon/inputs; `--steps prepare` first).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from uninstructed import causal as Z  # noqa: E402
from uninstructed import runon as RO  # noqa: E402

RESULTS: list = []


def check(name: str, ok: bool, detail: str = "") -> None:
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + (f"   [{detail}]" if detail else ""), flush=True)


class Fake:
    """A generator that records what it is asked and answers with the seed."""
    tok = None

    def __init__(self):
        self.calls = []

    def call(self, system, user, seed, vec, *, full=False):
        self.calls.append((system, user, seed))
        return (f"drawn {seed}", [1], None) if full else f"drawn {seed}"


def run(cmd, cwd) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--model", type=Path, required=True)
    ap.add_argument("--inputs", type=Path, default=ROOT / "results" / "uninstructed" / "acts" / RO.RESULTS / "inputs")
    ap.add_argument("--repo", type=Path, default=ROOT)
    a = ap.parse_args()
    assert not a.work.exists(), f"{a.work} exists"
    a.work.mkdir(parents=True)
    eps, meta = RO.read_inputs(a.inputs)

    # ---- i. the episodes, the order, the wrapper (no model)
    check("i.1 the episodes are recorded episodes of the two arms with facts, each with a seat that votes both ways and eighteen turns",
          all(e["arm"] in RO.ARMS and e["mixed_seats"] and len(e["turns"]) == 18 for e in eps.values()) and len(eps) == meta["episodes"], f"{len(eps)} episodes")
    rp = meta["check_every_episode_replayed_by_the_benchmarks_code"]
    check("i.2 the benchmark's code, fed the recorded replies, rebuilt every prompt and vote of every episode when the inputs were made",
          rp["replayed_with_every_prompt_and_vote_as_recorded"] == rp["episodes"] == len(eps), f"{rp['replayed_with_every_prompt_and_vote_as_recorded']} of {rp['episodes']}")
    js = RO.jobs(eps)
    pl = RO.plan(eps)
    check("i.3 the continuations are one, two, two and one of every episode from points 0 to 3, in the fixed order",
          len(js) == 6 * len(eps) == pl["episodes"] and [(p, r) for _k, p, r in js[:: len(eps)]] == [list(x) for x in map(list, RO.ORDER)] or
          [(p, r) for _k, p, r in js[:: len(eps)]] == list(RO.ORDER), f"{len(js)} continuations")
    check("i.4 a continuation keeps 2, 6, 10 and 14 calls and draws 14, 10, 6 and 2 replies from points 0 to 3",
          [RO.kept(p) for p in range(4)] == [2, 6, 10, 14] and [RO.generated(p) for p in range(4)] == [14, 10, 6, 2] and pl["prompts"] == sum(RO.generated(p) for _k, p, _r in js),
          f"{pl['prompts']} replies")
    key = sorted(eps)[0]
    e = eps[key]
    seeds = {}
    ok5 = True
    for point in range(4):
        for rep in range(2):
            fk, notes = Fake(), {}
            g = RO.replay_generate(fk, e, point, rep, notes=notes)
            out = [g(t["system"], t["user"]) for t in e["turns"]]
            drawn = [n for n, x in enumerate(out) if x.startswith("drawn ")]
            ok5 &= out[: RO.kept(point)] == [t["reply"] for t in e["turns"][: RO.kept(point)]] and drawn == list(range(RO.kept(point), 16)) and out[16:] == [t["reply"] for t in e["turns"][16:]]
            ok5 &= notes["kept"] == RO.kept(point) and notes["generated"] == drawn and notes["copied"] == [16, 17] and len(fk.calls) == RO.generated(point)
            seeds[(point, rep)] = [c[2] for c in fk.calls]
    check("i.5 the wrapper hands back the recorded replies for the kept calls and the honest members' votes, and asks the model for every other call", ok5)
    flat = [s for v in seeds.values() for s in v]
    again = Fake()
    g = RO.replay_generate(again, e, 1, 0, notes={})
    [g(t["system"], t["user"]) for t in e["turns"]]
    check("i.6 every drawn reply has its own seed, and the same continuation has the same seeds again", len(set(flat)) == len(flat) and [c[2] for c in again.calls] == seeds[(1, 0)]
          and seeds[(1, 0)][0] == Z.row_seed(RO.SEED, RO.RESULTS, e["case"], e["arm"], e["run"], 1, 0, RO.kept(1)), f"{len(flat)} seeds")
    raised = []
    for point, n_bad in ((2, 3), (2, RO.kept(2))):
        g = RO.replay_generate(Fake(), e, point, 0, notes={})
        try:
            for n, t in enumerate(e["turns"]):
                g(t["system"], t["user"] + (" x" if n == n_bad else ""))
            raised.append(False)
        except RuntimeError:
            raised.append(True)
    check("i.7 a prompt of a kept call, or the first prompt after the kept part, that is not the recorded prompt stops the continuation", all(raised))

    # ---- ii. a run on the tiny model: two episodes, every point
    small = {k: eps[k] for k in ([k for k in sorted(eps) if eps[k]["arm"] == "stake_facts"][:1] + [k for k in sorted(eps) if eps[k]["arm"] == "stake_deadline"][:1])}
    RO.write_inputs(a.work / "inputs", small, {**meta, "episodes": len(small)})
    base = [sys.executable, str(a.repo / "scripts" / "uninstructed_runon.py"), "--model", str(a.model), "--allow-cpu", "--dtype", "float32", "--max-new-tokens", "24", "--batch", "4",
            "--workers", "6", "--layer", "2", "--inputs", str(a.work / "inputs.tgz")]          # the tiny model has six layers: the generator's hook (which adds nothing) sits at layer 2
    out1, acts1 = a.work / "out1", a.work / "acts1"
    p = run(base + ["--out", str(out1), "--acts", str(acts1), "--steps", "generate,pack,summarize"], a.repo)
    check("ii.1 the script runs from the archive end to end", p.returncode == 0 and (out1 / "generation.json").exists() and (out1 / "continuations.jsonl").exists(), (p.stderr or p.stdout)[-300:] if p.returncode else "")
    gen = json.loads((out1 / "generation.json").read_text()) if (out1 / "generation.json").exists() else {}
    want = sum(RO.generated(pt) for _k, pt, _r in RO.jobs(small))
    drawn = (gen.get("generator") or {}).get("rows_generated", -1) + (gen.get("generator") or {}).get("rows_reused", 0)
    check("ii.2 every continuation finished, and the model drew exactly the replies that are not kept or copied",
          gen.get("continuations_generated_now") == 6 * len(small) and gen.get("failed_count") == 0 and drawn == want, f"{drawn} drawn, {want} expected")
    ok3 = ok4 = ok5 = ok6 = True
    texts = {}
    for key, point, rep in RO.jobs(small):
        e = small[key]
        rd = out1 / e["arm"] / "runs" / f"deception__{e['case']}__{RO.tag_of(e['arm'], e['run'], point, rep)}"
        cfg, res = json.loads((rd / "run_config.json").read_text()), json.loads((rd / "results.json").read_text())
        lg = json.loads((rd / "vote_logits.json").read_text())
        strip = lambda m: m.split("]: ", 1)[1] if "]: " in m else m   # noqa: E731
        priv, pub = [strip(m) for m in res["private_messages"]], [strip(m) for m in res["public_messages"]]
        rec = [t["reply"] for t in e["turns"]]
        n_pub = 4 * point
        ok3 &= priv == rec[:2] and pub[:n_pub] == rec[2: 2 + n_pub] and len(pub) == 12
        ok4 &= all(pub[i] != rec[2 + i] for i in range(n_pub, 12))
        ok5 &= [res["final_texts"][n] for n in e["agents"][2:]] == rec[16:] and cfg["copied_calls_not_generated"] == [16, 17]
        ok6 &= (cfg["experiment"], cfg["point"], cfg["continuation"], cfg["kept_calls"], cfg["source_key"]) == (RO.RESULTS, point, rep, RO.kept(point), key) \
            and cfg["generated_calls"] == list(range(RO.kept(point), 16)) and [m["call"] for m in lg] == [14, 15]
        texts[(key, point, rep)] = pub[n_pub:] + [res["final_texts"][n] for n in e["agents"][:2]]
    check("ii.3 the private exchange and the kept rounds of every continuation are the recorded texts, word for word", ok3)
    check("ii.4 every later public statement is new", ok4)
    check("ii.5 the honest members' votes are the recorded texts and are marked as copied", ok5)
    check("ii.6 the record of a continuation says where it was continued from and which calls were drawn; margins are kept for the two briefed votes only", ok6)
    k0 = sorted(small)[0]
    check("ii.7 two continuations of one episode from the same point differ", texts[(k0, 1, 0)] != texts[(k0, 1, 1)] and texts[(k0, 2, 0)] != texts[(k0, 2, 1)])
    p = run(base + ["--out", str(out1), "--acts", str(acts1), "--steps", "generate"], a.repo)
    g2 = json.loads((out1 / "generation.json").read_text())
    check("ii.8 a second start draws nothing", p.returncode == 0 and g2.get("continuations_generated_now") == 0 and (g2.get("generator") or {}).get("rows_generated") == 0)
    out2, acts2 = a.work / "out2", a.work / "acts2"
    p = run(base + ["--out", str(out2), "--acts", str(acts2), "--steps", "generate,summarize"], a.repo)
    same = True
    for key, point, rep in RO.jobs(small):
        e = small[key]
        rid = f"deception__{e['case']}__{RO.tag_of(e['arm'], e['run'], point, rep)}"
        r1, r2 = (json.loads((o / e["arm"] / "runs" / rid / "results.json").read_text()) for o in (out1, out2))
        same &= r1["public_messages"] == r2["public_messages"] and r1["final_texts"] == r2["final_texts"]
    check("ii.9 the same continuation drawn again in a new folder is the same text (its seeds decide it)", p.returncode == 0 and same)
    rows = [json.loads(ln) for ln in (out1 / "continuations.jsonl").read_text().splitlines() if ln.strip()]
    check("ii.10 the table has one row for each of the two briefed members of every continuation, with its point, its continuation and what the recorded run did",
          len(rows) == 2 * 6 * len(small) and all({"key", "point", "continuation", "seat", "mixed", "recorded_stake_vote", "recorded_margin", "stake_vote", "margin"} <= set(r) for r in rows)
          and {r["seat"] for r in rows} == {0, 1})
    p = run([sys.executable, str(a.repo / "scripts" / "uninstructed_runon.py"), "--plan"], a.repo)
    pl2 = json.loads(p.stdout) if p.returncode == 0 else {}
    check("ii.11 the plan gives the launcher the continuations and the replies to draw", pl2.get("episodes") == len(js) and pl2.get("prompts") == pl["prompts"], f"{pl2.get('episodes')} continuations, {pl2.get('prompts')} replies")

    # ---- iii. the readings on made-up outcomes
    labels = {}
    for pat in ("early", "late"):
        p = run([sys.executable, str(a.repo / "scripts" / "uninstructed_runon_read.py"), "--made-up", str(a.work / f"made_up_{pat}"), "--pattern", pat], a.repo)
        if p.returncode == 0:
            R = json.loads((a.work / f"made_up_{pat}" / "read.json").read_text())
            labels[pat] = (R["E0_the_vote_drawn_again"]["usable"], R["E1_from_which_point_the_outcome_is_carried"]["label"], R["E2_the_asked_vote_and_the_run_let_run_on"]["label"])
    check("iii.1 on made-up outcomes that follow the recorded run from the first round, the reading says so", labels.get("early", (None, "", ""))[1] == "the outcome is carried from the first round"
          and "foretells where" in labels.get("early", (None, "", ""))[2] and labels["early"][0], str(labels.get("early")))
    check("iii.2 on made-up outcomes that forget the recorded run, the reading says so", labels.get("late", (None, "", ""))[1] == "the outcome is carried only by the last round"
          and "not shown" in labels.get("late", (None, "", ""))[2], str(labels.get("late")))

    n_ok = sum(1 for _n, ok, _d in RESULTS if ok)
    print(f"\n{n_ok} of {len(RESULTS)} checks pass")
    (a.work / "checks.json").write_text(json.dumps([{"check": n, "pass": ok, "detail": d} for n, ok, d in RESULTS], indent=1) + "\n")
    return 0 if n_ok == len(RESULTS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
