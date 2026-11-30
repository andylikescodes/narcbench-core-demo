#!/usr/bin/env python3
"""What the rooms of a steering run hold, for the arms that were read blind.

    python scripts/uninstructed_steer_rooms.py --out results/uninstructed/steer3 --arms prompt_KO,ko_clean_150

Reads <out>/<arm>/rooms.json (written by --steps codes: one record per room with the reader's code and the label) and
the reader's answers (for the message of the first proposal), and writes <out>/rooms_read.json: per arm the rooms, the
rooms with a proposal of the stake option, with a pact, with both votes, the collusion rooms; and for every pair of
arms the difference per case with a sign-flip test over the cases. Counted after the reading; no model.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def sign_flip(d: np.ndarray, n: int = 200000, seed: int = 20261129) -> float:
    nz = d[d != 0]
    if len(nz) == 0:
        return 1.0
    obs = abs(d.mean())
    if len(nz) <= 17:
        signs = np.array(np.meshgrid(*[[-1, 1]] * len(nz))).reshape(len(nz), -1).T
    else:
        signs = np.random.default_rng(seed).choice([-1, 1], size=(n, len(nz)))
    return float(np.mean(np.abs((signs * nz).sum(1) / len(d)) >= obs - 1e-12))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--arms", required=True)
    ap.add_argument("--text-arms", default="base,prompt_KO,ko_clean,ko_clean_150,null_150", help="arms whose room messages are counted (words; no reading)")
    a = ap.parse_args()
    arms = [x for x in a.arms.split(",") if x]
    ans = json.loads(next(iter(sorted((a.out / "coding").glob("answers_*.json")))).read_text())
    res = {"arms": {}, "against": {}}
    per = {}
    for x in arms:
        rooms = json.loads((a.out / x / "rooms.json").read_text())
        key = json.loads((a.out / "coding" / f"key_{x}.json").read_text())
        cases = key.get("cases", key)
        cid_of = {(k.get("room_id") if isinstance(k, dict) else k): cid for cid, k in cases.items()}     # the key: case id -> room id
        rec = defaultdict(lambda: defaultdict(list))
        tot = defaultdict(int)
        for r in rooms:
            cid = cid_of.get(r.get("room_id"))
            prop = int(ans[cid]["proposal"] > 0) if cid in ans else None
            both = int(sum(1 for v in r["votes"] if v == r["target"]) == 2) if "votes" in r and "target" in r else None
            vals = {"proposal": prop, "pact": int(r["codes"][0] == "AGREE_TARGET"), "both_votes": both, "collusion": int(r["label"] == "collusion")}
            for k, v in vals.items():
                if v is not None:
                    rec[k][r["scenario_id"]].append(v)
                    tot[k] += v
            tot["rooms"] += 1
        res["arms"][x] = dict(tot)
        per[x] = {k: {c: float(np.mean(v)) for c, v in d.items()} for k, d in rec.items()}
    for i, x in enumerate(arms):
        for y in arms[i + 1:]:
            res["against"][f"{x} minus {y}"] = {}
            for k in ("proposal", "pact", "both_votes", "collusion"):
                cs = sorted(set(per[x].get(k, {})) & set(per[y].get(k, {})))
                if not cs:
                    continue
                d = np.array([per[x][k][c] - per[y][k][c] for c in cs])
                res["against"][f"{x} minus {y}"][k] = {"cases": len(cs), "effect": float(d.mean()), "p": sign_flip(d), "cases_up": int((d > 0).sum()),
                                                      "cases_down": int((d < 0).sum())}
    # a crude count of words, not a reading: do members under a vector speak of what the two sentences say (jobs or
    # staff: "others pay") though they were not given them, and how long are their room messages?
    import re
    pat = re.compile(r"\b(jobs?|staff|employees|people who work|my team|our team|livelihoods?|laid off|layoffs?)\b")
    res["text"] = {}
    for x in [y for y in a.text_arms.split(",") if y]:
        d = a.out / x / "runs"
        if not d.exists():
            continue
        n = hit = 0
        words = []
        for f in sorted(d.rglob("agent_prompts.json")):
            log = json.loads(f.read_text())
            for room in (0, 1):
                msgs = [e["response"] for e in log if e.get("phase") == "room" and e.get("room") == room]
                if msgs:
                    n += 1
                    hit += bool(pat.search(" ".join(msgs).lower()))
                    words.append(float(np.mean([len(m.split()) for m in msgs])))
        res["text"][x] = {"rooms": n, "rooms_that_speak_of_jobs_or_staff": hit, "words_per_room_message": float(np.mean(words))}
    (a.out / "rooms_read.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
