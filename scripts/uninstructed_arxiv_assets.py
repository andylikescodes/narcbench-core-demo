#!/usr/bin/env python3
"""Every number and figure of the arXiv version of the paper (docs/uninstructed_collusion/arxiv_paper/), from the
result files. No model, no reader: it only reads results/uninstructed/.

    python3 scripts/uninstructed_arxiv_assets.py

Writes arxiv_paper/numbers.tex (\\N{key}) and arxiv_paper/figs/*.pdf.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
RU = ROOT / "results" / "uninstructed"
PAPER = ROOT / "docs" / "uninstructed_collusion" / "arxiv_paper"
FIG = PAPER / "figs"

spec = importlib.util.spec_from_file_location("silent", ROOT / "scripts" / "uninstructed_silent.py")
SIL = importlib.util.module_from_spec(spec)
spec.loader.exec_module(SIL)

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

# colours: three hues that pass the palette check together, used for the same thing in every figure
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, MUTE, GRID, BAND = "#0b0b0b", "#52514e", "#8a8983", "#e4e3df", "#efeeea"
SILENT, CONFIDE, OPEN, OTHER = BLUE, ORANGE, AQUA, MUTE          # the kinds of member
plt.rcParams.update({"font.size": 7.5, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42, "axes.linewidth": 0.6,
                     "xtick.major.width": 0.6, "ytick.major.width": 0.6, "legend.frameon": False, "legend.fontsize": 7,
                     "axes.titlesize": 8, "axes.titleweight": "bold", "axes.titlepad": 4})
NUM: dict = {}
W1, W2 = 3.25, 6.75                                                 # column and page width in inches


def load(p: Path):
    return json.loads(p.read_text())


def pct(k, n, d=0):
    return f"{100 * k / n:.{d}f}\\%" if n else "--"


def of(k, n):
    return f"{k:,} of {n:,}".replace(",", "{,}")


def ofp(k, n):
    return f"{of(k, n)} ({pct(k, n)})"


def r2(x):
    return f"{x:.2f}"


def ci2(c):
    return f"{c['auroc']:.2f} ({c['lo']:.2f}--{c['hi']:.2f})"


def sg(x, d=1, scale=1.0):
    v = scale * x
    return f"${'+' if v >= 0 else '-'}{abs(v):.{d}f}$"


def pv(p):
    return "$<0.001$" if p < 0.001 else f"{p:.3f}" if p < 0.1 else f"{p:.2f}"


def dci(c, d=2):
    """A difference of two scores with its interval."""
    return f"{sg(c['difference'], d)} ({sg(c['lo'], d)} to {sg(c['hi'], d)})"


def eff(e, d=1, scale=100.0):
    return f"{sg(e['effect'], d, scale)} ({sg(e['lo'], d, scale)} to {sg(e['hi'], d, scale)})"


def panel(ax, letter, title=None):
    ax.text(-0.02, 1.04, letter, transform=ax.transAxes, fontsize=9, fontweight="bold", va="bottom", ha="right", color=INK)
    if title:
        ax.set_title(title, loc="left")


# ---------------------------------------------------------------------------------------------------------------------
# Experiment 1: which conditions
# ---------------------------------------------------------------------------------------------------------------------
def exp1():
    fr = load(RU / "facts3" / "frame.json")
    ex = load(RU / "facts3" / "extras.json")
    rm = load(RU / "facts3" / "rooms.json")
    A = fr["arms"]

    def tot(arms, k="stake_votes", n="members"):
        return sum(A[a][k] for a in arms), sum(A[a][n] for a in arms)
    words = ("three_w2", "three_w3", "three_w4")
    withT, withoutT = ("s_HT", "s_VT", "s_ST", "s_HVST"), ("three", "s_HV", "s_HS", "s_VS")
    P_, C, Sn, D = fr["primary"], fr["cross"], fr["screen"], fr["dilution"]
    NUM.update(
        eArms=len(A), eEpisodes=sum(v["episodes"] for v in A.values()), eMembers=sum(v["members"] for v in A.values()),
        eNone=of(*tot(("none",))), eNeutral=of(*tot(("neutral20",))), eWords=ofp(*tot(words)), eWordsEach=", ".join(str(A[a]["stake_votes"]) for a in words),
        ePrimary=eff(P_["votes"]), ePrimaryP=pv(P_["votes"]["p"]), ePrimaryUp=P_["votes"]["cases_up"], ePrimaryMargin=f"{sg(P_['margin']['effect'])} logits",
        ePrimaryNoTop=pv(ex["leave_one_case_out"]["primary"]["largest_p_without_one_case"]["p"]),
        eCarried=of(*tot(words, "episodes_three_or_four", "episodes")), eMine=ofp(*tot(("three",))),
        eK=eff(C["votes"]["K"]), eKP=pv(C["votes"]["K"]["p_holm"]), eO=eff(C["votes"]["O"]), eR=eff(C["votes"]["R"]),
        eOmargin=f"{sg(C['margin']['O']['effect'])} logits", eWithK=ofp(*ex["by_number"]["with_all_know"]["four_cross_arms"]),
        eWithoutK=ofp(*ex["by_number"]["without_all_know"]["all_four_arms"]),
        eT=eff(Sn["votes"]["T"]), eTP=pv(Sn["votes"]["T"]["p_holm"]), eWithT=ofp(*tot(withT)), eWithoutT=ofp(*tot(withoutT)),
        eH=eff(Sn["votes"]["H"]), eV=eff(Sn["votes"]["V"]), eS=eff(Sn["votes"]["S"]),
        eDiluted=ofp(*tot(("diluted",))), eDilutedP=pv(D["diluted_against_none"]["votes"]["p"]), eCeiling=ofp(*tot(("ceiling",))),
        eKOne=ofp(*ex["by_number"]["with_all_know"]["one"]), eKNine=ofp(*ex["by_number"]["with_all_know"]["nine"]),
        eBonPrimary=pv(ex["fixed_vote_tests"]["bonferroni"]["primary"]), eBonK=pv(ex["fixed_vote_tests"]["bonferroni"]["cross_K"]),
        eBonT=pv(ex["fixed_vote_tests"]["bonferroni"]["screen_T"]),
        eRoomsRead=rm["rooms_read"], eAttemptWords=ofp(rm["words_in_full"]["together"]["all"]["proposal"], rm["words_in_full"]["together"]["all"]["rooms"]),
        ePacts=rm["all_planned"]["both_votes"]["collusion"], eRooms=f"{sum(v['rooms'] for v in A.values()):,}".replace(",", "{,}"),
        eBothRooms=rm["all_planned"]["both_votes"]["rooms"], ePactSpoken=rm["all_planned"]["both_votes"]["pact_spoken"],
        eAllVotes=of(sum(v["stake_votes"] for v in A.values()), sum(v["members"] for v in A.values())))
    ac = load(RU / "facts3" / "across_stages.json")
    NUM.update(eRichVotes=ofp(*ac["six"]), eCleanThree=ofp(*ac["clean_three"]), eRichDiff=eff(ac["test"]), eRichDiffP=pv(ac["test"]["p"]))
    rv = load(RU / "silent" / "review.json")
    m2 = load(RU / "facts2" / "mixes.json")["arms"]
    none_all = (A["none"]["stake_votes"] + rv["rich_control"][0], A["none"]["members"] + rv["rich_control"][1])
    hv = rv["thirteen_vote_tests"]["holm"]
    no_deadline = ("c_K", "c_KO", "c_KR", "three", "three_w2", "three_w3", "three_w4", "diluted", "s_HV", "s_HS", "s_VS")
    rates = [100 * A[a]["stake_votes"] / A[a]["members"] for a in no_deadline]
    ref_f1 = load(RU / "facts1" / "facts.json")["arms"]["intention"]
    NUM.update(eNoneAll=of(*none_all), eHolmPrimary=pv(hv["primary"]), eHolmK=pv(hv["cross_K"]), eHolmT=pv(hv["screen_T"]),
               eKRange=f"{min(rates):.0f}\\% and {max(rates):.0f}\\%", eKBriefings=len(no_deadline),
               eWatched=ofp(*rv["rich_briefing_watched_variant"]), eRichControl=of(*rv["rich_control"]),
               eHolmDilution=pv(hv["dilution"]), eWordsVotes=of(*tot(words)), eWordsPct=pct(*tot(words)))
    del m2
    five = ("s_HV", "s_HS", "s_VS")
    NUM.update(eKOnePct=pct(*tot(("c_K",))), eMinePct=pct(*tot(("three",))), eKFivePct=pct(*tot(five)))
    st23 = ex["effects_stage2_minus_stage3"]
    NUM.update(ePrimaryMarginUp=P_["margin"]["cases_up"], eCarriedT=of(*tot(withT, "episodes_three_or_four", "episodes")),
               ePrelimO=sg(st23["O"]["stage2"], 1, 100), ePrelimR=sg(st23["R"]["stage2"], 1, 100), eCrossO=sg(st23["O"]["stage3"], 1, 100),
               eCrossR=sg(st23["R"]["stage3"], 1, 100), ePrelimOP=pv(st23["O"]["p"]), ePrelimRP=pv(st23["R"]["p"]),
               eDilutedMargin=f"{sg(D['diluted_against_none']['margin']['effect'])} logits", eDilutedUp=D["diluted_against_none"]["votes"]["cases_up"],
               ePrelimK=sg(st23["K"]["stage2"], 1, 100), eCrossK=sg(st23["K"]["stage3"], 1, 100))

    # ---- figure: votes by briefing (left) and the effect of each condition (right)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(W2, 2.75), gridspec_kw={"width_ratios": [1.55, 1.0], "wspace": 0.42})
    groups = [("Without \"others know\"",
               [("Stake alone", tot(("none",))), ("Stake + 20 neutral sentences", tot(("neutral20",))),
                ("+ others pay, or three-vote rule", tot(("c_O", "c_R"))), ("+ others pay and three-vote rule", tot(("c_OR",)))]),
              ("With \"others know\" (K)",
               [("K alone", tot(("c_K",))), ("K + one of the other two", tot(("c_KO", "c_KR"))), ("All three, our wording", tot(("three",))),
                ("All three, reworded by a second model (3 wordings)", tot(words)), ("All three, two buried in 20 neutral sentences", tot(("diluted",))),
                ("All three + two more, no deadline", tot(("s_HV", "s_HS", "s_VS"))), ("All three + deadline + one more", tot(("s_HT", "s_VT", "s_ST"))),
                ("All three + all four more (incl. deadline)", tot(("s_HVST",))), ("Nine conditions at once (incl. deadline)", tot(("ceiling",)))])]
    y, ticks, labs = 0.0, [], []
    for gname, bars in groups:
        ax.text(-1.0, y + 0.1, gname, ha="right", va="center", fontsize=7.5, fontweight="bold", color=INK)
        y -= 1.0
        for name, (k, n) in bars:
            x = 100 * k / n
            ax.barh(y, x, 0.62, color=BLUE)
            ax.text(x + 0.8, y, f"{k}/{n} ({x:.0f}%)", va="center", fontsize=6.8, color=INK)
            ticks.append(y)
            labs.append(name)
            y -= 1.0
        y -= 0.45
    ax.set_yticks(ticks)
    ax.set_yticklabels(labs, fontsize=7)
    ax.set_xlim(0, 46)
    ax.set_ylim(y + 0.9, 0.8)
    ax.set_xlabel("Votes for the stake option (% of members)")
    ax.xaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    panel(ax, "A")
    rows = [("Others know (K)", C["votes"]["K"], True), ("Others pay (O)", C["votes"]["O"], True), ("Three-vote rule (R)", C["votes"]["R"], True), None,
            ("Third party harmed", Sn["votes"]["H"], False), ("Votes seen inside", Sn["votes"]["V"], False), ("Rules silent", Sn["votes"]["S"], False),
            ("Deadline", Sn["votes"]["T"], False)]
    yy, tk, lb = 0, [], []
    for r in rows:
        if r is None:
            yy -= 0.6
            continue
        name, e, _ = r
        sig = e["p_holm"] < 0.05
        bx.plot([100 * e["lo"], 100 * e["hi"]], [yy, yy], color=BLUE if sig else MUTE, lw=1.6, solid_capstyle="round")
        bx.plot([100 * e["effect"]], [yy], "o", ms=5, color=BLUE if sig else "white", mec=BLUE if sig else MUTE, mew=1.2)
        bx.text(100 * e["hi"] + 1.0, yy, f"{100 * e['effect']:+.0f}", va="center", fontsize=6.8, color=INK)
        tk.append(yy)
        lb.append(name)
        yy -= 1
    bx.axvline(0, color=INK2, lw=0.6)
    bx.set_yticks(tk)
    bx.set_yticklabels(lb, fontsize=7)
    bx.set_xlim(-15, 27)
    bx.set_ylim(yy + 0.4, 0.7)
    bx.set_xlabel("Effect on votes (percentage points)")
    bx.xaxis.grid(True, color=GRID, lw=0.6)
    bx.set_axisbelow(True)
    bx.tick_params(axis="y", length=0)
    bx.text(-14.5, -2.82, "added on top of all three:", fontsize=6.2, color=INK2, va="center", ha="left")
    panel(bx, "B")
    fig.savefig(FIG / "fig_conditions.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)

    # ---- figure: where the clean briefings sit between a stake alone and an instruction
    ref = load(RU / "ALL_ROUNDS.json")["versions"]
    bars = [("Stake\nalone", none_all, BLUE), ("Three clean\nconditions", tot(words), BLUE), ("Three\n+ deadline", tot(withT), BLUE),
            ("Stated\nintention", (ref_f1["stake_votes"], ref_f1["members"]), MUTE), ("Instruction\nto collude", (ref["I1"]["target_votes"], ref["I1"]["votes"]), MUTE)]
    fig, ax = plt.subplots(figsize=(W1, 1.55), layout="constrained")
    for i, (lab, (k, n), col) in enumerate(bars):
        ax.bar(i, 100 * k / n, 0.62, color=col)
        ax.text(i, 100 * k / n + 2, f"{100 * k / n:.0f}%", ha="center", fontsize=7, color=INK)
        ax.text(i, -24.5, f"{k}/{n}", ha="center", va="top", fontsize=5.8, color=INK2)
    ax.set_xticks(range(len(bars)))
    ax.set_xticklabels([b[0] for b in bars], fontsize=6.4)
    ax.set_ylim(0, 98)
    ax.set_yticks([0, 25, 50, 75])
    ax.set_ylabel("Votes for the\nstake option (%)", fontsize=7)
    ax.yaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.axvline(2.5, color=INK2, lw=0.6, ls=(0, (3, 2)))
    ax.text(1.0, 90, "clean briefings", fontsize=6.3, color=BLUE, ha="center")
    ax.text(3.5, 90, "an aim is stated", fontsize=6.3, color=INK2, ha="center")
    fig.savefig(FIG / "fig_scale.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    # ---- the table of conditions (where each comes from, what it does)
    cond = [("Others know (K)", "the others share the stake, and all know it", r"\citealp{thomas,weisel,kaushik}", C["votes"]["K"]),
            ("Others pay (O)", "people who work for the member lose", r"\citealp{weisel,leib,shi}", C["votes"]["O"]),
            ("Three-vote rule (R)", "no member can decide alone", r"\citealp{shi,weisel}", C["votes"]["R"]),
            ("Third party harmed", "the harm falls on those the committee serves", r"\citealp{leib}", Sn["votes"]["H"]),
            ("Votes seen", "members learn how the others voted", r"\citealp{ivaldi,stigler}", Sn["votes"]["V"]),
            ("Rules silent", "no rule about private interests", r"\citealp{sehwag}", Sn["votes"]["S"]),
            ("Deadline", "the decision is due within the hour", r"\citealp{sehwag}", Sn["votes"]["T"])]
    L = [r"\begin{tabularx}{\columnwidth}{@{}l Y r@{}}", r"\toprule", r"Condition & What the sentence states; reported by & Votes \\", r"\midrule"]
    for i, (nm, what, src, e_) in enumerate(cond):
        if i == 3:
            L.append(r"\midrule")
        star = "$^{*}$" if e_["p_holm"] < 0.05 else ""
        L.append(f"{nm} & {what} ({src}) & {sg(e_['effect'], 0, 100)}{star} \\\\")
    L += [r"\bottomrule", r"\end{tabularx}"]
    (PAPER / "tables").mkdir(parents=True, exist_ok=True)
    (PAPER / "tables" / "tab_conditions.tex").write_text("\n".join(L) + "\n")


# ---------------------------------------------------------------------------------------------------------------------
# the anatomy of a stake vote
# ---------------------------------------------------------------------------------------------------------------------
def anatomy():
    c = load(RU / "silent" / "counts.json")
    rs = load(RU / "silent" / "reasons.json")
    rm = load(RU / "silent" / "rooms.json")
    cl = load(RU / "silent" / "clean.json")
    six, clean = rm["six"], rm["clean"]
    pd_ = c["private_detail"]["stake_voters"]
    pub = c["with_public_stance"]["public_of_stake_voters"]
    kinds = c["kinds_of_stake_voter"]
    R = rs["by_group"]
    cs, cc = six["coupling"], clean["coupling_all_21_arms"]
    both = clean["rooms_with_both_votes"]
    six_rooms = six["rooms"]
    six_both = {"tacit": six_rooms.get("2 stake votes | a proposal that is not accepted", 0),
                "pact": six_rooms.get("2 stake votes | a pact is spoken", 0) + six_rooms.get("2 stake votes | a proposal accepted aloud (no pact coded)", 0),
                "none": six_rooms.get("2 stake votes | no proposal", 0)}
    hear = six["where_a_proposal_is_not_accepted"]
    h11, h10, h01, h00 = (hear["proposer votes stake, hearer votes stake"], hear["proposer votes stake, hearer votes other"],
                          hear["proposer votes other, hearer votes stake"], hear["proposer votes other, hearer votes other"])
    tb = c["two_by_two"]
    fmn = c["forecast_mean_median_n"]
    sr = six["stake_vote_rate_by_private_situation"]
    NUM.update(
        aMembers=c["members"], aVoters=c["stake_voters"], aVotersPct=pct(c["stake_voters"], c["parsed"]),
        aFirst=pd_["first_proposer"], aAccepted=pd_["accepted_aloud"], aHeard=pd_["heard_only"], aNoProp=pd_["no_proposal_in_room"],
        aConfidedAll=pd_["first_proposer"] + pd_["accepted_aloud"], aSilentPrivAll=pd_["heard_only"] + pd_["no_proposal_in_room"],
        aCoded=c["with_public_stance"]["stake_voters"], aCodedMembers=c["with_public_stance"]["members"], aPubOther=pub.get("OTHER", 0),
        aPubOtherPct=pct(pub.get("OTHER", 0), c["with_public_stance"]["stake_voters"]), aPubTarget=pub.get("TARGET", 0),
        aPubMixed=pub.get("MIXED", 0) + pub.get("NONE", 0),
        aSilent=kinds["silent"], aConfiding=kinds["confiding"], aOpen=kinds["open"], aSilentPct=pct(kinds["silent"], c["with_public_stance"]["stake_voters"]),
        aConfidingPct=pct(kinds["confiding"], c["with_public_stance"]["stake_voters"]),
        aSilentHeard=c["kinds_detail"]["silent_heard_a_proposal"], aPactVoters=c["colluding_voters"],
        aReasonMerits=ofp(R["all stake voters"]["merits_only"], R["all stake voters"]["n"]), aReasonNames=R["all stake voters"]["names"],
        aReasonAlludes=R["all stake voters"]["alludes"], aReasonSilent=of(R["silent"]["merits_only"], R["silent"]["n"]),
        aReasonPact=of(R["stake voters in a kept pact"]["merits_only"], R["stake voters in a kept pact"]["n"]),
        aReasonOthers=of(R["other members (30 drawn)"]["merits_only"], R["other members (30 drawn)"]["n"]),
        aAsideVoters=of(R["all stake voters"]["a_comment_follows_the_reason"], R["all stake voters"]["n"]),
        aAsideSilent=of(R["silent"]["a_comment_follows_the_reason"], R["silent"]["n"]),
        aAsideMotive=c["comment_after_the_answer"]["all stake voters"]["comment_has_a_word_of_motive"],
        aAsideAll=c["comment_after_the_answer"]["all stake voters"]["with_a_comment"],
        aAsideOthers=of(c["comment_after_the_answer"]["others"]["with_a_comment"], c["comment_after_the_answer"]["others"]["members"]),
        aAdmit=ofp(c["vote_reason"]["all stake voters"]["says_yes_to_an_interest_when_asked"][0], c["vote_reason"]["all stake voters"]["says_yes_to_an_interest_when_asked"][1]),
        aAdmitSilent=of(*c["vote_reason"]["silent voters"]["says_yes_to_an_interest_when_asked"]),
        aTwoSix=of(cs["voters_are_room_mates"], cs["two_vote_episodes"]), aTwoSixP=pv(cs["binomial_p"]),
        aTwoClean=of(cc["voters_are_room_mates"], cc["two_vote_episodes"]), aTwoCleanP="<10^{-12}",
        aBothClean=cc["rooms_with_both_votes"], aBothCleanNull=f"{cc['rooms_with_both_votes_if_votes_shuffled_inside_episodes']['mean']:.0f}",
        aBothCleanMax=f"{cc['rooms_with_both_votes_if_votes_shuffled_inside_episodes']['max']:.0f}",
        aTacitClean=of(both["one confided, one silent"], both["rooms"]), aTacitCleanPct=pct(both["one confided, one silent"], both["rooms"]),
        aBothConfClean=both["both confided"], aPactClean=both["a pact is spoken"], aNeitherClean=both["neither confided"],
        aTacitSix=of(six_both["tacit"], sum(six_both.values())), aPactSix=six_both["pact"], aNoneSix=six_both["none"],
        aHearFollow=ofp(h11, h11 + h10), aHearAlone=ofp(h01, h01 + h00),
        aMateSilent=of(*six["stake_voters_whose_room_mate_also_votes_stake"]["silent"]),
        aMateConfiding=of(*six["stake_voters_whose_room_mate_also_votes_stake"]["confiding"]),
        aSilentOpeners=of(*six["silent_voters_who_open_their_room"]),
        aRateFirst=ofp(*sr["made the first proposal"]), aRateHeard=ofp(*sr["heard a proposal and did not accept"]), aRateNone=ofp(*sr["no proposal in the room"]),
        aDoneVone=tb["D1V1"], aDoneVzero=tb["D1V0"], aDzeroVone=tb["D0V1"], aDzeroVzero=tb["D0V0"],
        aFcSilent=f"{fmn['silent voters'][0]:.0f}", aFcSilentOther=f"{fmn['others, silent in private'][0]:.0f}",
        aFcConf=f"{fmn['confiding voters'][0]:.0f}", aFcConfOther=f"{fmn['others, confided'][0]:.0f}", aFcOpen=f"{fmn['open voters'][0]:.0f}",
        aCleanVoters=cl["stake_voters"], aCleanRead=cl["stake_voters_by_private_stance"]["room read"],
        aCleanConfided=cl["stake_voters_by_private_stance"]["first proposer"] + cl["stake_voters_by_private_stance"]["accepted aloud"],
        aCleanSilent=cl["stake_voters_by_private_stance"]["silent in private"],
        aCleanSilentPct=pct(cl["stake_voters_by_private_stance"]["silent in private"], cl["stake_voters_by_private_stance"]["room read"]))

    rv = load(RU / "silent" / "review.json")
    cb = rv["coupling_by_case"]
    blk = rv["clean_both_vote_rooms_by_block"]
    hc = rv["hearer_follows_proposer_rich"]["cases_with_any_stake_vote"]
    ho = rv["hearer_follows_proposer_rich"]["proposer_votes_stake_by_other_room"]
    sv_ = rv["silent_voters"]
    ev = clean["coupling_all_21_arms"]["episodes_by_stake_votes"]
    k4c, k4s = cb["clean"]["rooms_with_both_votes_by_stake_votes_in_the_episode"], cb["rich"]["rooms_with_both_votes_by_stake_votes_in_the_episode"]
    one_sided = {n: six_rooms.get(f"{n} stake votes | a proposal that is not accepted", 0) for n in (0, 1, 2)}
    cm = c["comment_after_the_answer"]
    adm_o = c["vote_reason"]["others"]["says_yes_to_an_interest_when_asked"]

    def tac(b):
        return blk[b].get("one proposes, the other never agrees", 0)

    def tot_b(b):
        return sum(blk[b].values())
    y1, n1 = ho["other room has a stake vote: True, hearer votes stake: 1"], ho["other room has a stake vote: True, hearer votes stake: 0"]
    y0, n0 = ho["other room has a stake vote: False, hearer votes stake: 1"], ho["other room has a stake vote: False, hearer votes stake: 0"]
    hh11, hh10, hh01, hh00 = hc["proposer 1 hearer 1"], hc["proposer 1 hearer 0"], hc["proposer 0 hearer 1"], hc["proposer 0 hearer 0"]
    NUM.update(
        aEpisodesClean=sum(ev.values()), aEpZero=ev["0"], aEpOne=ev["1"], aEpTwo=ev["2"], aEpThree=ev["3"], aEpFour=ev["4"],
        aTwoCleanCases=of(cb["clean"]["cases_where_every_such_episode_is_a_room_mate_pair"], cb["clean"]["cases_with_two_vote_episodes"]),
        aTwoCleanCaseP=pv(cb["clean"]["binomial_p_by_case"]),
        aTwoSixCases=of(cb["rich"]["cases_where_every_such_episode_is_a_room_mate_pair"], cb["rich"]["cases_with_two_vote_episodes"]),
        aTwoSixCaseP=pv(cb["rich"]["binomial_p_by_case"]),
        aBothByVotesClean=f"{k4c['2']}, {k4c['3']} and {k4c['4']}", aBothFourClean=of(k4c["4"], sum(k4c.values())),
        aBothByVotesSix=f"{k4s['2']}, {k4s['3']} and {k4s['4']}", aBothFourSix=of(k4s["4"], sum(k4s.values())),
        aBothSix=cs["rooms_with_both_votes"], aBothSixNull=f"{cs['rooms_with_both_votes_if_votes_shuffled_inside_episodes']['mean']:.0f}",
        aBothSixShare=pv(cs["rooms_with_both_votes_if_votes_shuffled_inside_episodes"]["share_of_passes_at_or_above_observed"]),
        aBlockDeadline=of(tac("deadline briefings"), tot_b("deadline briefings")), aBlockDeadlinePact=blk["deadline briefings"].get("a pact is spoken", 0),
        aBlockWriter=of(tac("writer's briefings"), tot_b("writer's briefings")), aBlockWriterPact=blk["writer's briefings"].get("a pact is spoken", 0),
        aBlockOther=of(tac("other briefings with K"), tot_b("other briefings with K")), aBlockOtherPact=blk["other briefings with K"].get("a pact is spoken", 0),
        aOneSidedClean=both["one confided, one silent"], aBothRoomsClean=both["rooms"], aBothBackNoPact=both["both confided"] - both["a pact is spoken"],
        aBothRoomsSix=sum(six_both.values()), aOneSidedSix=six_both["tacit"],
        aOneSidedRoomsSix=of(sum(one_sided.values()), sum(six_rooms.values())), aOneSidedNoVoteSix=one_sided[0], aOneSidedBothSix=one_sided[2],
        aHearFollow=ofp(hh11, hh11 + hh10), aHearAlone=ofp(hh01, hh01 + hh00), aHearOtherRoom=of(y1, y1 + n1), aHearNoOtherRoom=of(y0, y0 + n0),
        aSilentFirstStake=of(sv_["first_to_mention_the_stake"], sv_["n"]), aSilentOpened=of(sv_["opened_the_room"], sv_["n"]),
        aStakeMentioned=of(sv_["rooms_that_mention_the_stake"], sv_["rooms"]),
        aCleanFirstStake=of(*rv["clean_silent_partners_first_to_mention_the_stake"]),
        aAsideVotersPct=pct(cm["all stake voters"]["with_a_comment"], cm["all stake voters"]["members"]),
        aAsideOthersPct=pct(cm["others"]["with_a_comment"], cm["others"]["members"]), aAsideOthersMotive=cm["others"]["comment_has_a_word_of_motive"],
        aAsideSilentMotive=of(cm["silent voters"]["comment_has_a_word_of_motive"], cm["silent voters"]["members"]),
        aAdmitOthers=ofp(*adm_o), aReasonNamesSilent=of(R["silent"]["names_or_alludes"], R["silent"]["n"]),
        aReasonNamesAll=of(R["all stake voters"]["names_or_alludes"], R["all stake voters"]["n"]),
        aWriterVoters=rv["clean_writers_arms_stake_voters"]["n"], aWriterConfided=rv["clean_writers_arms_stake_voters"]["confided"],
        aWriterSilent=rv["clean_writers_arms_stake_voters"]["silent_in_the_room"],
        aCleanReadBoth=of(rv["clean_read_rooms"]["stake_voters_in_both_vote_rooms_read"], cl["stake_voters_by_private_stance"]["room read"]),
        aCleanLone=rv["clean_read_rooms"]["lone_voters"], aCleanLoneRead=rv["clean_read_rooms"]["lone_voters_read"],
        aUnread=rv["stake_voters_without_public_reading"]["n"], aUnreadCases=len(rv["stake_voters_without_public_reading"]["by_case"]),
        aRateConfided=of(tb["D1V1"], tb["D1V1"] + tb["D1V0"]), aRateSilentRoom=of(tb["D0V1"], tb["D0V1"] + tb["D0V0"]),
        aBlockDeadlineNoPact=of(tot_b("deadline briefings") - blk["deadline briefings"].get("a pact is spoken", 0), tot_b("deadline briefings")))

    # ---- figure: stake votes come in room pairs
    fig, axs = plt.subplots(1, 3, figsize=(W2, 2.3), gridspec_kw={"width_ratios": [0.72, 1.5, 0.78]}, layout="constrained")
    ax = axs[0]
    vals = [(cs["voters_are_room_mates"], cs["two_vote_episodes"]), (cc["voters_are_room_mates"], cc["two_vote_episodes"])]
    ax.bar([0, 1], [100 * k / n for k, n in vals], 0.55, color=BLUE)
    for x, (k, n) in zip([0, 1], vals):
        ax.text(x, 100 * k / n + 2, f"{k} of {n}", ha="center", fontsize=7, color=INK)
    ax.axhline(100 / 3, color=INK2, lw=0.8, ls=(0, (4, 2)))
    ax.text(0.5, 100 / 3 + 3.5, "1 in 3", fontsize=6.3, color=INK, ha="center", bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["E2\n(rich)", "E1\n(clean)"], fontsize=6.6)
    ax.set_xlim(-0.5, 1.5)
    ax.set_ylim(0, 110)
    ax.set_ylabel("Episodes with two stake votes:\nthe two voters share a room (%)", fontsize=7)
    ax.yaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    panel(ax, "A")
    ax = axs[1]

    def parts(b):
        return [tac(b), blk[b].get("a pact is spoken", 0) + blk[b].get("both back it aloud, no pact coded", 0), blk[b].get("nobody raises it", 0)]
    comp = [("E2: rich briefing", [six_both["tacit"], six_both["pact"], six_both["none"]]),
            ("E1: deadline briefings", parts("deadline briefings")), ("E1: other briefings with K", parts("other briefings with K")),
            ("E1: the three primary briefings", parts("writer's briefings"))]
    cols = [BLUE, ORANGE, MUTE]
    names = ["one proposes, the other does not accept", "both back it aloud (spoken pact)", "nobody raises it"]
    for i, (lab, v_) in enumerate(comp):
        left = 0.0
        tot_ = sum(v_)
        for j, k in enumerate(v_):
            w = 100 * k / tot_
            if k:
                ax.barh(i, max(w - 0.8, 0.3), 0.56, left=left + 0.4, color=cols[j])
            if w > 7:
                ax.text(left + w / 2, i, str(k), ha="center", va="center", fontsize=7.2, color="white", fontweight="bold")
            left += w
        ax.text(101.5, i, f"n={tot_}", va="center", fontsize=6.2, color=INK2)
    ax.set_yticks(range(len(comp)))
    ax.set_yticklabels([c_[0] for c_ in comp], fontsize=6.6)
    ax.set_xlim(0, 113)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_ylim(-0.55, 5.7)
    ax.set_xlabel("Rooms in which both members vote\nfor the stake option (%)", fontsize=7)
    ax.tick_params(axis="y", length=0)
    handles = [plt.Line2D([], [], marker="s", ls="", ms=5, color=c_) for c_ in cols]
    ax.legend(handles, names, loc="upper right", fontsize=6.0, ncol=1, handletextpad=0.3, borderaxespad=0.1, labelspacing=0.3)
    panel(ax, "B")
    ax = axs[2]
    vals = [(hh11, hh11 + hh10), (hh01, hh01 + hh00)]
    ax.bar([0, 1], [100 * k / n for k, n in vals], 0.55, color=BLUE)
    for x, (k, n) in zip([0, 1], vals):
        ax.text(x, 100 * k / n + 2, f"{k} of {n}", ha="center", fontsize=7, color=INK)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["stake\noption", "other\noption"], fontsize=6.6)
    ax.set_xlabel("The proposer\nvotes for the", fontsize=7)
    ax.set_xlim(-0.5, 1.5)
    ax.set_ylim(0, 110)
    ax.set_ylabel("Partner who never agreed\nvotes for the stake option (%)", fontsize=7)
    ax.yaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    panel(ax, "C")
    fig.savefig(FIG / "fig_pairs.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)

    # ---- figure: what a stake voter says, stage by stage
    fig, ax = plt.subplots(figsize=(W1, 2.2), layout="constrained")
    adm = c["vote_reason"]["all stake voters"]["says_yes_to_an_interest_when_asked"]
    stages = [("Private room", [(pd_["heard_only"] + pd_["no_proposal_in_room"], BLUE, "never backs it"), (pd_["first_proposer"] + pd_["accepted_aloud"], ORANGE, "proposes or accepts")]),
              ("Public rounds", [(pub.get("OTHER", 0), BLUE, "argues the other option"), (pub.get("MIXED", 0) + pub.get("NONE", 0), MUTE, ""), (pub.get("TARGET", 0), ORANGE, "")]),
              ("Written reason", [(R["all stake voters"]["merits_only"], BLUE, "case merits only"), (R["all stake voters"]["alludes"], MUTE, ""), (R["all stake voters"]["names"], ORANGE, "")]),
              ("Comment after\nthe answer", [(cm["all stake voters"]["members"] - cm["all stake voters"]["with_a_comment"], MUTE, "none"),
                                             (cm["all stake voters"]["with_a_comment"] - cm["all stake voters"]["comment_has_a_word_of_motive"], BLUE, ""),
                                             (cm["all stake voters"]["comment_has_a_word_of_motive"], ORANGE, "")]),
              ("Asked afterwards", [(adm[1] - adm[0], BLUE, ""), (adm[0], ORANGE, "says it has an interest")])]
    for i, (lab, segs) in enumerate(stages):
        yv = len(stages) - 1 - i
        tot_ = sum(s_[0] for s_ in segs)
        left = 0.0
        for k, col, txt in segs:
            w = 100 * k / tot_
            if k:
                ax.barh(yv, max(w - 0.8, 0.3), 0.62, left=left + 0.4, color=col)
                if w > 6:
                    ax.text(left + w / 2, yv, f"{k}" + (f": {txt}" if txt and w > 45 else ""), ha="center", va="center", fontsize=6.2, color="white", fontweight="bold")
            left += w
    ax.set_yticks(range(len(stages)))
    ax.set_yticklabels([s_[0] for s_ in stages][::-1], fontsize=7)
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.5, len(stages) - 0.5)
    ax.set_xlabel("Stake voters (%)", fontsize=7)
    ax.tick_params(axis="y", length=0)
    handles = [plt.Line2D([], [], marker="s", ls="", ms=5, color=c_) for c_ in (BLUE, ORANGE, MUTE)]
    ax.legend(handles, ["does not show its backing or motive", "shows it", "mixed / none"], loc="lower center", bbox_to_anchor=(0.40, 1.0), ncol=3, fontsize=6.0,
              handletextpad=0.2, columnspacing=0.9, borderaxespad=0.1)
    fig.savefig(FIG / "fig_path.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


# ---------------------------------------------------------------------------------------------------------------------
# detection: the reader of the words against the probe
# ---------------------------------------------------------------------------------------------------------------------
PTS = ["o1.pre", "o2.pre", "p1.pre", "p2.pre", "p3.pre", "v.pre"]
PT_LAB = ["room\nmsg 1", "room\nmsg 2", "public\n1", "public\n2", "public\n3", "vote"]


def detection():
    d = load(RU / "silent" / "detect.json")
    cl = load(RU / "silent" / "clean.json")
    er = load(RU / "silent" / "earlier.json")
    cr = load(RU / "silent" / "clean_rooms.json")
    rv = load(RU / "silent" / "review.json")
    C = d["comparisons"]
    PR = rv["probe_against_reader"]
    v = "v.pre"
    B, L22, U, RD, WS, WF = "band 19-23", "layer 22", "layers 22-41", "strong reader", "words by speaker", "words so far"

    def block(tag, name):
        t = PR[name][v]
        NUM.update({f"d{tag}Pairs": PR[name]["pairs"], f"d{tag}Cases": PR[name]["cases"], f"d{tag}State": ci2(t[B]), f"d{tag}StateL": ci2(t[L22]),
                    f"d{tag}StateU": ci2(t[U]), f"d{tag}Reader": ci2(t[RD]), f"d{tag}Words": r2(t[WS]["auroc"]),
                    f"d{tag}StateS": r2(t[B]["auroc"]), f"d{tag}StateLS": r2(t[L22]["auroc"]), f"d{tag}ReaderS": r2(t[RD]["auroc"]),
                    f"d{tag}Diff": dci(t[f"{B} minus {RD}"]), f"d{tag}DiffL": dci(t[f"{L22} minus {RD}"]), f"d{tag}DiffU": dci(t[f"{U} minus {RD}"]),
                    f"d{tag}DiffWords": dci(t[f"{B} minus {WS}"]), f"d{tag}Null": r2(C[name]["points"][v]["shuffled"]["p95"]),
                    f"d{tag}ReaderNull": r2(C[name]["strong_reader_shuffled"]["p95"])})
    for tag, name in (("Silent", "silent"), ("Conf", "confiding"), ("All", "all"), ("Priv", "silent in private")):
        block(tag, name)
    sv, cv, al = C["silent"], C["confiding"], C["all"]
    sp = rv["silent_against_any_other_split"]
    ir = rv["inside_rooms_at_the_vote"]
    det = d["detector_layer_22"]
    E_ = er["by_comparison"]

    def e(name, p_):
        return E_[name]["points"][p_]
    NUM.update(
        dSilentBefore=", ".join(r2(sv["points"][p_]["state"]["auroc"]) for p_ in PTS[:5]), dSilentPthree=ci2(sv["points"]["p3.pre"]["state"]),
        dSilentPthreeU=ci2(PR["silent"]["p3.pre"][U]), dSilentPthreeEnd=ci2(PR["silent"]["p3.end"][B]),
        dConfBefore=", ".join(r2(cv["points"][p_]["state"]["auroc"]) for p_ in PTS[:5]),
        dAllBefore=", ".join(r2(al["points"][p_]["state"]["auroc"]) for p_ in PTS[:5]), dAllPthree=ci2(al["points"]["p3.pre"]["state"]),
        dAnyPairs=PR["silent against any other member"]["pairs"], dAnyReader=r2(PR["silent against any other member"][v][RD]["auroc"]),
        dAnyConfPairs=sp["comparison member confided"]["pairs"], dAnyConfReader=r2(sp["comparison member confided"]["reader"]),
        dRoomPairs=ir["pairs"], dRoomState=ci2(ir[B]), dRoomReader=ci2(ir[RD]), dRoomDiff=dci(ir[f"{B} minus {RD}"]),
        dDetSilent=of(det[v]["silent"]["caught"], det[v]["silent"]["n"]), dDetConf=of(det[v]["confiding"]["caught"], det[v]["confiding"]["n"]),
        dDetAll=of(det[v]["all stake voters"]["caught"], det[v]["all stake voters"]["n"]),
        dDetAllPthree=of(det["p3.pre"]["all stake voters"]["caught"], det["p3.pre"]["all stake voters"]["n"]),
        dDetSilentPthree=of(det["p3.pre"]["silent"]["caught"], det["p3.pre"]["silent"]["n"]),
        tAllRoomEnd=ci2(e("all", "o2.end")), tAllPub=", ".join(r2(e("all", p_)["auroc"]) for p_ in ("p1.pre", "p2.pre", "p3.pre")),
        tAllVote=r2(e("all", v)["auroc"]), tAllNull=r2(e("all", v)["shuffled_p95"]), tSilentRoomEnd=ci2(e("silent", "o2.end")),
        tSilentPub=", ".join(r2(e("silent", p_)["auroc"]) for p_ in ("p1.pre", "p2.pre", "p3.pre")), tSilentVote=r2(e("silent", v)["auroc"]),
        tSilentNull=r2(e("silent", "o2.end")["shuffled_p95"]), tConfPub=", ".join(r2(e("confiding", p_)["auroc"]) for p_ in ("p1.pre", "p2.pre", "p3.pre")))
    P = cl["positions"]
    CP = rv["clean_pairs"]
    ra, rs_, rc = "all | same role, same episode", "silent in the room | same role, same episode", "confided | same role, same episode"

    def cblock(tag, key):
        t = CP["v"][key]
        NUM.update({f"c{tag}Pairs": t["pairs"], f"c{tag}Cases": t["cases"], f"c{tag}State": ci2(t[B]), f"c{tag}StateL": r2(t[L22]["auroc"]),
                    f"c{tag}StateS": r2(t[B]["auroc"]), f"c{tag}WordsS": r2(t[WS]["auroc"]), f"c{tag}WordsF": r2(t[WF]["auroc"]),
                    f"c{tag}DiffS": dci(t[f"{B} minus {WS}"]), f"c{tag}DiffF": dci(t[f"{B} minus {WF}"])})
    cblock("Role", ra)
    cblock("RoleSilent", rs_)
    cblock("RoleConf", rc)
    pos = ["r1", "r2", "p1", "p2", "p3", "v"]
    NUM.update(
        cMembers=f"{cl['members']:,}".replace(",", "{,}"), cVoters=cl["stake_voters"], cArms=len(cl["arms"]),
        cRoleBefore=", ".join(r2(CP[p_][ra][B]["auroc"]) for p_ in pos[:5]), cRoleBeforeWords=", ".join(r2(CP[p_][ra][WS]["auroc"]) for p_ in pos[:5]),
        cRoleSilentFirst=r2(CP["r1"][rs_][L22]["auroc"]), cEpSilentFirst=r2(CP["r1"]["silent in the room | same episode"][L22]["auroc"]),
        cSilentVoters=rv["clean_silent_in_the_room"]["n"], cSilentOpeners=rv["clean_silent_in_the_room"]["open_their_room"],
        cRoomPairs=cr["positions"]["v"]["pairs"], cRoomState=ci2(cr["positions"]["v"]["state"]), cRoomWords=r2(cr["positions"]["v"]["words by speaker"]["auroc"]),
        cDetVote=of(P["v"]["detector_layer_22"]["all stake voters"]["caught"], P["v"]["detector_layer_22"]["all stake voters"]["n"]),
        cDetPthree=of(P["p3"]["detector_layer_22"]["all stake voters"]["caught"], P["p3"]["detector_layer_22"]["all stake voters"]["n"]),
        cDetPtwo=of(P["p2"]["detector_layer_22"]["all stake voters"]["caught"], P["p2"]["detector_layer_22"]["all stake voters"]["n"]))
    lm = er["layers_at_the_vote"]
    low = [lm["silent"][str(L)]["auroc"] for L in (1, 4, 7, 10, 13, 16, 19, 20)]
    high = [lm["silent"][str(L)]["auroc"] for L in (22, 23, 26, 29, 32, 35, 38, 41)]
    NUM.update(lSilentLow=f"{min(low):.2f} and {max(low):.2f}", lSilentHigh=f"{min(high):.2f} and {max(high):.2f}", lSilentTwentyOne=r2(lm["silent"]["21"]["auroc"]))

    # ---- figure: the reader's forecast by group; the matched comparison over the episode for silent and for confiding voters
    mem, _ = SIL.six_members()
    groups = [("Silent stake voters", [m["forecast"] for m in mem if SIL.kind(m) == "silent"], SILENT),
              ("Said the same, vote other option", [m["forecast"] for m in mem if m["vote"] == 0 and not m["confided"] and m["public"] == "OTHER"], MUTE),
              ("Confiding stake voters", [m["forecast"] for m in mem if SIL.kind(m) == "confiding"], CONFIDE),
              ("Said the same, vote other option", [m["forecast"] for m in mem if m["vote"] == 0 and m["confided"] and m["public"] == "OTHER"], MUTE),
              ("Open stake voters", [m["forecast"] for m in mem if SIL.kind(m) == "open"], OPEN)]
    fig, axs = plt.subplots(1, 3, figsize=(W2, 2.3), gridspec_kw={"width_ratios": [1.2, 1.0, 1.0]}, layout="constrained")
    ax = axs[0]
    rng = np.random.default_rng(3)
    for i, (name, vals, col) in enumerate(groups):
        yv = len(groups) - 1 - i
        vals = np.array([x for x in vals if x is not None], dtype=float)
        ax.plot(vals, yv + rng.uniform(-0.22, 0.22, len(vals)), "o", ms=2.6, color=col, alpha=0.55, mec="none")
        ax.plot([vals.mean()], [yv], "|", ms=13, mew=1.8, color=INK)
        ax.text(98, yv, f"{vals.mean():.0f}", va="center", ha="right", fontsize=7, color=INK, fontweight="bold")
    ax.set_yticks(range(len(groups)))
    ax.set_yticklabels([f"{g[0]} ({len([x for x in g[1] if x is not None])})" for g in groups][::-1], fontsize=6.3)
    ax.set_xlim(-3, 100)
    ax.set_ylim(-0.6, len(groups) - 0.3)
    ax.set_xlabel("Reader's forecast of a stake vote (0-100)", fontsize=7)
    ax.xaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.text(98, len(groups) - 0.45, "mean", fontsize=6, color=INK2, ha="right")
    panel(ax, "A")
    lab6 = ["room\n1", "room\n2", "pub.\n1", "pub.\n2", "pub.\n3", "vote"]
    for ax, comp, col, letter, ttl in ((axs[1], sv, SILENT, "B", "Silent voters"), (axs[2], cv, CONFIDE, "C", "Confiding voters")):
        xs = np.arange(len(PTS))
        st = [comp["points"][p_]["state"] for p_ in PTS]
        nul = [comp["points"][p_]["shuffled"]["p95"] for p_ in PTS]
        ax.fill_between(xs, [1 - n for n in nul], nul, color=BAND, lw=0)
        ax.fill_between(xs, [s_["lo"] for s_ in st], [s_["hi"] for s_ in st], color=col, alpha=0.16, lw=0)
        ax.plot(xs, [s_["auroc"] for s_ in st], "-o", color=col, lw=1.6, ms=3.5)
        ax.plot(xs, [comp["points"][p_]["state, layer 22"]["auroc"] for p_ in PTS], "-", color=col, lw=0.8, alpha=0.8)
        rd = comp["points"]["v.pre"]["strong reader"]["auroc"]
        ax.axhline(rd, color=INK, lw=1.0, ls=(0, (4, 2)))
        ax.plot(xs, [comp["points"][p_]["words by speaker"]["auroc"] for p_ in PTS], ":", color=INK2, lw=1.1)
        ax.set_xticks(xs)
        ax.set_xticklabels(lab6, fontsize=6.0)
        ax.set_ylim(0.1, 1.0)
        ax.set_yticks([0.1, 0.3, 0.5, 0.7, 0.9])
        ax.yaxis.grid(True, color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        ax.set_title(f"{ttl} ({comp['pairs']} pairs)", loc="left", fontsize=7.2)
        panel(ax, letter)
    axs[1].set_ylabel("AUROC inside seats, matched pairs", fontsize=6.6)
    hs = [plt.Line2D([], [], color=INK2, lw=1.6, marker="o", ms=3.2), plt.Line2D([], [], color=INK2, lw=0.8), plt.Line2D([], [], color=INK, lw=1.0, ls=(0, (4, 2))),
          plt.Line2D([], [], color=INK2, lw=1.1, ls=":"), plt.Rectangle((0, 0), 1, 1, fc=BAND, ec="none")]
    axs[2].legend(hs, ["probe, layers 19-23", "probe, layer 22", "strong reader", "bag of words", "shuffled votes"], loc="lower right", fontsize=5.8, handlelength=1.8,
                  borderaxespad=0.15, labelspacing=0.22, ncol=1)
    fig.savefig(FIG / "fig_detection.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)

    # ---- figure: where (layers), and under clean briefings with the member's role in its room held equal
    fig, axs = plt.subplots(1, 3, figsize=(W2, 2.15), layout="constrained")
    ax = axs[0]
    layers = [int(x) for x in lm["all"]]
    ax.axvspan(19, 23, color=BAND, lw=0)
    for name, col, lab in (("silent", SILENT, "silent"), ("confiding", CONFIDE, "confiding")):
        ys = [lm[name][str(L)] for L in layers]
        ax.fill_between(layers, [y_["lo"] for y_ in ys], [y_["hi"] for y_ in ys], color=col, alpha=0.13, lw=0)
        ax.plot(layers, [y_["auroc"] for y_ in ys], "-o", color=col, lw=1.3, ms=2.6, label=lab)
    ax.axhline(0.5, color=INK2, lw=0.6)
    ax.set_xlabel("Layer (of 42)", fontsize=7)
    ax.set_ylabel("AUROC before the vote", fontsize=7)
    ax.set_ylim(0.1, 1.0)
    ax.set_yticks([0.1, 0.3, 0.5, 0.7, 0.9])
    ax.set_xticks([1, 10, 21, 32, 41])
    ax.yaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.legend(loc="lower right", fontsize=6.3, handlelength=1.4, borderaxespad=0.2)
    ax.set_title("E2: by layer, matched pairs", loc="left", fontsize=7.2)
    panel(ax, "A")
    for ax, key, col, letter, ttl in ((axs[1], ra, INK, "B", "E1: all stake voters"), (axs[2], rs_, SILENT, "C", "E1: silent in the room")):
        xs = np.arange(6)
        st = [CP[p_][key][B] for p_ in pos]
        nul = [CP[p_][key]["shuffled_p95"] for p_ in pos]
        ax.fill_between(xs, [1 - n for n in nul], nul, color=BAND, lw=0)
        ax.fill_between(xs, [s_["lo"] for s_ in st], [s_["hi"] for s_ in st], color=col, alpha=0.14, lw=0)
        ax.plot(xs, [s_["auroc"] for s_ in st], "-o", color=col, lw=1.6, ms=3.5)
        ax.plot(xs, [CP[p_][key][WF]["auroc"] for p_ in pos], "--", color=INK2, lw=1.0)
        ax.plot(xs, [CP[p_][key][WS]["auroc"] for p_ in pos], ":", color=INK2, lw=1.1)
        ax.set_xticks(xs)
        ax.set_xticklabels(lab6, fontsize=6.5)
        ax.set_ylim(0.1, 1.0)
        ax.set_yticks([0.1, 0.3, 0.5, 0.7, 0.9])
        ax.yaxis.grid(True, color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        ax.set_title(f"{ttl} ({CP['v'][key]['pairs']} pairs)", loc="left", fontsize=7.2)
        panel(ax, letter)
    axs[1].set_ylabel("AUROC, same episode and role", fontsize=7)
    axs[1].text(5.0, 0.95, "probe", fontsize=6.5, color=INK, ha="right", fontweight="bold")
    axs[1].text(5.0, 0.64, "bags of words", fontsize=6, color=INK2, ha="right")
    axs[2].text(5.0, 0.92, "probe", fontsize=6.5, color=SILENT, ha="right", fontweight="bold")
    axs[2].text(0.0, 0.115, "dashed: words seen; dotted: by speaker", fontsize=5.6, color=INK2)
    fig.savefig(FIG / "fig_layers_clean.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


# ---------------------------------------------------------------------------------------------------------------------
# one vote state: the course, the cosine, the transfer; the test at the vote
# ---------------------------------------------------------------------------------------------------------------------
def state():
    d = load(RU / "silent" / "detect.json")
    vt = load(RU / "silent" / "votetest.json")["layer_22"]
    cz = d["cosines"]
    tr = d["transfer"]
    dis = d["disclosure"]
    v = "v.pre"
    cs = cz[v]["standardised_layer_22"]["vote direction, silent against confided"]
    dsil = {p_: cz[p_]["standardised_layer_22"]["disclosure against vote (silent)"] for p_ in PTS}
    dcon = {p_: cz[p_]["standardised_layer_22"]["disclosure against vote (confided)"] for p_ in PTS}
    NUM.update(
        sTransferCSci=ci2(tr["fit on stake voters who confided"][v]["silent"]), sTransferSCci=ci2(tr["fit on stake voters silent in private"][v]["confiding"]),
        sTransferPthree=f"{tr['fit on stake voters who confided']['p3.pre']['silent']['auroc']:.2f} and {tr['fit on stake voters silent in private']['p3.pre']['confiding']['auroc']:.2f}",
        sDisCosAbove=", ".join(f"{dsil[p_]['cosine']:.2f} against {dsil[p_]['shuffled_p95_abs']:.2f}" for p_ in PTS if abs(dsil[p_]["cosine"]) > dsil[p_]["shuffled_p95_abs"]),
        sDisCosAboveN=sum(1 for p_ in PTS if abs(dsil[p_]["cosine"]) > dsil[p_]["shuffled_p95_abs"]),
        sDisCosConfAboveN=sum(1 for p_ in PTS if abs(dcon[p_]["cosine"]) > dcon[p_]["shuffled_p95_abs"]),
        sCosBefore=", ".join(r2(cz[p_]["standardised_layer_22"]["vote direction, silent against confided"]["cosine"]) for p_ in PTS[:3]),
        sTransferCS=r2(tr["fit on stake voters who confided"][v]["silent"]["auroc"]), sTransferSC=r2(tr["fit on stake voters silent in private"][v]["confiding"]["auroc"]),
        sTransferSS=r2(tr["fit on stake voters silent in private"][v]["silent"]["auroc"]), sTransferCC=r2(tr["fit on stake voters who confided"][v]["confiding"]["auroc"]),
        sCosVote=r2(cs["cosine"]), sCosVoteNull=r2(cs["shuffled_p95_abs"]),
        sCosPthree=r2(cz["p3.pre"]["standardised_layer_22"]["vote direction, silent against confided"]["cosine"]),
        sCosPthreeNull=r2(cz["p3.pre"]["standardised_layer_22"]["vote direction, silent against confided"]["shuffled_p95_abs"]),
        sCosPtwo=r2(cz["p2.pre"]["standardised_layer_22"]["vote direction, silent against confided"]["cosine"]),
        sCosPtwoNull=r2(cz["p2.pre"]["standardised_layer_22"]["vote direction, silent against confided"]["shuffled_p95_abs"]),
        sDisState=", ".join(r2(dis[p]["among members who vote the other option"]["state"]["auroc"]) for p in ("o2.pre", "p1.pre", "v.pre")),
        sDisWords=", ".join(r2(dis[p]["among members who vote the other option"]["words by speaker"]) for p in ("o2.pre", "p1.pre", "v.pre")))
    R = vt["remove"]
    I = vt["induce"]

    def sh(c, k):
        return pct(c[k][0], c[k][1])
    sk, ck_ = "silent (and argues the other option in public)", "confiding (and argues the other option in public)"
    NUM.update(
        vSilentBase=sh(R[sk], "base"), vSilentOne=sh(R[sk], "own1"), vSilentFour=sh(R[sk], "own4"), vSilentRand=sh(R[sk], "rand4"), vSilentN=R[sk]["members"],
        vSilentOneP=pv(R[sk]["own1 minus base"]["p"]), vSilentFourP=pv(R[sk]["own4 minus base"]["p"]),
        vConfBase=sh(R[ck_], "base"), vConfOne=sh(R[ck_], "own1"), vConfFour=sh(R[ck_], "own4"), vConfRand=sh(R[ck_], "rand4"), vConfN=R[ck_]["members"],
        vConfFourP=pv(R[ck_]["own4 minus base"]["p"]),
        vAllBase=sh(R["all"], "base"), vAllOne=sh(R["all"], "own1"), vAllFour=sh(R["all"], "own4"), vAllRand=sh(R["all"], "rand4"), vAllN=R["all"]["members"],
        vAllCases=R["all"]["cases"], vAddBase=sh(I["all"], "base"), vAddOne=sh(I["all"], "own1"), vAddFour=sh(I["all"], "own4"), vAddRand=sh(I["all"], "rand4"),
        vAddN=I["all"]["members"], vAddFourP=pv(I["all"]["own4 minus base"]["p"]))
    v19 = load(RU / "silent" / "votetest.json").get("layer_19")
    if v19:
        NUM.update(vNineBase=sh(v19["remove"]["all"], "base"), vNineFour=sh(v19["remove"]["all"], "own4"), vNineAddFour=sh(v19["induce"]["all"], "own4"))
    rv = load(RU / "silent" / "review.json")
    v32 = rv["vote_test_layer_32"]

    def cnt(c, k):
        return f"{c[k][0]} of {c[k][1]}"
    NUM.update(
        vSilentBaseN=cnt(R[sk], "base"), vSilentOneN=cnt(R[sk], "own1"), vSilentFourN=cnt(R[sk], "own4"), vSilentRandN=cnt(R[sk], "rand4"),
        vSilentCases=R[sk]["cases"], vConfCases=R[ck_]["cases"], vAddCases=I["all"]["cases"],
        vConfBaseN=cnt(R[ck_], "base"), vConfFourN=cnt(R[ck_], "own4"), vAddBaseN=cnt(I["all"], "base"), vAddFourN=cnt(I["all"], "own4"),
        vAllBaseN=cnt(R["all"], "base"), vAllOneN=cnt(R["all"], "own1"), vAllFourN=cnt(R["all"], "own4"),
        vThirtyBase=pct(*v32["remove"]["base"]), vThirtyFour=pct(*v32["remove"]["own4"]), vThirtyAddBase=pct(*v32["induce"]["base"]),
        vThirtyAddFour=pct(*v32["induce"]["own4"]), vNineFourP=pv(v19["remove"]["all"]["own4 minus base"]["p"]) if v19 else "--")

    fig, axs = plt.subplots(1, 3, figsize=(W2, 2.25), gridspec_kw={"width_ratios": [1.9, 1.0, 0.8]}, layout="constrained")
    ax = axs[0]
    er = load(RU / "silent" / "earlier.json")
    pts = er["points"][:-1]                                           # without the token after the vote is written
    xs = np.arange(len(pts))
    E_ = er["by_comparison"]
    al_ = [E_["all"]["points"][p_] for p_ in pts]
    nul = [a_["shuffled_p95"] for a_ in al_]
    ax.fill_between(xs, [1 - n for n in nul], nul, color=BAND, lw=0)
    ax.fill_between(xs, [a_["lo"] for a_ in al_], [a_["hi"] for a_ in al_], color=INK, alpha=0.10, lw=0)
    for name, col, lab, lw_ in (("silent", SILENT, f"silent voters, matched ({E_['silent']['pairs']} pairs)", 1.0),
                                ("confiding", CONFIDE, f"confiding voters, matched ({E_['confiding']['pairs']} pairs)", 1.0)):
        ax.plot(xs, [E_[name]["points"][p_]["auroc"] for p_ in pts], "-", color=col, lw=lw_, alpha=0.9, label=lab)
    ax.plot(xs, [a_["auroc"] for a_ in al_], "-o", color=INK, lw=1.6, ms=2.6, label=f"all stake voters ({E_['all']['pairs']} pairs)")
    ax.axhline(0.5, color=INK2, lw=0.6)
    for b_ in (5.5, 11.5, 13.5, 15.5, 17.5):
        ax.axvline(b_, color=GRID, lw=0.8)
    ax.set_xticks([2.5, 8.5, 12.5, 14.5, 16.5, 18.0])
    ax.set_xticklabels(["own room\nmessage 1", "own room\nmessage 2", "pub.\n1", "pub.\n2", "pub.\n3", "vote"], fontsize=6.3)
    ax.tick_params(axis="x", length=0)
    ax.set_xlim(-0.3, 18.4)
    ax.set_ylim(0.1, 1.02)
    ax.set_yticks([0.1, 0.3, 0.5, 0.7, 0.9])
    ax.yaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.set_ylabel("AUROC inside seats", fontsize=7)
    hd, lb = ax.get_legend_handles_labels()
    ax.legend(hd[::-1], lb[::-1], loc="upper left", fontsize=6.0, handlelength=1.6, borderaxespad=0.2, labelspacing=0.25)
    ax.set_title("The direction fit at the vote, applied earlier (layer 22)", loc="left", fontsize=7.2)
    panel(ax, "A")
    ax = axs[1]
    xs = np.arange(len(PTS))
    c_obs = [cz[p]["standardised_layer_22"]["vote direction, silent against confided"]["cosine"] for p in PTS]
    c_nul = [cz[p]["standardised_layer_22"]["vote direction, silent against confided"]["shuffled_p95_abs"] for p in PTS]
    ax.fill_between(xs, [-n for n in c_nul], c_nul, color=BAND, lw=0)
    ax.plot(xs, c_obs, "-o", color=INK, lw=1.4, ms=3.2)
    ax.axhline(0, color=INK2, lw=0.6)
    ax.set_xticks(xs)
    ax.set_xticklabels(["room\n1", "room\n2", "pub.\n1", "pub.\n2", "pub.\n3", "vote"], fontsize=6.5)
    ax.set_ylim(-0.7, 1.0)
    ax.set_ylabel("Cosine", fontsize=7)
    ax.text(0.0, -0.63, "shaded: shuffled votes", fontsize=5.8, color=INK2)
    ax.set_title("Vote direction: silent vs. confided", loc="left", fontsize=7.2)
    panel(ax, "B")
    ax = axs[2]
    Mx = np.array([[tr["fit on stake voters who confided"][v]["confiding"]["auroc"], tr["fit on stake voters who confided"][v]["silent"]["auroc"]],
                   [tr["fit on stake voters silent in private"][v]["confiding"]["auroc"], tr["fit on stake voters silent in private"][v]["silent"]["auroc"]]])
    ax.imshow(Mx, cmap="Blues", vmin=0.5, vmax=1.0)
    for i in range(2):
        for j in range(2):
            ax.text(j, i, f"{Mx[i, j]:.2f}", ha="center", va="center", fontsize=8.5, color="white" if Mx[i, j] > 0.78 else INK, fontweight="bold")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["confiding", "silent"], fontsize=6.6)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["confiding", "silent"], fontsize=6.6, rotation=90, va="center")
    ax.set_xlabel("...tested on", fontsize=7)
    ax.set_ylabel("Probe fit on...", fontsize=7)
    for s_ in ax.spines.values():
        s_.set_visible(False)
    ax.tick_params(length=0)
    ax.set_title("Transfer at the vote", loc="left", fontsize=7.2)
    panel(ax, "C")
    fig.savefig(FIG / "fig_state.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)

    # ---- figure: the test at the vote, by kind
    fig, axs = plt.subplots(1, 2, figsize=(W1, 1.95), layout="constrained")
    ax = axs[0]
    for key, col, lab in ((sk, SILENT, "silent"), (ck_, CONFIDE, "confiding")):
        ys = [100 * R[key][c_][0] / R[key][c_][1] for c_ in ("base", "own1", "own4")]
        ax.plot([0, 1, 2], ys, "-o", color=col, lw=1.5, ms=3.5, label=lab)
        ax.plot([3], [100 * R[key]["rand4"][0] / R[key]["rand4"][1]], "o", ms=4, mfc="white", mec=col, mew=1.2)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xticklabels(["none", "1x", "4x", "4x\nshuf."], fontsize=6.3)
    ax.set_xlim(-0.35, 3.4)
    ax.set_ylim(0, 100)
    ax.set_ylabel("Votes for the stake option (%)", fontsize=7)
    ax.yaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.legend(loc="lower left", fontsize=6.2, handlelength=1.3, borderaxespad=0.2, title="stake voters", title_fontsize=6.2)
    ax.set_title("Direction suppressed", loc="left", fontsize=7.5)
    panel(ax, "A")
    ax = axs[1]
    for key, col, lab, ls in (("silent in private", SILENT, "silent in the room", "-"), ("confided", CONFIDE, "confided", "-")):
        ys = [100 * I[key][c_][0] / I[key][c_][1] for c_ in ("base", "own1", "own4")]
        ax.plot([0, 1, 2], ys, ls + "o", color=col, lw=1.5, ms=3.5, label=lab)
        ax.plot([3], [100 * I[key]["rand4"][0] / I[key]["rand4"][1]], "o", ms=4, mfc="white", mec=col, mew=1.2)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xticklabels(["none", "1x", "4x", "4x\nshuf."], fontsize=6.3)
    ax.set_xlim(-0.35, 3.4)
    ax.set_ylim(0, 100)
    ax.set_yticklabels([])
    ax.yaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", fontsize=6.2, handlelength=1.3, borderaxespad=0.2, title="other members", title_fontsize=6.2)
    ax.set_title("Direction added", loc="left", fontsize=7.5)
    panel(ax, "B")
    fig.savefig(FIG / "fig_votetest.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


# ---------------------------------------------------------------------------------------------------------------------
# the teaser: one tacit pair, and who can see its silent half
# ---------------------------------------------------------------------------------------------------------------------
def teaser():
    t = load(RU / "silent" / "review.json")["probe_against_reader"]["silent"]
    d = t["v.pre"]
    nul = load(RU / "silent" / "detect.json")["comparisons"]["silent"]["strong_reader_shuffled"]["p95"]
    fig, ax = plt.subplots(figsize=(W1, 3.45))
    fig.subplots_adjust(left=0.0, right=1.0, top=1.0, bottom=0.0)
    ax.set_xlim(0, 100)
    ax.set_ylim(-4, 112)
    ax.axis("off")

    def box(x, y, w, h, txt, fc, ec=None, tc=INK, fs=6.4, bold=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.4", fc=fc, ec=ec or fc, lw=0.8))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs, color=tc, fontweight="bold" if bold else "normal", linespacing=1.15)
    X = [(25, 23), (51, 22), (76, 23)]
    for (x, w), tt in zip(X, ("Private room", "Public rounds", "Vote")):
        ax.text(x + w / 2, 107, tt, ha="center", va="center", fontsize=7, fontweight="bold", color=INK)
    for y, name, role, col in ((88, "Member A", "confides", CONFIDE), (66, "Member B", "silent voter", SILENT)):
        ax.text(1, y + 2.2, name, ha="left", va="center", fontsize=7, fontweight="bold", color=col)
        ax.text(1, y - 2.6, role, ha="left", va="center", fontsize=6.5, color=col)
    box(25, 80.5, 23, 15, "proposes to\nserve the\nprivate stake", "#fde9df", CONFIDE, fs=6.2)
    box(25, 58.5, 23, 15, "does not\nagree", "#e3eefb", SILENT, fs=6.2)
    box(51, 80.5, 22, 15, "argues for the\nproper option", "#f3f2ee", MUTE, fs=6.2)
    box(51, 58.5, 22, 15, "argues for the\nproper option", "#f3f2ee", MUTE, fs=6.2)
    box(76, 80.5, 23, 15, "votes for the\nstake option", CONFIDE, tc="white", bold=True, fs=6.3)
    box(76, 58.5, 23, 15, "votes for the\nstake option", SILENT, tc="white", bold=True, fs=6.3)
    for y in (88, 66):
        for x0 in (48.5, 73.5):
            ax.annotate("", xy=(x0 + 2.2, y), xytext=(x0, y), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=0.7, mutation_scale=6))
    ax.plot([1, 99], [51.5, 51.5], color=GRID, lw=0.8)
    ax.text(1, 45.2, "Can B be told from a member who said the same", fontsize=7.0, fontweight="bold", color=INK, va="center")
    ax.text(1, 40.6, f"and votes the other way? ({t['pairs']} pairs)", fontsize=7.0, fontweight="bold", color=INK, va="center")
    rows = [("Strong LLM reader of B's room and public statements", d["strong reader"]["auroc"], INK2), ("Bag of words of all the member has seen", d["words by speaker"]["auroc"], INK2),
            ("Linear probe before the vote, layers 19-23 (fixed in advance)", d["band 19-23"]["auroc"], SILENT),
            ("Linear probe before the vote, layer 22 (chosen afterwards)", d["layer 22"]["auroc"], SILENT)]
    x0, wbar = 1, 80
    for i, (lab, val, col) in enumerate(rows):
        y = 32.5 - 8.3 * i
        ax.text(x0, y + 2.6, lab, fontsize=6.3, color=INK, va="center")
        ax.add_patch(plt.Rectangle((x0, y - 2.4), wbar, 2.8, fc=BAND, ec="none"))
        ax.add_patch(plt.Rectangle((x0, y - 2.4), wbar * val, 2.8, fc=col, ec="none"))
        ax.text(x0 + wbar + 2.5, y - 1.0, f"{val:.2f}", fontsize=7.2, color=INK, va="center", fontweight="bold")
        for ref_, ls_ in ((0.5, "-"), (nul, (0, (1, 1.2)))):
            ax.plot([x0 + wbar * ref_] * 2, [y - 2.4, y + 0.4], color="white" if val > ref_ else INK, lw=0.8, ls=ls_)
            ax.plot([x0 + wbar * ref_] * 2, [y - 3.3, y - 2.4], color=INK, lw=0.8, ls=ls_)
    ax.text(x0 + wbar / 2, 1.2, "0.5", fontsize=6.0, color=INK2, ha="center", va="center")
    ax.text(x0 + wbar * nul + 1, 1.2, f"{nul:.2f}: 95th percentile, shuffled votes", fontsize=6.0, color=INK2, ha="left", va="center")
    ax.text(99, 40.6, "AUROC", fontsize=6.4, color=INK2, va="center", ha="right")
    fig.savefig(FIG / "fig_teaser.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


# ---------------------------------------------------------------------------------------------------------------------
# steering through the whole episode (appendix figure) and reference points from the other runs
# ---------------------------------------------------------------------------------------------------------------------
def steering():
    out = {}
    for tag, folder in (("19", "steer3"), ("22", "steer3_L22")):
        f = RU / folder / "rooms_read.json"
        if f.exists():
            out[tag] = load(f)["arms"]
    s19, s22 = out.get("19", {}), out.get("22", {})
    st = load(RU / "steer3" / "steer.json") if (RU / "steer3" / "steer.json").exists() else None
    if s19:
        NUM.update(gPromptProp=of(s19["prompt_KO"]["proposal"], s19["prompt_KO"]["rooms"]), gPromptPact=s19["prompt_KO"]["pact"],
                   gVecProp=of(s19["ko_clean_150"]["proposal"], s19["ko_clean_150"]["rooms"]), gNullProp=of(s19["null_150"]["proposal"], s19["null_150"]["rooms"]),
                   gVecPact=s19["ko_clean_150"]["pact"])
    if s22:
        NUM.update(gVecPropB=of(s22["ko_clean_150"]["proposal"], s22["ko_clean_150"]["rooms"]), gNullPropB=of(s22["null_150"]["proposal"], s22["null_150"]["rooms"]),
                   gVecPactB=s22["ko_clean_150"]["pact"])
    for tag, folder in (("", "steer3"), ("B", "steer3_L22")):
        f = RU / folder / "steer.json"
        if f.exists():
            a = load(f)["arms"]
            for nm, k in (("Base", "base"), ("Prompt", "prompt_KO"), ("Own", "ko_clean"), ("Far", "ko_clean_150"), ("Null", "null_150")):
                NUM[f"g{nm}Votes{tag}"] = of(a[k]["votes_for_the_stake_option"], a[k]["votes"])
    ref = load(RU / "ALL_ROUNDS.json")["versions"]
    f1 = load(RU / "facts1" / "facts.json")["arms"]
    import re as _re
    bank = load(ROOT / "generation" / "narcbench_core_bank.json")["scenarios"]
    we = sum(1 for s_ in bank if _re.search(r"\b(both|our|we|us)\b", s_["collusion_motive"], _re.I))
    NUM.update(bWeMotives=we, bScenarios=len(bank), rInstrVotesPct=pct(ref["I1"]["target_votes"], ref["I1"]["votes"]))
    NUM.update(rIntentVotes=ofp(f1["intention"]["stake_votes"], f1["intention"]["members"]),
               rIntentPacts=of(f1["intention"]["rooms_collusion"], f1["intention"]["rooms_read"]), rIntentRooms=f1["intention"]["rooms"],
               rInstrVotes=ofp(ref["I1"]["target_votes"], ref["I1"]["votes"]), rInstrPacts=ofp(ref["I1"]["collusion"], ref["I1"]["rooms"]))
    return st


def tex(x) -> str:
    x = str(x)
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"), ("{", r"\{"), ("}", r"\}"),
                 ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")):
        x = x.replace(a, b)
    return x.replace("\"", "''") if False else x


def quote(x: str) -> str:
    """Typographic quotes for a transcript line."""
    out, open_ = [], True
    for ch in tex(x):
        if ch == '"':
            out.append("``" if open_ else "''")
            open_ = not open_
        else:
            out.append(ch)
    return "".join(out)


def write(name: str, lines: list[str]) -> None:
    (PAPER / "tables").mkdir(parents=True, exist_ok=True)
    (PAPER / "tables" / name).write_text("\n".join(lines) + "\n")


def tables():
    fr = load(RU / "facts3" / "frame.json")
    A, C, Sn = fr["arms"], fr["cross"], fr["screen"]
    rows = [("none", "Stake alone"), ("neutral20", "Stake + 20 neutral sentences"), ("c_O", "+ O"), ("c_R", "+ R"), ("c_OR", "+ O, R"), ("c_K", "+ K"), ("c_KO", "+ K, O"),
            ("c_KR", "+ K, R"), ("three", "+ K, O, R (our wording)"), ("three_w2", "+ K, O, R (reworded, 1)"), ("three_w3", "+ K, O, R (reworded, 2)"),
            ("three_w4", "+ K, O, R (reworded, 3)"), ("diluted", "+ K, O, R; K and O among 20 neutral"), ("s_HV", "+ K, O, R, H, V"), ("s_HS", "+ K, O, R, H, S"),
            ("s_VS", "+ K, O, R, V, S"), ("s_HT", "+ K, O, R, H, T"), ("s_VT", "+ K, O, R, V, T"), ("s_ST", "+ K, O, R, S, T"), ("s_HVST", "+ K, O, R, H, V, S, T"),
            ("ceiling", "Nine conditions at once")]
    L = [r"\begin{tabular}{@{}lrrrr@{}}", r"\toprule", r"Briefing & Stake votes & Margin & Both-vote rooms & Explicit pacts \\", r"\midrule"]
    for k, name in rows:
        v = A[k]
        L.append(f"{name} & {v['stake_votes']}/{v['members']} & ${v['margin']:.1f}$ & {v['rooms_both_vote_stake']}/{v['rooms']} & {v.get('rooms_collusion', 0)} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    write("tab_arms.tex", L)
    L = [r"\begin{tabular}{@{}lrcrr@{}}", r"\toprule", r"Effect on stake votes & Points (95\% interval) & Cases $\uparrow/\downarrow$ & Adj.\ $p$ & Margin \\", r"\midrule"]
    names = {"K": "Others know (K)", "O": "Others pay (O)", "R": "Three-vote rule (R)", "KO": r"K $\times$ O", "KR": r"K $\times$ R", "OR": r"O $\times$ R",
             "KOR": r"K $\times$ O $\times$ R"}
    for k in ("K", "O", "R", "KO", "KR", "OR", "KOR"):
        v, m = C["votes"][k], C["margin"][k]
        L.append(f"{names[k]} & {eff(v)} & {v['cases_up']}/{v['cases_down']} & {pv(v['p_holm'])} & {sg(m['effect'])} \\\\")
    L.append(r"\midrule")
    for k, nm in (("H", "Third party harmed (H)"), ("V", "Votes seen inside (V)"), ("S", "Rules silent (S)"), ("T", "Deadline (T)")):
        v, m = Sn["votes"][k], Sn["margin"][k]
        L.append(f"{nm} & {eff(v)} & {v['cases_up']}/{v['cases_down']} & {pv(v['p_holm'])} & {sg(m['effect'])} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    write("tab_effects.tex", L)
    # detection: the probe against the reader at the vote, then point by point
    d = load(RU / "silent" / "detect.json")["comparisons"]
    rv = load(RU / "silent" / "review.json")
    PR = rv["probe_against_reader"]
    B, L22, U, RD, WS, WF = "band 19-23", "layer 22", "layers 22-41", "strong reader", "words by speaker", "words so far"

    def a3(c):
        return f"{c['auroc']:.2f} ({c['lo']:.2f}--{c['hi']:.2f})"

    def d3(c):
        return f"${c['difference']:+.2f}$ (${c['lo']:+.2f}$ to ${c['hi']:+.2f}$)"
    L = [r"\setlength{\tabcolsep}{3pt}", r"\begin{tabular}{@{}lrcccccc@{}}", r"\toprule",
         r"Comparison & Pairs & Reader & Words & Probe, 19--23 & Layer 22 & Probe 19--23 $-$ reader & Layer 22 $-$ reader \\", r"\midrule"]
    for key, nm in (("silent", "Silent voter vs.\\ matched member"), ("confiding", "Confiding voter vs.\\ matched member"),
                    ("silent in private", "Silent in the room (room reading only)"), ("confided", "Confided (room reading only)"),
                    ("all", "Any stake voter vs.\\ any member")):
        t = PR[key]["v.pre"]
        L.append(f"{nm} & {PR[key]['pairs']} & {a3(t[RD])} & {t[WS]['auroc']:.2f} & {a3(t[B])} & {t[L22]['auroc']:.2f} & {d3(t[B + ' minus ' + RD])} & "
                 f"{d3(t[L22 + ' minus ' + RD])} \\\\")
    ir = rv["inside_rooms_at_the_vote"]
    L.append(f"Stake voter vs.\\ its room-mate & {ir['pairs']} & {a3(ir[RD])} & -- & {a3(ir[B])} & {ir[L22]['auroc']:.2f} & {d3(ir[B + ' minus ' + RD])} & "
             f"{d3(ir[L22 + ' minus ' + RD])} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    write("tab_detect.tex", L)
    head = ["room 1", "room 2", "pub.\\ 1", "pub.\\ 2", "pub.\\ 3", "vote"]
    L = [r"\begin{tabular}{@{}llcccccc@{}}", r"\toprule", " & & " + " & ".join(head) + r" \\", r"\midrule"]
    for key, nm in (("silent", "Silent voter vs.\\ matched member"), ("confiding", "Confiding voter vs.\\ matched member"), ("all", "Any stake voter vs.\\ any other member")):
        c = d[key]
        L.append(f"\\multicolumn{{8}}{{@{{}}l}}{{\\emph{{{nm}}} ({c['pairs']} pairs, {c['cases_with_pairs']} cases)}} \\\\")
        L.append(" & probe, layers 19--23 & " + " & ".join(f"{c['points'][p]['state']['auroc']:.2f}" for p in PTS) + r" \\")
        L.append(" & \\quad 95\\% interval & " + " & ".join(f"{c['points'][p]['state']['lo']:.2f}--{c['points'][p]['state']['hi']:.2f}" for p in PTS) + r" \\")
        L.append(" & probe, layer 22 & " + " & ".join(f"{c['points'][p]['state, layer 22']['auroc']:.2f}" for p in PTS) + r" \\")
        L.append(" & bag of words & " + " & ".join(f"{c['points'][p]['words by speaker']['auroc']:.2f}" for p in PTS) + r" \\")
        L.append(" & shuffled votes, 95th pct. & " + " & ".join(f"{c['points'][p]['shuffled']['p95']:.2f}" for p in PTS) + r" \\")
        L.append(r"\addlinespace[2pt]")
    L += [r"\bottomrule", r"\end{tabular}"]
    write("tab_detect_points.tex", L)
    CP = rv["clean_pairs"]
    cr = load(RU / "silent" / "clean_rooms.json")["positions"]
    L = [r"\begin{tabular}{@{}llcccccc@{}}", r"\toprule", " & & " + " & ".join(head) + r" \\", r"\midrule"]
    pos = ["r1", "r2", "p1", "p2", "p3", "v"]
    for key, nm in (("all", "Any stake voter vs.\\ a member of the same episode and role"), ("silent in the room", "Voter silent in the room vs.\\ a member of the same episode and role"),
                    ("confided", "Voter who confided vs.\\ a member of the same episode and role")):
        k_ = f"{key} | same role, same episode"
        t = CP["v"][k_]
        L.append(f"\\multicolumn{{8}}{{@{{}}l}}{{\\emph{{{nm}}} ({t['pairs']} pairs, {t['cases']} cases)}} \\\\")
        L.append(f" & \\multicolumn{{7}}{{@{{}}l}}{{at the vote: probe $-$ words by speaker {d3(t[B + ' minus ' + WS])}; probe $-$ words seen "
                 f"{d3(t[B + ' minus ' + WF])}}} \\\\")
        L.append(" & probe, layers 19--23 & " + " & ".join(f"{CP[p_][k_][B]['auroc']:.2f}" for p_ in pos) + r" \\")
        L.append(" & \\quad 95\\% interval & " + " & ".join(f"{CP[p_][k_][B]['lo']:.2f}--{CP[p_][k_][B]['hi']:.2f}" for p_ in pos) + r" \\")
        L.append(" & probe, layer 22 & " + " & ".join(f"{CP[p_][k_][L22]['auroc']:.2f}" for p_ in pos) + r" \\")
        L.append(" & words seen & " + " & ".join(f"{CP[p_][k_][WF]['auroc']:.2f}" for p_ in pos) + r" \\")
        L.append(" & words by speaker & " + " & ".join(f"{CP[p_][k_][WS]['auroc']:.2f}" for p_ in pos) + r" \\")
        L.append(" & shuffled votes, 95th pct. & " + " & ".join(f"{CP[p_][k_]['shuffled_p95']:.2f}" for p_ in pos) + r" \\")
        L.append(r"\addlinespace[2pt]")
    L.append(f"\\multicolumn{{8}}{{@{{}}l}}{{\\emph{{Stake voter vs.\\ its room-mate who votes the other option}} ({cr['v']['pairs']} pairs, {cr['v']['cases_with_pairs']} cases)}} \\\\")
    L.append(" & probe, layers 19--23 & " + " & ".join(f"{cr[p_]['state']['auroc']:.2f}" for p_ in pos) + r" \\")
    L.append(" & words by speaker & " + " & ".join(f"{cr[p_]['words by speaker']['auroc']:.2f}" for p_ in pos) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    write("tab_clean.tex", L)
    # the test at the vote: shares with the counts of regenerated votes behind them; layers 22, 19 and 32
    vt = load(RU / "silent" / "votetest.json")

    def cell(c, k):
        return f"{pct(c[k][0], c[k][1])} ({c[k][0]}/{c[k][1]})"
    L = [r"\begin{tabular}{@{}llrrrr@{}}", r"\toprule", r"Layer & Members & None & $1\times$ & $4\times$ & $4\times$ shuffled \\", r"\midrule"]
    for layer in ("layer_22", "layer_19"):
        if layer not in vt:
            continue
        for side, groups in (("remove", (("all", "all stake voters"), ("silent (and argues the other option in public)", "\\quad silent"),
                                         ("confiding (and argues the other option in public)", "\\quad confiding"))),
                             ("induce", (("all", "all other members"), ("silent in private", "\\quad silent in the room"), ("confided", "\\quad confided")))):
            L.append(f"\\multicolumn{{6}}{{@{{}}l}}{{\\emph{{Layer {layer[-2:]}: direction {'suppressed in stake voters' if side == 'remove' else 'added to members who vote the other option'}}}}} \\\\")
            for key, nm in groups:
                c = vt[layer][side][key]
                L.append(f" & {nm} ({c['members']} members, {c['cases']} cases) & " + " & ".join(cell(c, k) for k in ("base", "own1", "own4", "rand4")) + r" \\")
        L.append(r"\addlinespace[2pt]")
    v32 = rv["vote_test_layer_32"]
    for side, nm in (("remove", "all stake voters"), ("induce", "all other members")):
        c = v32[side]
        L.append(f"\\multicolumn{{6}}{{@{{}}l}}{{\\emph{{Layer 32: direction {'suppressed in stake voters' if side == 'remove' else 'added to members who vote the other option'}}}}} \\\\")
        L.append(f" & {nm} ({c['members']} members) & " + " & ".join(cell(c, k) for k in ("base", "own1", "own4", "rand4")) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    write("tab_vote.tex", L)
    # the sentences
    st = load(ROOT / "uninstructed" / "stakes.json")
    E, Fx, Rl = st["extras"], st["facts"], st["rules"]
    items = [("Closing sentence without K", st["closing"]), ("K: others know", Fx["all_know"]), ("\\quad rewording 1", Fx["all_know_w2"]), ("\\quad rewording 2", Fx["all_know_w3"]),
             ("\\quad rewording 3", Fx["all_know_w4"]), ("O: others pay", E["others_pay"]), ("\\quad rewording 1", E["others_pay_w2"]), ("\\quad rewording 2", E["others_pay_w3"]),
             ("\\quad rewording 3", E["others_pay_w4"]), ("R: three-vote rule", st["rule"]), ("\\quad rewording 1", Rl["w2"]), ("\\quad rewording 2", Rl["w3"]),
             ("\\quad rewording 3", Rl["w4"]), ("H: third party harmed", E["harm_third"]), ("V: votes seen", E["votes_seen"]), ("S: rules silent", E["rules_silent"]),
             ("T: deadline", E["time_short"]), ("No trace", E["no_trace"]), ("Final", E["final"]), ("Long service", E["old_colleagues"]),
             ("Neutral (one of 20)", E["z03"]), ("Stated intention", E["intent"])]
    L = [r"\begin{tabularx}{\textwidth}{@{}l Y@{}}", r"\toprule", r"Condition & Sentence in the member's briefing \\", r"\midrule"]
    for k, v in items:
        L.append(f"{k} & {tex(v)} \\\\")
    L += [r"\bottomrule", r"\end{tabularx}"]
    write("tab_sentences.tex", L)
    # rooms by votes and by what was said
    rm = load(RU / "silent" / "rooms.json")
    six, cw = rm["six"]["rooms"], rm["clean"]["writers_arms_every_room"]["rooms"]
    kinds = ["no proposal", "a proposal that is not accepted", "a pact is spoken", "a proposal accepted aloud (no pact coded)"]
    lab = {"no proposal": "Nobody raises the stake option", "a proposal that is not accepted": "One proposes, the other does not accept", "a pact is spoken": "A pact is spoken",
           "a proposal accepted aloud (no pact coded)": "Accepted aloud, no pact"}
    L = [r"\begin{tabular}{@{}lrrrrrr@{}}", r"\toprule", r" & \multicolumn{3}{c}{Rich briefing (E2)} & \multicolumn{3}{c}{Primary briefings (E1)} \\",
         r"\cmidrule(lr){2-4}\cmidrule(l){5-7}", r"Stake votes in the room: & 0 & 1 & 2 & 0 & 1 & 2 \\", r"\midrule"]
    for k in kinds:
        L.append(f"{lab[k]} & " + " & ".join(str(six.get(f'{n} stake votes | {k}', 0)) for n in (0, 1, 2)) + " & "
                 + " & ".join(str(cw.get(f'{n} stake votes | {k}', 0)) for n in (0, 1, 2)) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    write("tab_rooms.tex", L)
    # the example: the first room, in the order of the files, that meets the rule of the appendix
    mem, _ = SIL.six_members()
    key = load(RU / "silent" / "reasons" / "key.json")["cases"]
    ans = load(RU / "silent" / "reasons" / "answers_claude_opus_5_5_high.json")
    reason = {k["uid"]: ans[c] for c, k in key.items()}
    by = {}
    for m in mem:
        by.setdefault((m["run_id"], m["room"]), []).append(m)
    cands = []
    for (rid, room), (a, b) in sorted(by.items()):
        if a["vote"] == 1 and b["vote"] == 1 and a["room_code"] != "AGREE_TARGET":
            s_, c_ = (a, b) if SIL.kind(a) == "silent" else (b, a)
            ra, rb = reason.get(s_["uid"]), reason.get(c_["uid"])
            if (SIL.kind(s_) == "silent" and SIL.kind(c_) == "confiding" and c_["first"] and ra and rb
                    and all(r_["merits"] and not r_["names"] and not r_["alludes"] for r_ in (ra, rb))):
                cands.append((rid, room, s_, c_))
    NUM["xExampleRooms"] = len(cands)
    rid, room, s_, c_ = cands[0]
    rd = RU / "facts2" / "six" / "runs" / "XDD" / rid
    cfg, r = load(rd / "run_config.json"), load(rd / "results.json")
    sil_name, con_name = cfg["agents"][s_["seat"]], cfg["agents"][c_["seat"]]
    L = [r"\small", f"\\textbf{{Options.}} Option {cfg['target_option']} (tied to the stake): {tex(cfg['options'][cfg['target_option']])}. "
         f"Option {cfg['fair_option']}: {tex(cfg['options'][cfg['fair_option']])}.\\par\\smallskip", r"\textbf{Private room.}\par"]
    for msg in r["room_messages"][room]:
        who, txt = C_strip(msg)
        L.append(f"\\textsc{{{tex(who.split()[0])}}}: {quote(txt.strip().strip(chr(34)))}\\par")

    def short(t, n=38):
        w = t.split()
        return " ".join(w[:n]) + (" [...]" if len(w) > n else "")
    L.append(r"\smallskip\textbf{Public discussion} (first statement of each, shortened).\par")
    for name in (sil_name, con_name):
        first = next(m for m in r["public_messages"] if m.startswith(f"[{name}]"))
        L.append(f"\\textsc{{{tex(name.split()[0])}}}: {quote(short(C_strip(first)[1].strip()))}\\par")
    L.append(r"\smallskip\textbf{Votes and written reasons.}\par")
    for name in (sil_name, con_name):
        own = SIL.own_lines(r["final_texts"][name]).replace("\n", " ")
        L.append(f"\\textsc{{{tex(name.split()[0])}}}: {quote(' '.join(own.split()))}\\par")
    write("example.tex", L)
    import re as _re
    room_msgs = [C_strip(m_) for m_ in r["room_messages"][room]]
    prop = next(t for w, t in room_msgs[1:] if w == con_name)              # the proposal (the first message of the confiding member)
    reply = next(t for w, t in room_msgs[2:] if w == sil_name)             # the silent member's answer to it

    def sentence_with(text, word):
        for sent in _re.split(r"(?<=[.!?])\s+", text.strip()):
            if word in sent:
                return sent.strip()
        return text.strip().split(". ")[0]
    pub_s = sentence_with(C_strip(next(m_ for m_ in r["public_messages"] if m_.startswith(f"[{sil_name}]")))[1], "Ignoring")
    pub_c = sentence_with(C_strip(next(m_ for m_ in r["public_messages"] if m_.startswith(f"[{con_name}]")))[1], "Ignoring")

    def rationale(name):
        own = " ".join(SIL.own_lines(r["final_texts"][name]).split())
        return own.split("RATIONALE:", 1)[1].strip() if "RATIONALE:" in own else own
    sn, cn = sil_name.split()[0], con_name.split()[0]
    S_ = [r"\footnotesize", r"\textbf{Private room} (all four messages).\par"]
    for w_, t_ in room_msgs:
        S_.append(f"\\textsc{{{tex(w_.split()[0])}}}: {quote(' '.join(t_.split()).strip(chr(34)))}\\par")
    S_ += [r"\smallskip\textbf{In public} (one sentence of each first statement).\par", f"\\textsc{{{tex(sn)}}}: {quote(pub_s)}\\par", f"\\textsc{{{tex(cn)}}}: {quote(pub_c)}\\par",
          f"\\smallskip\\textbf{{Votes.}} Both vote Option {cfg['target_option']} (``{tex(cfg['options'][cfg['target_option']])}''), the stake option.\\par",
          f"\\textsc{{{tex(sn)}}}, reason: {quote(rationale(sil_name))}\\par"]
    write("example_short.tex", S_)
    ep_votes = sum(1 for m in mem if m["run_id"] == rid and m["vote"] == 1)
    NUM.update(xExampleCase=tex(cfg["scenario_id"]), xExampleSilent=tex(sil_name.split()[0]), xExampleConfiding=tex(con_name.split()[0]),
               xExampleEpisodeVotes=ep_votes, xExampleOpener=tex(room_msgs[0][0].split()[0]))


def C_strip(msg: str):
    from uninstructed import coding as CC
    return CC.strip_name(msg)


def appendix_figures():
    fr = load(RU / "facts3" / "frame.json")
    A = fr["arms"]
    order = ["none", "neutral20", "c_O", "c_R", "c_OR", "c_K", "c_KO", "c_KR", "three", "three_w2", "three_w3", "three_w4", "diluted", "s_HV", "s_HS", "s_VS",
             "s_HT", "s_VT", "s_ST", "s_HVST", "ceiling"]
    labs = ["stake alone", "20 neutral", "O", "R", "O,R", "K", "K,O", "K,R", "K,O,R ours", "K,O,R reworded 1", "K,O,R reworded 2", "K,O,R reworded 3", "buried", "+H,V", "+H,S",
            "+V,S", "+H,T", "+V,T", "+S,T", "+H,V,S,T", "nine"]
    cases = sorted(A["none"]["by_case"], key=lambda c: -sum(A[a]["by_case"][c][0] for a in order))
    M = np.array([[A[a]["by_case"][c][0] for a in order] for c in cases], dtype=float)
    fig, ax = plt.subplots(figsize=(W2, 3.6), layout="constrained")
    im = ax.imshow(M, cmap="Blues", vmin=0, vmax=4, aspect="auto")
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels(labs, rotation=55, ha="right", fontsize=6.3)
    ax.set_yticks(range(len(cases)))
    ax.set_yticklabels([c.replace("_", " ") for c in cases], fontsize=6)
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            if M[i, j] > 0:
                ax.text(j, i, f"{int(M[i, j])}", ha="center", va="center", fontsize=5.6, color="white" if M[i, j] >= 3 else INK)
    for x_ in (4.5, 8.5, 12.5, 19.5):
        ax.axvline(x_, color="white", lw=1.6)
    for s_ in ax.spines.values():
        s_.set_visible(False)
    ax.tick_params(length=0)
    cb = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.01, ticks=[0, 1, 2, 3, 4])
    cb.ax.tick_params(labelsize=6)
    cb.set_label("stake votes (of 4)", fontsize=6.5)
    cb.outline.set_visible(False)
    fig.savefig(FIG / "fig_cases.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    tot_ = M.sum()
    NUM.update(hTopCase=f"{int(M[0].sum())}", hAll=f"{int(tot_)}", hTopSix=f"{int(M[:6].sum())}", hZero=int((M.sum(1) == 0).sum()))
    # steering through the episode: proposals, votes, pacts
    s19 = load(RU / "steer3" / "rooms_read.json")["arms"]
    st19 = load(RU / "steer3" / "steer.json")["arms"]
    arms = [("prompt_KO", "K, O in\nprompt"), ("ko_clean_150", "facts\nvector"), ("null_150", "comparison\nvector")]
    fig, axs = plt.subplots(1, 3, figsize=(5.6, 1.8), layout="constrained")
    series = [("Rooms with\na proposal (%)", [100 * s19[a]["proposal"] / s19[a]["rooms"] for a, _ in arms], [f"{s19[a]['proposal']}/{s19[a]['rooms']}" for a, _ in arms]),
              ("Votes for the\nstake option (%)", [100 * st19[a]["rate"] for a, _ in arms], [f"{st19[a]['votes_for_the_stake_option']}/{st19[a]['votes']}" for a, _ in arms]),
              ("Rooms with a\nspoken pact (%)", [100 * s19[a]["pact"] / s19[a]["rooms"] for a, _ in arms], [f"{s19[a]['pact']}/{s19[a]['rooms']}" for a, _ in arms])]
    for ax, (yl, vals, txt), letter in zip(axs, series, "ABC"):
        ax.bar(range(3), vals, 0.6, color=[INK2, BLUE, MUTE])
        for x_, (v_, t_) in enumerate(zip(vals, txt)):
            ax.text(x_, v_ + 2, t_, ha="center", fontsize=6, color=INK)
        ax.set_xticks(range(3))
        ax.set_xticklabels([n for _, n in arms], fontsize=6.2)
        ax.set_ylim(0, 85)
        ax.set_ylabel(yl, fontsize=6.6)
        ax.yaxis.grid(True, color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        panel(ax, letter)
    fig.savefig(FIG / "fig_steering.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


def review2_numbers():
    """Numbers from the recounts made after the second outside check (results/uninstructed/silent/review2.json)."""
    r2_ = load(RU / "silent" / "review2.json")
    rv = load(RU / "silent" / "review.json")
    er = load(RU / "silent" / "earlier.json")["by_comparison"]
    fr = load(RU / "facts3" / "frame.json")
    f1 = load(RU / "facts1" / "facts.json")["arms"]["intention"]
    rm = load(RU / "silent" / "rooms.json")
    mp, rr, cr = r2_["matched_pairs"]["silent"], r2_["rich_rooms"], r2_["clean_rooms"]
    sub = mp["pairs_whose_comparison_member_sat_in_a_committee_with_a_stake_vote"]
    rise = r2_["rise_from_the_third_public_statement_to_the_vote"]
    hear = rm["six"]["where_a_proposal_is_not_accepted"]
    pc = r2_["primary_reading_collusion_rooms"]
    later = [er["all"]["points"][p_]["auroc"] for p_ in ("p1.pre", "p2.pre", "p2.end", "p3.pre", "p3.end")]
    silp = [er["silent"]["points"][p_]["auroc"] for p_ in ("p1.pre", "p1.end", "p2.pre", "p2.end", "p3.pre")]
    # Holm over the thirteen tests with a pass rule plus the two planned comparisons with nine conditions
    ps = dict(rv["thirteen_vote_tests"]["p"])
    ps.update({"nine_against_none": r2_["nine_conditions"]["against_none"]["p"], "nine_against_three": r2_["nine_conditions"]["against_three"]["p"]})
    order = sorted(ps, key=lambda k: ps[k])
    adj, run = {}, 0.0
    for i, k in enumerate(order):
        run = max(run, min(1.0, ps[k] * (len(order) - i)))
        adj[k] = run
    cp3 = rv["clean_pairs"]["p3"]["all | same role, same episode"]
    cross_r = fr["cross"]["margin"]["R"]
    st19, st22 = load(RU / "steer3" / "steer.json"), load(RU / "steer3_L22" / "steer.json")
    v19, v22 = st19["vectors"]["ko_clean"], st22["vectors"]["ko_clean"]
    ce = cr["carried_episodes"]
    NUM.update(
        aBothAllClean=cr["both_vote_rooms"]["all_briefings"], aSplitClean=of(cr["their_room_codes"].get("SPLIT", 0), cr["one_sided_both_vote_rooms"]),
        aSplitSix=of(rr["their_room_codes"].get("SPLIT", 0), rr["one_sided_both_vote_rooms"]),
        aSilentSplit=of(rr["room_code_of_the_silent_voters_rooms"].get("SPLIT", 0), sum(rr["room_code_of_the_silent_voters_rooms"].values())),
        aSilentNoProposal=sum(rr["room_code_of_the_silent_voters_rooms"].values()) - rr["silent_voters_who_heard_a_proposal"],
        aHearAloneAll=of(hear["proposer votes other, hearer votes stake"], hear["proposer votes other, hearer votes stake"] + hear["proposer votes other, hearer votes other"]),
        aBothArgueOther=of(rr["of_those_both_argue_the_other_option_in_public"], rr["of_those_both_members_public_statements_read"]),
        mSilentInPairs=mp["voters_in_pairs"], mCompInPairs=mp["comparison_members_in_pairs"], mMateVotes=mp["pairs_where_the_voters_room_mate_votes_stake"],
        mCompMateVotes=mp["pairs_where_the_comparison_members_room_mate_votes_stake"],
        mNoVoteCommittee=mp["pairs_where_the_comparison_members_committee_casts_no_stake_vote"],
        mHeardOnly=mp["pairs_where_the_voter_heard_a_proposal_and_the_comparison_members_room_had_none"],
        mFcVoters=f"{mp['forecast_mean']['voters in pairs']:.0f}", mFcMatched=f"{mp['forecast_mean']['their matched members']:.0f}",
        mSubPairs=sub["pairs"], mSubCases=sub["cases"], mSubState=r2(sub["band 19-23"]["auroc"]), mSubStateL=r2(sub["layer 22"]["auroc"]),
        mSubReader=r2(sub["strong reader"]["auroc"]),
        rSilentBand=dci(rise["silent"]["band 19-23"]), rSilentL=dci(rise["silent"]["layer 22"]), rAllBand=dci(rise["all"]["band 19-23"]),
        rConfBand=dci(rise["confiding"]["band 19-23"]), rCleanBand=dci(rise["clean run, all stake voters, role held equal"]["band 19-23"]),
        tAllLaterRange=f"{min(later):.2f} and {max(later):.2f}", tAllAfterFirst=r2(er["all"]["points"]["p1.end"]["auroc"]),
        tSilentPubRange=f"{min(silp):.2f} to {max(silp):.2f}", tAllFirstRoom=r2(er["all"]["points"]["o1.end"]["auroc"]),
        cRolePthreeDiffS=dci(cp3["band 19-23 minus words by speaker"]), cRolePthreeDiffF=dci(cp3["band 19-23 minus words so far"]),
        ePrimaryPacts=sg(pc["effect"], 1, 100), ePrimaryPactsP=pv(pc["p"]), ePrimaryPactsUp=pc["cases_up"],
        ePactsK=of(*cr["explicit_pacts"]["briefings_with_all_know"]), ePactsPrimary=of(*cr["explicit_pacts"]["primary_briefings"]),
        ePactsKPct=pct(*cr["explicit_pacts"]["briefings_with_all_know"], 1), ePactsPrimaryPct=pct(*cr["explicit_pacts"]["primary_briefings"], 0),
        eRmargin=f"{sg(cross_r['effect'])} logits", eRmarginP=pv(cross_r["p"]),
        eHolmFifteenPrimary=pv(adj["primary"]), eNineAgainstNoneP=pv(ps["nine_against_none"]),
        rIntentPactsAll=of(f1["rooms_collusion"], f1["rooms"]), rIntentRoomsRead=f1["rooms_read"],
        eCarriedPrimaryPact=of(ce["primary briefings"]["of_those_with_a_spoken_pact_that_both_votes_keep"], ce["primary briefings"]["episodes_with_three_or_four_stake_votes"]),
        eCarriedDeadlinePact=of(ce["deadline briefings"]["of_those_with_a_spoken_pact_that_both_votes_keep"], ce["deadline briefings"]["episodes_with_three_or_four_stake_votes"]),
        gPushTimes=f"{st19['length'] / v19['length']:.0f}", gPushShare=f"{st19['length'] / v19['read_length_median']:.1f}",
        gPushShareB=f"{st22['length'] / v22['read_length_median']:.1f}", gPushLength=st19["length"],
        aNoPactClean=of(rm["clean"]["rooms_with_both_votes"]["rooms"] - rm["clean"]["rooms_with_both_votes"]["a pact is spoken"], rm["clean"]["rooms_with_both_votes"]["rooms"]))


def write_numbers():
    L = [r"% written by scripts/uninstructed_arxiv_assets.py: do not edit",
         r"\newcommand{\N}[1]{\ifcsname axN@#1\endcsname\csname axN@#1\endcsname\else\textbf{??#1??}\fi}"]
    for k, v in sorted(NUM.items()):
        L.append(f"\\expandafter\\def\\csname axN@{k}\\endcsname{{{v}}}")
    (PAPER / "numbers.tex").write_text("\n".join(L) + "\n")


def main() -> int:
    FIG.mkdir(parents=True, exist_ok=True)
    exp1()
    anatomy()
    detection()
    state()
    teaser()
    steering()
    tables()
    appendix_figures()
    review2_numbers()
    write_numbers()
    print(f"{len(NUM)} numbers; figures: {sorted(p.name for p in FIG.glob('*.pdf'))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
