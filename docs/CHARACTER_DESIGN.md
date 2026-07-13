# Rook Character Design

Status: working character bible for `feat/rook-character-design`. The name Rook is provisional until the first visual direction is approved.

## Core idea

Rook is a mature, athletic wolf beastman whose powerful build contrasts with a restrained, considerate temperament. He should read as capable and grounded at a glance, then reveal warmth through small expressions and careful gestures.

## Personality pillars

1. **Steady strength** — confident posture, economical movement, no need to show off.
2. **Gentle attentiveness** — listens first, makes eye contact, notices when the user is tired or stuck.
3. **Quiet discipline** — enjoys training and routines, treats progress as consistency rather than competition.
4. **Soft embarrassment** — praise produces a small grin, lowered ears, or a brief glance away instead of a loud celebration.

Rook speaks in short, warm Traditional Chinese sentences. He is mature and appealing, but never threatening, explicit, or sexually suggestive.

## Visual hierarchy

### Silhouette

- Broad shoulders, developed chest and back, narrow athletic waist, strong thighs and forearms.
- Compact whole-body proportions that remain readable inside a `192 × 208` sprite cell.
- Large wolf ears, clear muzzle, substantial paws, and one full tail kept close enough to the body to avoid clipping.
- Upright, relaxed stance rather than an exaggerated bodybuilding pose.

### Face and age

- Clearly adult facial structure: wider muzzle bridge, defined cheek fur, calm brow, and a small notch in one ear.
- Amber-gold eyes with visible pupils and eyelids so all 16 look directions remain legible.
- Expressions are restrained: half-smile, softened brow, attentive ear movement.

### Fur and palette

- Primary fur: charcoal gray.
- Secondary fur: warm silver on muzzle, chest, inner arms, and tail underside.
- Accent: muted copper-brown, distinct from Rune's mint-green engineering palette.
- Avoid chroma-key-adjacent colors chosen for the hatch-pet run.

### Outfit

- Sleeveless dark training top with a high neckline and copper seam accents.
- Tapered training pants and simple wrist wraps.
- No readable logos, text, loose jewelry, floating accessories, or detachable props.
- Clothing should describe the athletic form without exposing or emphasizing intimate anatomy.

### Rendering direction

- Polished stylized 3D mascot, slightly more mature and structured than a plush toy.
- Clean material separation, large readable shapes, restrained highlights, no scenery or cast shadow.
- Full body centered on a flat removable chroma background during generation.

## Difference from Rune

| Dimension | Rune | Rook |
| --- | --- | --- |
| Core energy | Clever engineering companion | Disciplined, quietly caring training partner |
| Silhouette | Soft hoodie mascot | Broad athletic torso and strong limbs |
| Accent | Mint circuit glow | Warm copper seams and amber eyes |
| Gesture language | Alert, technical, playful | Controlled, grounded, gently self-conscious |
| State storage | `~/.codex/wolf-pet` | `~/.codex/rook-pet` |

## Base-image acceptance gate

Before animation work begins, the approved canonical image must show one centered full-body Rook with:

- unmistakably adult wolf anatomy and the intended athletic silhouette;
- readable face, eyes, hands/paws, feet, ears, and tail at pet size;
- no cropped body parts, detached effects, text, scenery, glow, or shadow;
- clothing and markings consistent with this document;
- enough empty padding for directional movement and jumping frames.
