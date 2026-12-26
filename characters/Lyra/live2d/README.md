# Lyra · Live2D animation study

**Approved checkpoint:** Lyra 22, Fireflies mouth revision 5, selected on 24 December 2026 before the companion-app work. The approved original eyes, face, hairstyle, outfit, wings and motion controller were retained. This is documentation of an approved 2D study, not a distribution of editable Cubism files, a finished 3D avatar, or a claim of live tracking.

## Demonstration: Muse vs. Lyra 17

[Watch the six-performance comparison](media/muse-vs-lyra17.mp4) (MP4, 1280 × 720, 24 fps, 39 seconds, 936 frames; silent compressed viewing copy of the original 1920 × 1080 export).

**Left:** original Muse visual references. **Right:** Lyra 17 reconstructed with an editable browser drawing rig. This is the historical comparison selected to demonstrate the frame-by-frame correction method. It is not the later native Live2D model. The six takes compare facial expressions, hands and larger movements against the same source timestamps.

Lyra 17 uses separate head and body drawing banks, deformation grids and localized redraws from the Muse studies. It can replay the six fitted performances without needing a source movie at runtime; this does not establish generalization to arbitrary poses. The subsequent Lyra 22 checkpoint uses a separate parameter-driven Cubism rig and a corrected mouth.

## Approved demonstration: Lyra 22 synchronized speech

[Watch the approved full-body Lyra 22 Fireflies performance](media/lyra22-approved-speech.mp4) (MP4, 900 × 1600, 24 fps, 23.5 seconds; 564 frames, with recorded speech audio).

The approved revision is shown alone, with the corrected mouth following the English voice. This is the evidence for the native parameter-driven speech workflow below, not the earlier drawing-based Muse comparison. The seven-second vowel comparison and separate voice masters, editable models, timelines, textures, and recovery archives remain private.

## Why Muse was used

A still character illustration tells us how Lyra looks, but not how her eyelids, iris exposure, mouth, cheeks, fringe, and head react over time. Starting with Lyra's approved art, Muse generated short expression or vowel studies. They served as targets for a human and agent to observe; Live2D still needed artwork, mesh deformation, clipping, keyforms, and a control system of its own.

- [LYR-010](../settei/LYR-010-Everyday-expressions.png) and [LYR-013](../settei/LYR-013-Action-expressions.png) distinguish conversational mouth shapes from effort/shouting. [LYR-012](../settei/LYR-012-Head-angles.png) anchors facial identity across angles.
- Muse is valuable for entrances and releases: a blink, reopening, the held glance, a changing smile, then return to neutral. Do not treat every generated frame as a new canonical face.
- Use a rendering reference to judge motion, not to justify changing the character's identity, apparent maturity, or costume.

## Frame-by-frame workflow

1. **Preserve the source.** Generate a short reference from the approved illustration, retain the decoded source at its true size, frame order and rate. The early comparison used 24 fps. Do not repeatedly transcode to JPEG for measurements.
2. **Identify the important frames.** Mark the neutral pose, lead-in, closures, reopenings, expression peaks, and release. Track landmarks such as nose, eye corners, iris exposure, brows, lip contours, and collar. Use the source timestamps, not an arbitrary pose match.
3. **Control the comparison.** Compare the actual model render and the matching reference frame side by side; fix framing, scale and camera for the local study. Separate head movement and eyelid/mouth shape; a moving head can make a fixed crop appear worse even when the local shape is correct.
4. **Isolate the defect.** Preserve accepted areas. Change the smallest relevant mesh, clipping region, warp, or parameter/keyform. For a blink, move the upper lash with the lid and mask iris, white, and highlight together. Keep eye corners, temples and fringe stable. For vowels, keep the neutral mouth and treat height, width/roundness and corner shape separately.
5. **Render, compare, repeat.** Evaluate the corrected frame against Muse immediately, then inspect the preceding and following frames and the full decoded clip at normal and slower speed. If an improvement shifts the artifact into the next frame, the correction has not passed. Repeat until the visible problem is resolved or explicitly record what remains.
6. **Test independent controls.** Freeze the reference clock. Drive the real rig with independently chosen parameter values, other expressions and new speech. Reference-frame replay and real parameter-driven control are different tests.
7. **Retain a reproducible checkpoint.** Preserve the approved model, source cues, motion curves, review frames, metrics and original exports separately. Verify the decoded video and native model/timeline readback. Do not call a file a working live webcam or microphone rig merely because a recorded playback succeeds.

## Evolution of the method

### Lyra 11 — approved appearance study (23 December)

The earlier browser prototype retained the source drawings and cues from two Muse expression studies (192 and 168 portrait frames at 24 fps). It decoded video to RGBA; tracked the eyes, brows, lips and collar; and recomposed seven separated regions through a lossless atlas, retaining the original timing. It reproduced all 360 portrait frames and all 358 within-clip transitions in the specific replay comparison. That was verification of **reference replay**, not proof of an independently animated Cubism model. Separate manual-control tests explored how far the reconstructed layers could move. Novel poses, free turns and full-body motion still required review.

### Lyra 17 — the correction rule

Compare each actual corrected drawing/renderer output against the corresponding Muse frame and its neighbors, rather than judging a single selected pose. Keep approved regional changes isolated and distinguish driven controls from reference playback. This avoids rewarding a perfect replay of supplied art when the target is a flexible avatar.

The six-take comparison uses 243 head drawings, 198 lower drawings, independent deformation grids, localized hand fits and 1,396 smaller drawing pieces. Fit the head and body separately, align and regularize optical-flow grids, and isolate visible occlusions (eyelids, jaw, fingers, sleeve edges and hair ends) rather than stretching the adjacent feature. All 936 timestamps aligned at 24 fps. The mean absolute color-channel difference of the decoded face crop decreased from 13.70 to 3.48 on a 0–255 scale relative to Lyra 16; visible hands decreased from 40.89 to 3.54. These are in-sample comparisons against the same reference used for fitting, not percentages of likeness or proof of a native/live rig. The held-pose control test was separate.

### Lyra 22 — independent mouth correction, revision 5

The prior mouth was a small angled smile; scaling it vertically made speech shallow and tilted. The revised mouth has a separate rest smile, a clipped interior, upper teeth, tongue and two lip contours. The original resting face remains intact. Three controls shape the conversational mouth:

| Parameter | Purpose |
| --- | --- |
| `ParamMouthOpenY` | Closed to tall open vowel, on a 0–1 range. |
| `ParamRound` | Round or purse the mouth; negative values broaden tooth exposure. |
| `ParamMouthForm` | Independently shape the corners of the smile. |

### How the avatar followed the voice

1. Align the recorded voice with frame zero of the 24 fps animation timeline. Preserve the original take and playback timing.
2. Listen for consonant closures and vowel peaks. Author timing cues for full closures and the intended vowel shape, using Muse only to guide the visual mouth shapes.
3. Derive a band-limited envelope from the voice signal to vary aperture smoothly within those constraints, rather than opening the same smile in proportion to raw volume. Use independently keyed opening, roundness and corner form. Clipping prevents teeth and tongue leaving the interior.
4. Preserve the existing head, body, gaze, hair and motion controller. Bake the approved speech keys and render the actual Cubism model; do not replace mouth pixels with footage.
5. Check the decoded export against the original voice for timing and look at transitions by eye. Do not mistake the resulting authored performance for proven real-time microphone-driven lip sync. The [Cubism clipping guide](https://docs.live2d.com/en/cubism-editor-manual/clipping-mask/) is public technical documentation; the contours and parameter values were fitted for Lyra rather than copied from it.

## What was verified

- The vowel study contains 168 frames at 24 fps. In its fixed crop, mean absolute width-plus-height difference from the reference dropped from **17.66 px to 2.62 px**. Example: at frame 28 the outline was 40 × 44 px in Muse, 60 × 28 px before, and 40 × 44 px after. This is an outline measurement, not a quality percentage or proof of identical mouth internals.
- The fixed-window mean RGB difference dropped from 14.07 to 10.37 on a 0–255 scale. Consecutive-frame difference increased from 2.31 to 2.77; motion still has residual differences. Teeth/corners and return to smile deserve visual review, as do the effects of slight reference head motion.
- The independent 23.5-second English speech test used 564 visible frames and 45 parameters. The native reader recovered 37 meshes, 13 deformers and 45 controls, and the timeline was re-rendered through Cubism Core. The preserved atlas matched the delivered texture. The original and revised speech renders were identical outside the fixed mouth region before encoding. Export timing and audio alignment were checked against the WAV, not assumed from the video alone.
- Native file parsing and runtime playback were verified. A GUI resave in Cubism Editor and live microphone/camera tracking were **not** verified for this revision. Later experimental eyes and head-turn studies did not replace the approved checkpoint.

## Instructions for another agent

For a new character, apply the workflow and visual checks with that character's original master art, new motion references and a compatible rig. Do not copy Lyra's identity or any exact texture or artwork. Do not generate an apparent successful comparison by layering the reference film over the target render. Inspect every changed region and adjoining frames, keep a frozen baseline, and document limitations as well as successful tests.

The written method is covered by the [repository's documentation license](../../../LICENSE.md); the character, visual reference and demonstration are not licensed for reuse. No production project, voice model or third-party source asset is distributed.
