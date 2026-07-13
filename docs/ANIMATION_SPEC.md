# Rook Animation and Interaction Spec

Rook targets the Codex v2 pet atlas: `1536 × 2288`, `8 × 11`, with `192 × 208` cells. Rows 0–8 are standard app states; rows 9–10 contain 16 clockwise look directions.

## Standard animation rows

| Row | State | Frames | Rook-specific performance |
| ---: | --- | ---: | --- |
| 0 | `idle` | 6 | **Shirtless.** Holds one matte-black kettlebell against the front of his thigh; slow chest breathing, blink, minute ear adjustment. |
| 1 | `running-right` | 8 | **Copper singlet.** Controlled wrestler's lateral conditioning shuffle to screen-right, no equipment. |
| 2 | `running-left` | 8 | **Copper singlet.** Matching conditioning shuffle to screen-left; generate independently because the ear notch and singlet panels are asymmetric. |
| 3 | `waving` | 4 | **Shirtless.** One dumbbell stays held against the opposite hip while the free paw gives a restrained greeting; no wave marks. |
| 4 | `jumping` | 5 | **Copper singlet.** Compact bodyweight squat-jump and soft recovery through body position only; no box, floor cue, or detached equipment. |
| 5 | `failed` | 8 | **Shirtless.** Keeps a short curl bar touching both thighs, lowers shoulders and ears, then gives an embarrassed half-smile after a failed repetition. |
| 6 | `waiting` | 6 | **Copper singlet.** Resistance band remains looped between both paws and under one planted foot; poised stance asks for approval before starting. |
| 7 | `running` | 6 | **Shirtless.** Performs a controlled standing kettlebell curl/row cycle that reads as focused active work, not travel. |
| 8 | `review` | 6 | **Copper singlet.** Checks wrist-wrap tension and shoulder alignment, then gives a measured approving nod; no separate prop. |

All equipment must touch or overlap Rook's silhouette throughout every frame. Do not add speed lines, dust, floor shadows, floating icons, punctuation, UI, code, papers, racks, benches, cable machines, or detached weight plates.

## Look-direction mechanics

The 16 look-direction cells use the **copper singlet look with no equipment** so gaze remains readable. Rook is humanoid, so the eyes lead, followed by eyelids and brow, then a restrained head/neck turn and slight upper-torso follow-through. The pelvis, feet, lower-body center, and tail base remain registered.

- `000 up`: pupils and muzzle pitch upward; ears rise slightly; underside of muzzle becomes more visible.
- `090 screen-right`: nose tip and pupils cross to screen-right of head center; left cheek becomes more visible.
- `180 down`: eyelids lower, pupils and muzzle pitch down; brow softens without becoming sad.
- `270 screen-left`: nose tip and pupils cross to screen-left; right cheek and the notched ear remain identity anchors.
- Diagonals interpolate evenly in 22.5-degree steps without reversing, popping scale, or moving the feet.
- Wrist wraps and clothing seams stay attached and follow the body; the tail may lag by only a small continuous amount.

The four cardinals are hard semantic gates. The final 16-pose loop requires labeled direction review, adjacent-continuity review, and three isolated blind axis reviews before packaging.

## Interaction personality actions

| Command | State effect | Character response |
| --- | --- | --- |
| `status` | Passive decay/recovery | Quiet eye contact and an attentive ear turn. |
| `feed` | Raises fullness and mood | Accepts the meal with both hands and a grateful half-smile. |
| `train` | Uses energy, raises mood and bond | Rolls his shoulders, completes a short controlled set, then checks on the user. |
| `rest` | Restores energy | Sits back, stretches once, and wraps his tail near his feet. |
| `code` | Uses energy/fullness, raises bond and task count | Leans in with focused calm and finishes with a small approving nod. |
| `rename` | Changes display name | Repeats the new name carefully and accepts it. |

Numbers remain local and are stored separately from Rune under `CODEX_ROOK_PET_HOME` or `~/.codex/rook-pet`.
