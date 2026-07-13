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

### Approved outfit variants

Rook has two intentional, identity-locked training looks. Every generated row must use one of these exact variants rather than inventing a third outfit.

1. **Shirtless strength look** — bare upper torso with clearly defined adult pectorals, shoulders, arms, and abdominal muscles; dark training shorts, simple wrist wraps, and bare wolf feet. Fur coverage remains natural and non-explicit.
2. **Copper singlet look** — full dark charcoal wrestling singlet with muted copper side panels and seams, plus the same wrist wraps and bare wolf feet. The singlet covers the torso through the upper thighs and remains athletic rather than fetish-styled.

The face, fur markings, ear notch, proportions, wrist wraps, and palette are identical between both looks. No readable logos, text, jewelry, or loose accessories.

### Gym equipment language

- Equipment must remain physically held, worn, braced against, or overlapped by Rook so the sprite stays one readable component.
- Prefer compact matte-black equipment with copper grip accents: adjustable dumbbells, one kettlebell, a short curl bar, resistance band, or compact ab wheel.
- Large machines, racks, benches, cables, mirrors, floor plates, and detached weights are excluded because they cannot remain readable and connected inside a `192 × 208` cell.
- Equipment may change by animation row only when the row specification names it. Its material and visual language must remain consistent.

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
- both approved outfit variants shown as a coherent model sheet, with identical anatomy and markings;
- at least one compact attached gym implement establishing the equipment design language;
- enough empty padding for directional movement and jumping frames.
