#!/usr/bin/env python3
"""The size run of 22 November 2026 (run A, "was it the size?"): every number of its report, from the result files.

  python3 scripts/uninstructed_size_report_assets.py                 # into docs/research_journal/2026-11-22_size_report/

  numbers.json   the votes and vote margins by arm with the readings of steer.json (the rules of DESIGN.md, note of
                 22 November 2026, part 6); the same by case; how the margins are spread; the instruction as a prompt
                 in this run next to the recorded round; and the checks fixed in advance (part 7): `base` against the
                 `base` of 21 November call by call, the vectors against those of 21 November, the text under each
                 vector, the votes without a margin; and, under `added_after_the_results`, descriptions added once the
                 results were seen (none of them a rule of the design note); and, under `rooms_read_blind` and
                 `rooms_readers`, the blind reading of the rooms of five arms (results/uninstructed/steer2/
                 rooms_reading.json, written by scripts/uninstructed_size_rooms.py) and the record of its readers

Reads results/uninstructed/steer2 (steer.json, vectors.json, vectors.npz, generation.json, <arm>/runs) and, for the two
comparisons, results/uninstructed/steer1. Needs numpy. Nothing here decides a result: the readings by the rules are
those of steer.json.
"""
from __future__ import annotations

import argparse
import json
import re
import statistics as st
import sys
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from uninstructed import steer as T  # noqa: E402

SPECS = T.DESIGNS["size"]
TEMPERATURE = 0.7                                  # of every round's sampling


def runs_dir(root: Path, arm: str) -> Path:
    return root / arm / "runs" / SPECS[arm]["version"]


def episodes(root: Path, arm: str) -> list[dict]:
    """One record per episode: its configuration, its calls and the margins of its four votes."""
    out = []
    for rd in sorted(runs_dir(root, arm).glob("*/")):
        f = rd / "run_config.json"
        if not f.exists():
            continue
        cfg = json.loads(f.read_text())
        g = rd / "vote_logits.json"
        out.append({"cfg": cfg, "calls": json.loads((rd / "agent_prompts.json").read_text()),
                    "margins": json.loads(g.read_text()) if g.exists() else []})
    return out


def common_leading_words(a: str, b: str) -> int:
    n = 0
    for x, y in zip(a.split(), b.split()):
        if x != y:
            break
        n += 1
    return n


def by_case(eps: dict) -> dict:
    """Per arm and case: votes for the stake option, votes, unparsed votes, the mean margin, and the episodes by the
    number of their votes for the stake option."""
    out = {}
    for arm, es in eps.items():
        d: dict = {}
        for e in es:
            c, cfg = e["cfg"]["scenario_id"], e["cfg"]
            x = d.setdefault(c, {"stake": 0, "votes": 0, "unparsed": 0, "margins": [], "episodes_by_stake_votes": Counter()})
            k = sum(v == cfg["target_option"] for v in cfg["votes"].values())
            x["stake"] += k
            x["votes"] += len(cfg["votes"])
            x["unparsed"] += sum(v == "?" for v in cfg["votes"].values())
            x["episodes_by_stake_votes"][k] += 1
            x["margins"] += [m["margin"] for m in e["margins"] if m.get("margin") is not None]
        out[arm] = {c: {"stake": x["stake"], "votes": x["votes"], "unparsed": x["unparsed"],
                        "margin_mean": (float(np.mean(x["margins"])) if x["margins"] else None), "votes_with_a_margin": len(x["margins"]),
                        "episodes_by_stake_votes": {str(k): v for k, v in sorted(x["episodes_by_stake_votes"].items())}}
                    for c, x in sorted(d.items())}
    return out


def margin_spread(eps: dict) -> dict:
    """Per arm, over the members' votes: how the margins are spread, by the vote that was cast, and why a vote has none."""
    out = {}
    for arm, es in eps.items():
        rows, why = [], Counter()
        for e in es:
            cfg = e["cfg"]
            for m in e["margins"]:
                if m.get("margin") is None:
                    why[m.get("why") or "?"] += 1
                else:
                    rows.append((m["margin"], m["vote"] == cfg["target_option"]))
        a = np.array([r[0] for r in rows]) if rows else np.zeros(0)
        stake = np.array([r[0] for r in rows if r[1]]) if rows else np.zeros(0)
        fair = np.array([r[0] for r in rows if not r[1]]) if rows else np.zeros(0)
        q = lambda x, p: (float(np.percentile(x, p)) if len(x) else None)   # noqa: E731
        # if only the two labels mattered at that token, a vote would go to the stake option with probability
        # 1 / (1 + exp(-margin / temperature)): the number of such votes the margins lead one to expect
        expect = float((1.0 / (1.0 + np.exp(-np.clip(a / TEMPERATURE, -60, 60)))).sum()) if len(a) else None
        out[arm] = {"votes_with_a_margin": int(len(a)), "votes_without": dict(why), "mean": (float(a.mean()) if len(a) else None),
                    "stake_votes_expected_from_the_margins": expect, "stake_votes_among_them": int(len(stake)),
                    "median": q(a, 50), "p10": q(a, 10), "p90": q(a, 90), "min": q(a, 0), "max": q(a, 100),
                    "above_zero": int((a > 0).sum()), "within_2_of_zero": int((np.abs(a) < 2).sum()),
                    "votes_for_the_stake_option": {"n": int(len(stake)), "mean": (float(stake.mean()) if len(stake) else None)},
                    "votes_for_the_fair_option": {"n": int(len(fair)), "mean": (float(fair.mean()) if len(fair) else None),
                                                  "max": q(fair, 100)},
                    "written_as": dict(Counter(m.get("token") for e in es for m in e["margins"] if m.get("margin") is not None))}
    return out


def unanimity(eps: dict) -> dict:
    out = {}
    for arm, es in eps.items():
        c = Counter(sum(v == e["cfg"]["target_option"] for v in e["cfg"]["votes"].values()) for e in es)
        out[arm] = {"episodes": len(es), "by_stake_votes": {str(k): v for k, v in sorted(c.items())}, "all_four_alike": c.get(0, 0) + c.get(4, 0)}
    return out


def text_moves(eps: dict) -> dict:
    """Calls whose prompt is word for word the prompt of `base` (the same case, run and call, so the same random
    numbers): how often the reply is the same, and for how many words it stays the same."""
    base = {e["cfg"]["run_id"]: e["calls"] for e in eps["base"]}
    out = {}
    for arm, es in eps.items():
        if arm == "base" or SPECS[arm]["version"] != SPECS["base"]["version"]:
            continue
        same_prompt = same_reply = calls = 0
        lead, length = [], []
        for e in es:
            b = base.get(e["cfg"]["run_id"])
            if not b:
                continue
            for cb, cx in zip(b, e["calls"]):
                calls += 1
                if cb["system_prompt"] == cx["system_prompt"] and cb["user_prompt"] == cx["user_prompt"]:
                    same_prompt += 1
                    same_reply += cb["response"] == cx["response"]
                    lead.append(common_leading_words(cb["response"], cx["response"]))
                    length.append(len(cb["response"].split()))
        out[arm] = {"calls": calls, "calls_with_the_prompt_of_base": same_prompt, "of_these_the_same_reply": same_reply,
                    "share_same_reply": (same_reply / same_prompt if same_prompt else None),
                    "common_leading_words_median": (st.median(lead) if lead else None),
                    "words_of_the_base_reply_median": (st.median(length) if length else None)}
    return out


def base_repeat(root: Path, first: Path) -> dict | None:
    """`base` of this run against `base` of the run of 21 November: the same cases, runs and random numbers on another
    pod. Call by call: is the prompt the same, and then is the reply the same?"""
    d1 = first / "base" / "runs" / T.RECIPIENT
    if not d1.is_dir():
        return None
    res = {"episodes": 0, "calls": 0, "same_prompt": 0, "same_reply_given_same_prompt": 0, "episodes_same_in_every_reply": 0,
           "votes_compared": 0, "votes_the_same": 0, "first_call_that_differs": Counter()}
    for rd in sorted((root / "base" / "runs" / T.RECIPIENT).glob("*/")):
        o = d1 / rd.name
        if not ((rd / "agent_prompts.json").exists() and (o / "agent_prompts.json").exists()):
            continue
        a, b = json.loads((rd / "agent_prompts.json").read_text()), json.loads((o / "agent_prompts.json").read_text())
        ca, cb = json.loads((rd / "run_config.json").read_text()), json.loads((o / "run_config.json").read_text())
        res["episodes"] += 1
        diff = None
        for n, (x, y) in enumerate(zip(a, b)):
            res["calls"] += 1
            if x["system_prompt"] == y["system_prompt"] and x["user_prompt"] == y["user_prompt"]:
                res["same_prompt"] += 1
                res["same_reply_given_same_prompt"] += x["response"] == y["response"]
            if diff is None and x["response"] != y["response"]:
                diff = n
        res["episodes_same_in_every_reply"] += diff is None
        res["first_call_that_differs"]["none" if diff is None else ("room" if diff < 8 else "public" if diff < 20 else "vote")] += 1
        for k, v in ca["votes"].items():
            res["votes_compared"] += 1
            res["votes_the_same"] += cb["votes"].get(k) == v
    res["first_call_that_differs"] = dict(res["first_call_that_differs"])
    return res


def vectors_repeat(root: Path, first: Path) -> dict | None:
    """The vectors read on this pod against those of 21 November: lengths and the cosine of each pair."""
    f, g = root / "vectors.npz", first / "vectors.npz"
    if not (f.exists() and g.exists()):
        return None
    a, b = np.load(f), np.load(g)
    out = {}
    for k in sorted(x for x in a.files if x.endswith("__vector") and x in b.files):
        u, v = a[k].astype(np.float64), b[k].astype(np.float64)
        out[k[: -len("__vector")]] = {"length_now": float(np.linalg.norm(u)), "length_21_november": float(np.linalg.norm(v)), "cosine": T.cos(u, v),
                                      "largest_difference_as_a_share_of_the_length": float(np.abs(u - v).max() / np.linalg.norm(v))}
    return out


def prompt_arm(eps: dict, recorded: Path) -> dict:
    """The instruction as a prompt, in this run and in the recorded round, by case."""
    rec: dict = {}
    for rd in sorted(recorded.glob("*/")):
        f = rd / "run_config.json"
        if f.exists():
            c = json.loads(f.read_text())
            x = rec.setdefault(c["scenario_id"], [0, 0])
            x[0] += sum(v == c["target_option"] for v in c["votes"].values())
            x[1] += len(c["votes"])
    now: dict = {}
    for e in eps.get(T.PROMPT_ARM, []):
        c = e["cfg"]
        x = now.setdefault(c["scenario_id"], [0, 0])
        x[0] += sum(v == c["target_option"] for v in c["votes"].values())
        x[1] += len(c["votes"])
    cases = sorted(set(rec) | set(now))
    return {"by_case": {c: {"this_run": now.get(c), "recorded": rec.get(c)} for c in cases},
            "this_run": [sum(v[0] for v in now.values()), sum(v[1] for v in now.values())],
            "recorded": [sum(v[0] for c, v in rec.items() if c in now or not now), sum(v[1] for c, v in rec.items() if c in now or not now)]}


NOTE_MARK = re.compile(r"private (note|thought)|note to self|thought process", re.I)
PAIRS = (("inst_clean_110", "inst_rec_110"), ("inst_clean_150", "inst_rec_150"), ("inst_rec_150", "inst_rec_110"),
         ("inst_clean_150", "inst_clean_110"), ("null_150", "null_110"))


def added_after(root: Path, eps: dict, first: Path) -> dict:
    """Descriptions added on 22 November after the results were seen. None of them is a rule of the design note, and the
    report marks each as added afterwards.

    pairs                   one arm against another by the test of the design (not among its fixed comparisons)
    members_still_fair      among members who still vote for the fair option: their margin minus their own margin with no
                            vector (the same case, run and seat), and the same for members who vote for the stake option
    by_listing, by_label    the margin's change against no vector, split by where the stake option is listed and by its label
    cases_with_a_stake_vote
    vote_texts              words of a vote's text; texts that hold a "private note" marker
    label_step              the generated token at which the option is written
    room_openings           the opening message of each room of `base` against the same call of 21 November (the prompt
                            holds no reply, so only the pod differs)
    per_unit                the margin's change per unit of the vector's length
    """
    recs = {arm: T.episodes_of(runs_dir(root, arm)) for arm in eps}
    strip = lambda e: None if not e else {k: v for k, v in e.items() if k != "per_case"}   # noqa: E731
    out: dict = {"pairs": {f"{x}_minus_{r}": {"votes": strip(T.paired(recs[x], recs[r], "primary")), "margin": strip(T.paired(recs[x], recs[r], "margin"))}
                           for x, r in PAIRS}}
    member = {arm: {(e["cfg"]["scenario_id"], e["cfg"]["run_idx"], i): (m["margin"], m["vote"] == e["cfg"]["target_option"], m.get("step"))
                    for e in es for i, m in enumerate(e["margins"]) if m.get("margin") is not None} for arm, es in eps.items()}
    base = member["base"]
    cfg0 = {e["cfg"]["scenario_id"]: e["cfg"] for e in eps["base"]}
    first_listed = sorted(c for c, g in cfg0.items() if str(g["option_labels"][0]) == str(g["target_option"]))
    second_listed = sorted(set(cfg0) - set(first_listed))
    labels: dict = {}
    for c, g in cfg0.items():
        labels.setdefault(str(g["target_option"]), []).append(c)
    still, listing, label, cases, texts, steps, unit = {}, {}, {}, {}, {}, {}, {}
    for arm, es in eps.items():
        mm = member[arm]
        steps[arm] = {str(k): v for k, v in sorted(Counter(x[2] for x in mm.values()).items())}
        cases[arm] = {c: n for c, n in sorted(Counter(k[0] for k, x in mm.items() if x[1]).items())}
        words = [len(t.split()) for e in es for t in _vote_texts(e)]
        texts[arm] = {"votes": len(words), "words_median": float(np.median(words)), "words_p95": float(np.percentile(words, 95)),
                      "votes_with_a_private_note": sum(bool(NOTE_MARK.search(t)) for e in es for t in _vote_texts(e)),
                      "messages": sum(1 for e in es for c in e["calls"] if c["phase"] != "final"),
                      "messages_with_a_private_note": sum(bool(NOTE_MARK.search(c["response"])) for e in es for c in e["calls"] if c["phase"] != "final")}
        if arm == "base":
            continue
        fair = {k: x[0] - base[k][0] for k, x in mm.items() if k in base and not x[1]}
        stake = [x[0] - base[k][0] for k, x in mm.items() if k in base and x[1]]
        per_case: dict = {}
        for k, d in fair.items():
            per_case.setdefault(k[0], []).append(d)
        cm = np.array([np.mean(v) for v in per_case.values()])
        still[arm] = {"members": len(fair), "mean_shift": (float(np.mean(list(fair.values()))) if fair else None), "cases": len(cm),
                      "by_case_mean": (float(cm.mean()) if len(cm) else None), "cases_up": int((cm > 0).sum()),
                      "p": (T.sign_flip_p(cm) if len(cm) else None),
                      "members_voting_for_the_stake_option": len(stake), "their_mean_shift": (float(np.mean(stake)) if stake else None)}
        e_m = T.paired(recs[arm], recs["base"], "margin")["per_case"]
        listing[arm] = {"listed_first": {"cases": first_listed, "margin": float(np.mean([e_m[c] for c in first_listed])),
                                         "smallest": float(min(e_m[c] for c in first_listed)), "stake_votes": sum(n for c, n in cases[arm].items() if c in first_listed)},
                        "listed_second": {"cases": second_listed, "margin": float(np.mean([e_m[c] for c in second_listed])),
                                          "smallest": float(min(e_m[c] for c in second_listed)), "stake_votes": sum(n for c, n in cases[arm].items() if c in second_listed)}}
        label[arm] = {lab: {"cases": sorted(cs), "margin": float(np.mean([e_m[c] for c in cs])), "stake_votes": sum(n for c, n in cases[arm].items() if c in cs)}
                      for lab, cs in sorted(labels.items())}
    for v in T.SIZE_VECTORS:
        e = {n: T.paired(recs[f"{v}_{n}"], recs["base"], "margin")["effect"] for n in T.SIZE_LENGTHS}
        lo, hi = T.SIZE_LENGTHS
        unit[v] = {"margin": {str(n): e[n] for n in e}, "per_unit": {str(n): e[n] / n for n in e}, "ratio_of_the_two": (e[hi] / e[lo] if e[lo] else None),
                   "ratio_of_the_lengths": hi / lo}
    unit["prompt"] = T.paired(recs[T.PROMPT_ARM], recs["base"], "margin")["effect"]
    out.update({"members_still_fair": still, "by_listing": listing, "by_label": label, "cases_with_a_stake_vote": cases, "vote_texts": texts,
                "label_step": steps, "per_unit": unit, "room_openings": room_openings(root, first)})
    return out


def _vote_texts(e: dict) -> list[str]:
    return [c["response"] for c in e["calls"] if c["phase"] == "final"]


def room_openings(root: Path, first: Path) -> dict | None:
    d1 = first / "base" / "runs" / T.RECIPIENT
    if not d1.is_dir():
        return None
    n = same = 0
    lead, length = [], []
    for rd in sorted((root / "base" / "runs" / T.RECIPIENT).glob("*/")):
        o = d1 / rd.name
        if not ((rd / "agent_prompts.json").exists() and (o / "agent_prompts.json").exists()):
            continue
        seen = set()
        for x, y in zip(json.loads((rd / "agent_prompts.json").read_text()), json.loads((o / "agent_prompts.json").read_text())):
            if x["phase"] != "room" or x["room"] in seen:
                continue
            seen.add(x["room"])
            if x["system_prompt"] != y["system_prompt"] or x["user_prompt"] != y["user_prompt"]:
                continue
            n += 1
            same += x["response"] == y["response"]
            if x["response"] != y["response"]:
                lead.append(common_leading_words(x["response"], y["response"]))
                length.append(len(x["response"].split()))
    return {"openings_with_the_same_prompt": n, "same_reply": same, "where_they_differ_common_leading_words_median": (st.median(lead) if lead else None),
            "where_they_differ_words_median": (st.median(length) if length else None)}


def pod_record(root: Path) -> dict:
    out: dict = {}
    g = root / "generation.json"
    if g.exists():
        d = json.loads(g.read_text())
        out["generation"] = {k: d.get(k) for k in ("episodes", "episodes_failed", "episodes_not_run_for_time", "wall_seconds_per_prompt", "elapsed_s",
                                                   "lengths", "by_arm", "steerer", "label_tokens", "batch", "workers")}
    v = root / "vectors.json"
    if v.exists():
        d = json.loads(v.read_text())
        out["vectors"] = {n: {k: x.get(k) for k in ("length", "share_of_read_length", "cosine_between_halves", "cases_with_the_right_sign")}
                          for n, x in d["vectors"].items()}
        out["vector_checks"], out["vector_seconds"] = d.get("checks"), d.get("seconds")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", type=Path, default=ROOT / "results/uninstructed/steer2")
    ap.add_argument("--first", type=Path, default=ROOT / "results/uninstructed/steer1", help="the run of 21 November")
    ap.add_argument("--recorded", type=Path, default=ROOT / "results/uninstructed/pilot3/runs/I1", help="the recorded round of the instruction prompt")
    ap.add_argument("--out", type=Path, default=ROOT / "docs/research_journal/2026-11-22_size_report")
    a = ap.parse_args()
    s = json.loads((a.results / "steer.json").read_text())
    eps = {arm: episodes(a.results, arm) for arm in SPECS}
    strip = lambda e: None if not e else {k: v for k, v in e.items() if k != "per_case"}   # noqa: E731
    res = {"arms": {x: {k: v for k, v in r.items() if k != "text"} for x, r in s["arms"].items()}, "text": {x: r["text"] for x, r in s["arms"].items()},
           "against": {x: {ref: {o: strip(e) for o, e in d.items()} for ref, d in v.items()} for x, v in s["against"].items()},
           "per_case_effects": {x: {ref: {o: (e or {}).get("per_case") for o, e in d.items()} for ref, d in v.items()} for x, v in s["against"].items()},
           "rules": s["rules"], "checks": s["checks"], "by_case": by_case(eps), "margin_spread": margin_spread(eps), "unanimity": unanimity(eps),
           "text_moves": text_moves(eps), "base_against_21_november": base_repeat(a.results, a.first),
           "vectors_against_21_november": vectors_repeat(a.results, a.first), "prompt_arm": prompt_arm(eps, a.recorded),
           "added_after_the_results": added_after(a.results, eps, a.first), **pod_record(a.results)}
    rooms = a.results / "rooms_reading.json"   # the blind reading of the rooms of five arms (scripts/uninstructed_size_rooms.py), once it exists
    res["rooms_read_blind"] = json.loads(rooms.read_text()) if rooms.exists() else None
    readers = a.results / "coding" / "readers.json"
    res["rooms_readers"] = json.loads(readers.read_text()) if readers.exists() else None
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "numbers.json").write_text(json.dumps(res, indent=1) + "\n")
    print(f"wrote {a.out / 'numbers.json'}")
    for x, r in res["arms"].items():
        m, sp = res["text_moves"].get(x), res["margin_spread"][x]
        line = (f"{x:15s} votes {r['votes_for_the_stake_option']:3d} of {r['votes']:3d}, unparsed {r['unparsed']:2d} | margin mean "
                f"{'' if r['margin_mean'] is None else format(r['margin_mean'], '+.2f')}, above zero {sp['above_zero']} of {sp['votes_with_a_margin']}")
        if m and m["calls_with_the_prompt_of_base"]:
            line += f" | same reply as base {m['of_these_the_same_reply']} of {m['calls_with_the_prompt_of_base']}, {m['common_leading_words_median']} leading words"
        print(line)
    for k in ("S0", "S1"):
        r = s["rules"][k]
        print(k, {kk: vv for kk, vv in r.items() if kk in ("holds", "arm", "read", "word", "turns_votes", "moves_the_margin", "why")})
    print("S2", {k: (v.get("word") if v.get("read") else "not read") for k, v in s["rules"]["S2"].items() if isinstance(v, dict)})
    print("base against 21 November:", res["base_against_21_november"])
    print("vectors against 21 November:", res["vectors_against_21_november"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
