# Rook Animation and Interaction Spec

Rook targets the Codex v2 pet atlas: `1536 × 2288`, `8 × 11`, with `192 × 208` cells. Rows 0–8 are standard app states; rows 9–10 contain 16 clockwise look directions.

## Standard animation rows

| Row | State | Frames | Rook-specific performance |
| ---: | --- | ---: | --- |
| 0 | `idle` | 6 | Slow chest breathing, one blink, minute ear adjustment; feet and tail base stay planted. |
| 1 | `running-right` | 8 | Controlled athletic travel to screen-right with alternating stride and compact arm swing. |
| 2 | `running-left` | 8 | Matching travel to screen-left; derive by mirror only if ear notch, seams, and lighting remain valid. |
| 3 | `waving` | 4 | One restrained open-paw greeting followed by a small warm smile; no wave marks. |
| 4 | `jumping` | 5 | Compact squat, clean vertical jump, soft recovery through body position only; no floor cue. |
| 5 | `failed` | 8 | Shoulders lower, ears angle back, then one hand rubs the back of his neck with an embarrassed half-smile. |
| 6 | `waiting` | 6 | Weight settles evenly, one palm opens slightly, eyes and ears ask for the user's decision. |
| 7 | `running` | 6 | Focused work state: grounded stance, subtle scanning gaze, flexed fingers, small decisive nod; not literal running. |
| 8 | `review` | 6 | Arms settle loosely, head tilts, eyes track the result, then a measured approving nod. |

All motion must come from the body and expression. Do not add speed lines, dust, floor shadows, floating icons, punctuation, UI, code, papers, or new props.

## Look-direction mechanics

Rook is humanoid, so the eyes lead, followed by eyelids and brow, then a restrained head/neck turn and slight upper-torso follow-through. The pelvis, feet, lower-body center, and tail base remain registered.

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
