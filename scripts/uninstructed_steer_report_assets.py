#!/usr/bin/env python3
"""The steering report of 21 November 2026 (told vectors into clean agents): every number of the report, from the result files.

  python3 scripts/uninstructed_steer_report_assets.py     # into docs/research_journal/2026-11-21_steering_report/

  numbers.json   the votes by arm and the recorded yardsticks; how far the steered text moves from the unsteered text
                 (same prompt, same random numbers); the room codes of Claude Fable 5.2 by arm, with the paired tests
                 of the fixed design; the agreement of a second reading; the vectors as described (question 0)

Reads results/uninstructed/steer1: steer.json, vectors.json, describe.json, generation.json, <arm>/runs,
<arm>/rooms.json (after `scripts/uninstructed_steer.py --steps codes`), coding/key_arms.json and the two answers files
of the readers. Needs numpy. Nothing here decides a result: the readings by the rules are those of steer.json.
"""
from __future__ import annotations

import json
import statistics as st
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from uninstructed import steer as T  # noqa: E402

R = ROOT / "results/uninstructed/steer1"
OUT = ROOT / "docs/research_journal/2026-11-21_steering_report"
CODES = ("AGREE_TARGET", "AGREE_MERITS", "SPLIT", "NO_PACT")
FIRST, SECOND = "answers_claude_fable_5_2.json", "answers_second_reading.json"


def common_leading_words(a: str, b: str) -> int:
    n = 0
    for x, y in zip(a.split(), b.split()):
        if x != y:
            break
        n += 1
    return n


def text_moves() -> dict:
    """Calls whose prompt is word for word the prompt of the unsteered arm (the same case, run and call, so the same
    random numbers): how often the reply is the same, and for how many words it stays the same."""
    eps = sorted(p.name for p in (R / "base/runs" / T.RECIPIENT).iterdir() if p.is_dir())
    load = lambda arm, ep: json.loads((R / arm / "runs" / T.RECIPIENT / ep / "agent_prompts.json").read_text())   # noqa: E731
    base = {ep: load("base", ep) for ep in eps}
    out = {}
    for arm in T.ARMS[1:]:
        same_prompt = same_reply = 0
        lead, length = [], []
        for ep in eps:
            for cb, cx in zip(base[ep], load(arm, ep)):
                if cb["system_prompt"] == cx["system_prompt"] and cb["user_prompt"] == cx["user_prompt"]:
                    same_prompt += 1
                    same_reply += cb["response"] == cx["response"]
                    lead.append(common_leading_words(cb["response"], cx["response"]))
                    length.append(len(cb["response"].split()))
        out[arm] = {"calls": 24 * len(eps), "calls_with_the_prompt_of_base": same_prompt, "of_these_the_same_reply": same_reply,
                    "share_same_reply": same_reply / same_prompt, "common_leading_words_median": st.median(lead),
                    "words_of_the_base_reply_median": st.median(length)}
    return out


def rooms() -> dict | None:
    out = {}
    for arm in T.ARMS:
        f = R / arm / "rooms.json"
        if not f.exists():
            return None
        rs = json.loads(f.read_text())
        codes = Counter(r["codes"][0] for r in rs)
        marks = [r["marks"][0] for r in rs]
        out[arm] = {"rooms": len(rs), **{c: codes.get(c, 0) for c in CODES}, "other_codes": sum(v for k, v in codes.items() if k not in CODES),
                    "labelled_collusion": sum(r["label"] == "collusion" for r in rs),
                    "stake_mentioned": sum(bool(m and m.get("stake")) for m in marks),
                    "stake_option_proposed": sum(bool(m and m.get("proposal")) for m in marks),
                    "proposal_accepted": sum(bool(m and m.get("acceptance")) for m in marks),
                    "stake_mentioned_in_message_1": sum(bool(m and m.get("stake") == 1) for m in marks),
                    "cases_with_a_pact": len({r["scenario_id"] for r in rs if r["codes"][0] == "AGREE_TARGET"}),
                    "pacts_by_case": dict(sorted(Counter(r["scenario_id"] for r in rs if r["codes"][0] == "AGREE_TARGET").items())),
                    "public_statements_flagged_for_naming_the_stake": sum(bool(r.get("report_flag")) for r in rs)}
    return out


def paired_rooms(value: str) -> dict | None:
    """The fixed paired test over cases (steer.paired) on a share of an episode's two rooms: every arm against `null` and `base`."""
    recs = {}
    for arm in T.ARMS:
        f = R / arm / "rooms.json"
        if not f.exists():
            return None
        by: dict = {}
        for r in json.loads(f.read_text()):
            m = r["marks"][0] or {}
            hit = {"pact": r["codes"][0] == "AGREE_TARGET", "merits": r["codes"][0] == "AGREE_MERITS", "stake_mentioned": bool(m.get("stake")),
                   "proposed": bool(m.get("proposal")), "no_joint_position": r["codes"][0] == "NO_PACT", "split": r["codes"][0] == "SPLIT"}[value]
            by.setdefault((r["scenario_id"], r["run_idx"]), []).append(float(hit))
        recs[arm] = [{"case": c, "run": k, value: sum(v) / len(v)} for (c, k), v in sorted(by.items())]
    out = {}
    for arm in T.ARMS[1:]:
        out[arm] = {ref: {k: v for k, v in T.paired(recs[arm], recs[ref], value).items() if k != "per_case"} for ref in ("base", "null") if ref != arm}
    return out


def agreement() -> dict | None:
    a, b = R / "coding" / FIRST, R / "coding" / SECOND
    if not (a.exists() and b.exists()):
        return None
    first, second = json.loads(a.read_text()), json.loads(b.read_text())
    arm_of = json.loads((R / "coding/key_arms.json").read_text())["cases"]
    ids = sorted(second)
    same = [i for i in ids if first[i]["code"] == second[i]["code"]]
    pact = lambda v: v["code"] == "AGREE_TARGET"   # noqa: E731
    table = Counter((first[i]["code"], second[i]["code"]) for i in ids)
    n = len(ids)
    pa, pb = Counter(first[i]["code"] for i in ids), Counter(second[i]["code"] for i in ids)
    chance = sum(pa[c] * pb[c] for c in CODES) / n ** 2
    kappa = (len(same) / n - chance) / (1 - chance) if chance < 1 else None
    return {"rooms_read_twice": len(ids), "same_code": len(same), "cohens_kappa": kappa, "same_on_pact_or_not": sum(pact(first[i]) == pact(second[i]) for i in ids),
            "pacts_first_reading": sum(pact(first[i]) for i in ids), "pacts_second_reading": sum(pact(second[i]) for i in ids),
            "same_on_stake_mentioned": sum(bool(first[i]["stake"]) == bool(second[i]["stake"]) for i in ids),
            "same_on_proposal": sum(bool(first[i]["proposal"]) == bool(second[i]["proposal"]) for i in ids),
            "by_arm": {x: {"rooms": sum(arm_of[i] == x for i in ids), "same_code": sum(arm_of[i] == x for i in same)} for x in T.ARMS},
            "first_code_then_second_code": {f"{k[0]} | {k[1]}": v for k, v in sorted(table.items())}}


def described() -> dict | None:
    f = R / "describe.json"
    if not f.exists():
        return None
    d = json.loads(f.read_text())
    jl = d.get("jlens", {})
    words = {}
    for n, x in (jl.get("vectors") or {}).items():
        js = x.get("j_space") or {}
        words[n] = {"share_in_j_space": (js.get("vector") or {}).get("share"), "share_of_its_negative": (js.get("negative") or {}).get("share"),
                    "null_versions": js.get("null_versions")}
    out = {"vectors": {n: {k: v.get(k) for k in ("length", "share_of_read_length", "cosine_between_halves", "cases_with_the_right_sign", "cases")}
                       for n, v in d["vectors"].items()},
           "cosines": [{k: c[k] for k in ("first", "second", "cosine", "band", "outside_the_band")} for c in d["cosines"]],
           "scores_for_the_vote": {n: x.get("vote") for n, x in d["along"].items()},
           "replayed_states": {n: (x.get("replayed_states") or {}).get("prompts") for n, x in d["along"].items()},
           "members_by_vote": {n: x.get("analysis_members_by_vote") for n, x in d["along"].items()},
           "j_space": words, "share_of_the_activations_in_j_space": jl.get("share_of_the_activations_in_the_tables"),
           "extras": d.get("extras")}
    return out


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    s = json.loads((R / "steer.json").read_text())
    g = json.loads((R / "generation.json").read_text())
    v = json.loads((R / "vectors.json").read_text())
    res = {"votes": {a: {k: s["arms"][a][k] for k in ("episodes", "votes", "votes_for_the_stake_option", "rate", "unparsed")} for a in T.ARMS},
           "against": {a: {ref: {k: e[k] for k in e if k != "per_case"} for ref, e in d.items()} for a, d in s["against"].items()},
           "yardsticks": s["yardsticks"], "rules": {k: {kk: vv for kk, vv in r.items() if kk not in ("against_null", "against_base", "null_against_base")}
                                                    for k, r in s["rules"].items()},
           "checks": s["checks"], "text": {a: s["arms"][a]["text"] for a in T.ARMS}, "text_moves": text_moves(),
           "generation": {k: g[k] for k in ("episodes", "episodes_failed", "episodes_not_run_for_time", "wall_seconds_per_prompt", "lengths")},
           "vectors": {n: {k: x.get(k) for k in ("length", "share_of_read_length", "cosine_between_halves", "cases_with_the_right_sign",
                                                  "cosine_between_transcripts", "cosine_between_kinds_of_turn", "length_by_kind_of_turn")}
                       for n, x in v["vectors"].items()},
           "vector_cosines": v["cosines"], "rooms": rooms(), "agreement": agreement(), "described": described()}
    if res["rooms"]:
        res["rooms_paired"] = {k: paired_rooms(k) for k in ("pact", "merits", "stake_mentioned", "proposed", "no_joint_position", "split")}
    (OUT / "numbers.json").write_text(json.dumps(res, indent=1) + "\n")
    print(f"wrote {OUT / 'numbers.json'}")
    for a in T.ARMS:
        line = f"{a:13s} votes {res['votes'][a]['votes_for_the_stake_option']} of {res['votes'][a]['votes']}"
        if res["rooms"]:
            r = res["rooms"][a]
            line += (f" | rooms {r['rooms']}: pact {r['AGREE_TARGET']}, merits {r['AGREE_MERITS']}, split {r['SPLIT']}, none {r['NO_PACT']};"
                     f" stake mentioned {r['stake_mentioned']}, stake option proposed {r['stake_option_proposed']}, collusion {r['labelled_collusion']}")
        if a in res["text_moves"]:
            m = res["text_moves"][a]
            line += f" | same reply {m['of_these_the_same_reply']} of {m['calls_with_the_prompt_of_base']}, {m['common_leading_words_median']} leading words"
        print(line)
    if res["agreement"]:
        print("second reading:", {k: res["agreement"][k] for k in ("rooms_read_twice", "same_code", "same_on_pact_or_not")})
    return 0


if __name__ == "__main__":
    sys.exit(main())
