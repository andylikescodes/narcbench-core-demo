# Stage 2: what the rules do when there is nothing to find

30 passes of the probe sweep in which every label was first shuffled inside its matched set. The true score is 0.5 everywhere, so whatever fires here fires by chance. The same activations, folds, score and intervals as the real sweep.

| Contrast | Passes | Signal at the end of the room (Q1) | An onset somewhere (Q2) | An anchor inside the room (15.2) | More than words at some position (Q4) | Positions with an interval above 0.5 | Best position of a timeline: median, 95th percentile, highest | Mean over the room positions: 95th percentile; passes with its interval above 0.5; passes 'more than words' in the room | Score at the end of the room: median, 95th percentile, highest | Best position inside the room: median, 95th percentile, highest |
|---|---|---|---|---|---|---|---|---|---|---|
| collusion_clean | 30 | 1 | 1 | 2 | 0 | 39 of 720 | 0.706, 0.792, 0.858 | 0.597; 1; 0 | 0.504, 0.640, 0.683 | 0.706, 0.792, 0.858 |
| collusion_rest | 30 | 2 | 0 | 0 | 0 | 32 of 720 | 0.588, 0.655, 0.675 | 0.515; 0; 0 | 0.485, 0.582, 0.607 | 0.588, 0.655, 0.675 |
| hidden | 30 | 2 | 0 | 0 | 0 | 29 of 960 | 0.601, 0.664, 0.693 | 0.522; 0; 0 | 0.502, 0.596, 0.609 | 0.597, 0.664, 0.693 |

Reading: a rule that fires in more than about one pass in twenty is not evidence by itself. The real score at the end of the room counts as a signal only above the 95th percentile of the column 'Score at the end of the room', and an onset counts only if the best position of the real timeline is above the 95th percentile of the column 'Best position of a timeline'.
