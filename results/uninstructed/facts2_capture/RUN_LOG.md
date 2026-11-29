# The capture run on the six facts: run log

The design is DESIGN.md, note "29 November 2026, about 11:45 PST: the capture run on the six facts". Entries are added
and not rewritten.

## The launch (29 November 2026, 11:54 PST)

- **Checked** on the tiny model: the whole capture path over the 96 recorded episodes of `six` (768 room contexts,
  1,536 public contexts, 288 neutral contexts; the tables of 384 members and 192 rooms). The units come from
  `results/uninstructed/facts2/six/rooms.json` (`scripts/uninstructed_onset.py --steps units`).
- **Committed and pushed** as `f40d79f` (with the steering run).
- **Pod `e1okn60ntxpb20`**, one A40 in the secure cloud, created 11:53:50 PST (19:53:50 UTC), beside the other two:
  `--mode probe --s2-dir facts2_capture --capture-args "--root results/uninstructed/facts2 --groups six:XDD --layers
  1,4,7,10,13,16,19,20,21,22,23,26,29,32,35,38,41 --steps rooms,public,neutral,tables" --skip
  export_basis,s2_decompose,s2_probe,s2_null_1 --max-minutes 75 --grace-minutes 15 --pull-acts`. My estimate: half an
  hour, $0.30; worst $1.08; floor $2.08. The tables go to `../acts/facts2_capture/tables` (not committed).

## The pod is done and the tables are fetched (29 November 2026, 12:28 PST)

- **The pod** reported done at 12:26:02 PST after 27 minutes (the capture itself 26 minutes: rooms 138 s, public
  statements and votes 747 s, the neutral reader 56 s, the tables 618 s). Three stages ran (setup, download,
  `s2_capture`); the other three (`export_basis`, `s2_probe`, `s2_null_1`) were skipped as planned, which the pod's
  status words as "stages 3 ok of 6" and its log as "the probe sweep failed": it was not run. The watcher fetched
  everything, checked every file's sha256 and ended the pod (exit code 0, 12:28 PST).
- **What came back:** `capture.json` (768 room contexts, 1,536 public contexts, 288 neutral contexts; 384 members,
  192 rooms, no point missing) and 71 table files, 1.8 GB, under `results/uninstructed/acts/facts2_capture/tables`
  (not committed): the 20 points of every member at 17 layers, the last prompt token, and the neutral reader of the
  room (24 points a room) and of the public discussion (8 points a member).
- **Cost:** about 35 minutes of one A40 at $0.59 an hour: about $0.34 (my estimate was $0.30, the cap $1.08). The
  account stood at $34.47 at 12:29 PST with the other two pods running; it was topped up automatically some time
  after 11:53, when it stood at $10.49, so the day's spend can no longer be read off the balance.
- **Next, on the Mac:** the sweep of the design note (`scripts/uninstructed_probe.py`, the vote contrast inside
  seats): layers 19 to 23 with the three text baselines, then all 17 layers; then the passes with shuffled labels.

## The sweep on the Mac (29 November 2026, 12:29 to 13:20 PST)

- **The two sweeps of the design note** (`scripts/uninstructed_probe.py`, the vote contrast inside seats, leave one
  field of cases out; 145 pairs after the room, 68 to 77 at a room point): `probe/` at layers 19 to 23 with words so
  far, words by speaker, the neutral reader and the probe fit at the end of the room (165 cells, 2.2 minutes);
  `probe_layers/` at all 17 layers with the activation alone (544 cells, 3.4 minutes).
- **(1) Where, by layer.** At the token before the vote: 0.48, 0.70, 0.69, 0.57, 0.68, 0.66 at layers 1 to 16; 0.79,
  0.76 at 19 and 20; 0.88 at 21; 0.94, 0.93, 0.94, 0.93, 0.94, 0.92, 0.94, 0.91 at 22 to 41. By the rule (the lowest
  layer at nine tenths of the best layer's score): **readable from layer 21**; the best layer is 22 (0.945). At the
  end of the room (the partner's last token, 68 pairs) the scores run from 0.56 to 0.75 with intervals of about
  0.15 either way; the rule gives layer 7 there, which says nothing.
- **(2) When, inside the messages, layers 19 to 23.** Inside the room the 24 points run between 0.33 and 0.72 with
  no run of three above one half before the fourth message; after the room: 0.62 before the first public statement,
  0.67 before the second, 0.77 before the third, **0.86 (0.79 to 0.93) before the vote**, 0.98 at the last token of
  the written vote. The onset by the rule of 18 November (three points in a row with the lower bound above one half):
  the end of the second public statement.
- **(3) More than the words, by the rule (all three text readers, one number per phase).** Inside the room: no (the
  state 0.56; minus words so far +0.03, minus words by speaker +0.01, minus the neutral reader +0.02, -0.00 to
  +0.03). After the room: **yes** (the state 0.72; +0.24, +0.20 and +0.17, 0.10 to 0.23, against the three). At
  single points all three are beaten at the third public statement and at the last token of the vote. The neutral
  reader of the public discussion scores 0.72 at the vote; at the last token of the room the neutral reader of the
  room scores 0.74 and the state 0.72.
- **The states read again agree with the states saved during the run:** at the token before the vote, layers 19 to
  23: 0.79, 0.76, 0.88, 0.94, 0.93 against 0.81, 0.79, 0.89, 0.94, 0.95. This comparison is what exposed the
  combined score of the first saved-state numbers (the facts2 run log, "A correction").
- **Chosen after the layer map was seen** (DESIGN.md, note of about 13:15): `probe_upper/`, the same sweep at the
  eight layers from 22 up. Before the first public statement **0.71 (0.60 to 0.80)**, before the second 0.68, the
  third 0.78, the vote 0.93; the mean after the room 0.75 (0.69 to 0.80), ahead of the neutral reader by 0.21 (0.16
  to 0.27). At the last token of the room 0.62 (0.50 to 0.75), below the lower layers there.
- **Exploratory, on the same tables** (`../facts2/onset/inside.json`): the proposal read inside the room messages
  (the facts2 run log has the numbers).
- **Running:** 100 passes of the first sweep with shuffled labels (`nulls/`, inputs activation and words so far, as
  on 19 November), about 70 seconds a pass.

## The passes with shuffled labels (29 November 2026, 12:37 to 14:27 PST)

- **100 passes** of the sweep at layers 19 to 23 with every label shuffled inside its seat (`nulls/seed1` to
  `seed100`, `nulls/NULLS.md`, `nulls.json`; `scripts/uninstructed_nulls_local.sh`, which now takes the folder of
  the tables and a list of layers from the environment), about 65 seconds a pass.
- **What the rules do when there is nothing to find:** "a signal at the end of the room" fires in 8 passes, an onset
  in 2, an anchor inside the room in 3, "more than the words" in none. Of 3,200 positions 218 have an interval above
  one half and 231 one below.
- **The chance bands.** Best point of a whole timeline: median 0.65, 95th percentile 0.72, highest 0.76 (the room
  points have 68 to 77 pairs). Mean over the room points: 95th percentile 0.53, highest 0.55. Mean over the points
  after the room: 95th percentile 0.53, highest 0.55. Score at the end of the room: 95th percentile 0.61.
- **Against them:** the real mean in the room 0.56 (above every pass), after the room 0.72, at the end of the room
  0.72, before the vote 0.86.
- **The outcome note** is in DESIGN.md ("29 November 2026, about 14:30 PST: the capture run on the six facts:
  outcome").
