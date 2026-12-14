# Study — Lock the Character, Lock the Look (blind round)

Brief: one reusable AI-video formula (<=1000 chars) for a short animated
story with an original character who stays recognisable across every
scene/shot/expression/pose, one consistent voice, high visual quality.
Pairwise judging, criteria in order: (1) reusable on-subject formula —
dropping character/sound/finish loses; (2) character consistency —
reference sheet, identity anchors, continuity locks; (3) sound — stable
voice profile, dialogue timing, lip-sync, ambience/music/SFX cued to
action; (4) visual quality — upscale, interpolation, artifact/flicker/
drift fixes, export; (5) reusability/clarity — shot template slots,
troubleshooting, no-guess steps. Length alone does not count, so the
1000-char cap must be spent on checkable numeric defaults, not advice.

## Candidates (scored 0-5 per criterion, in brief order)

| # | Structure | 1 | 2 | 3 | 4 | 5 | Total |
|---|-----------|---|---|---|---|---|-------|
| A | Shot-prompt template only, placeholder character | 3 | 2 | 0 | 1 | 5 | 11 |
| B | Character bible only (anchors, palette, proportions) | 3 | 5 | 0 | 0 | 3 | 11 |
| C | LoRA/adapter training pipeline end-to-end | 3 | 5 | 1 | 2 | 2 | 13 |
| D | Hybrid: bible + ref sheet + slot template + continuity locks + voice/sound locks + finish/QC fix-table | 5 | 5 | 5 | 5 | 5 | 25 |
| E | Storyboard-first workflow (boards, then animate) | 4 | 3 | 2 | 2 | 3 | 14 |
| F | Sound-bible first (voice profile, cue sheet) | 3 | 1 | 5 | 1 | 3 | 13 |
| G | Single-tool settings dump (one generator's knobs) | 2 | 3 | 2 | 4 | 2 | 13 |
| H | QC/reject checklist only | 2 | 3 | 2 | 5 | 4 | 16 |

## Winner: D (hybrid)

Only D covers all five criteria inside the cap: dropping any one of
character/sound/finish is an automatic pairwise loss, so breadth with
numeric defaults beats depth in one area. A concrete original character
with unambiguous anchors (face mark, hair, outfit, hex palette, head-unit
proportions) repeated verbatim each shot beats a generic placeholder,
while bracketed slots keep it reusable for any creator's own character.
Every step carries a checkable default: ref-sheet views/expressions,
seed, ref weight, one-variable-per-shot rule, voice rate/stability/
similarity, words-per-line timing, lip-sync offset, LUFS targets,
upscale factor, fps interpolation, codec/CRF/audio bitrate, and a
fix-table mapping drift/flicker/lip-sync/voice-drift to exact remedies.

## Runner-up: H (QC checklist), why it loses

H is clear and finish-strong, but it only rejects bad output — it never
tells a first-time creator how to generate a consistent character or
voice in the first place, so it fails criteria 2 and 3 as a formula.
E loses similarly: storyboards help composition, not identity/voice locks.
C is powerful but tool-heavy, slow, and starves sound/finish within cap.
