# Research journal: milestone progress

This folder collects one document per milestone step for Andy's review. Each is a LaTeX PDF of at most five pages,
with its source next to it. Older reports are linked where they already live. To rebuild a journal document, run
`cd docs/research_journal && tectonic <name>.tex`.

| Date | Milestone | Document | In brief |
|---|---|---|---|
| 2026-11-18 | Milestone 1, the behavioural study (done) | [collusion_behaviour_study.pdf](../uninstructed_collusion/collusion_behaviour_study.pdf) (five pages) | Five rounds, 630 episodes. A stake stated as a fact gave 0 of 480 votes for the stake option; a stated wish 18%; a stated intention 61 to 63% of votes, with collusion in 24 of 48 and 80 of 200 rooms as read by Claude Fable 5.2; told to collude 72%. On the same 12 cases a stake from an office above gave 70% and a payout 38%. |
| 2026-11-19 | Milestone 2, stage 2 first pass: probes and steering tests (done) | [stage2_progress_report.pdf](../uninstructed_collusion/stage2_progress_report.pdf) (five pages plus references) | The later vote can be read from the model's state from the end of the second room message (0.61 over the room, 0.86 just before the vote), but during the room no better than from the words said so far. Steering inside recorded rooms: our own direction at four doses cut rooms with both votes for the stake option from 69% to 40%, and did nothing at natural size; the instructed benchmark's direction was the stronger lever (69% to 8%, and 49% to 71% where it was added). GPU cost $3.85. |
| 2026-11-20 | Milestone 3, plan: steering replanned (approved; nothing run) | [2026-11-20_steering_plan.pdf](2026-11-20_steering_plan.pdf) | Two agents can differ in three ways: in what they were told, in the course their episode took, and in what they hide. There is one way of intervening: a fresh episode with one vector added at its natural size, compared with the real change of prompt that the vector stands for. Questions 0 to 2 come first: what the vectors are, whether the state of an agent told to collude makes an untold agent act, and whether that is just what the prompt said. |
