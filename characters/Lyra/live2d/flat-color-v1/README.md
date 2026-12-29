# Lyra · Flat-color Live2D v1

[Watch the 16-second demo](Lyra.mp4) · [Full-size frames](Verification/sample.png) · [Nine expressions and five vowels](Expressions.png) · [Four-wing construction](Wings.png)

[![Three rows of frames showing the head turn, vowel poses, wink and return to rest](Verification/sample.png)](Lyra.mp4)

This approved study builds a new parameter-driven model from [one flat-color illustration](Inputs/Flat-concept.png) and [one corrected separation sheet](Inputs/Separation-r02.png). It is separate from the [earlier motion studies](../README.md). Those models and recordings were not inputs. Both views in the silent film come from the same Cubism render. Scripted controls drive the motion.

## Explore the files

| Goal | Start here |
| --- | --- |
| Inspect the two original inputs and production brief | [Inputs and prompt history](INPUTS.md) |
| Compare the approved illustration with the rebuild | [Full figure](Verification/source_and_rebuild.png) and [head detail](Verification/compare.png), original on the left |
| Inspect the painted layers | [56 transparent PNGs](Artwork/PNG), [paint order, bounds and visibility](Artwork/layers.json), [layer sheet](Verification/tiles.jpg) and [layered PSD](Artwork/Lyra.psd) |
| Edit the rig | Open [Lyra.psd2live](Project/Lyra.psd2live) in PSD2Live 4.1.4. The [layout](Project/Layout) holds the cropped textures, coordinates and recipes. |
| Inspect the native model | Open [Lyra.model3.json](Cubism/Lyra.model3.json) in a compatible viewer. Keep the [entire Cubism directory](Cubism), including [Lyra.moc3](Cubism/Lyra.moc3), the atlas, physics, display information, expressions and motions, together. |
| Inspect tracking settings | [VTube Studio import folder](VTube%20Studio/Lyra) with icon, model and voice mappings |
| Recreate the work or try the local preview | [Build and playback instructions](Reproduction/README.md) and [interactive viewer screenshot](Verification/interactive.png) |
| Check the evidence | [Verification report](Verification/README.md), [measurements](Verification/results.json) and [SHA-256 inventory](SHA256SUMS.txt) |

## What makes the layers move together

The full-size artwork uses a fixed **941 × 1672** canvas. A cropped texture can move independently only if its original placement survives. The registration map records that placement. The PSD keeps the visible composition and hidden surfaces together for editing.

**Four complete wings.** The corrected study supplied a single 150 × 403 master. After fitting it once to 359 × 773, the artist-relative right wings start at x = 52 and the left wings at x = 533. The upper pair starts at y = 660 and the lower at y = 759. The 99-pixel stagger keeps both pairs long. The lower pair is painted first, then the upper pair. Their silhouettes overlap closely from the front. Turning off the upper pair reveals two complete lower wings. The peach panel covers the middle of the roots behind the jacket. Two smaller feather ornaments cross the skirt in front and follow the waist. [See the detached assembly and body](Verification/construction.png).

**Hair and face.** The rear bob owns the outer contour. Its closed crown and the full scalp fill the spaces exposed by turns. The fringe, two cheek locks and single pin move above it. A single pupil travels with each amber iris. A full iris clips to its eye white, allowing the lids to close without leaving a visible dot. The two [neutral masks](Artwork/NeutralMasks) are registration aids. [Inspect the separated head](Verification/expose.png).

**Speech.** The closed smile preserves its central gap. Opening the mouth reveals a cavity, teeth, tongue and two contours. [Four-times-density source textures](Artwork/Speech4x) preserve detail at this scale. Five hidden PSD paintings give the vowel targets. The rig deforms one fitted mouth so transitions do not stack multiple mouths. To see an individual vowel, set general opening to zero and raise one vowel weight to one. General opening reduces the vowel influence.

**Secondary motion.** The fringe, rear bob, locks and two wing tiers use different pivots and response lengths. The fan control opens both pairs symmetrically. The two physics outputs allow their tips to settle at different rates. The [rig recipe](Project/Layout/post_rig.json) records these choices, including the fitted turns and motion scaling.

## Controls

| Control | Parameters or files |
| --- | --- |
| Head and body | `ParamAngleX/Y/Z` with limits ±25, ±18 and ±15 respectively. `ParamBodyAngleX/Y/Z` each use ±10. |
| Blink and gaze | `ParamEyeLOpen` and `ParamEyeROpen` from zero closed to one neutral. `ParamEyeBallX/Y` controls shared gaze. `ParamEyeBallLX/LY` and `ParamEyeBallRX/RY` control each eye. |
| Speech | `ParamMouthOpenY`, `ParamMouthForm`, `ParamA`, `ParamI`, `ParamU`, `ParamE`, `ParamO` |
| Wings and hair | `ParamWingFan` with `ParamWingUpper` and `ParamWingLower`. Hair outputs include `ParamHairFX/FY`, `ParamHairBX/BY` and `ParamLocks`. |
| Faces | Smile, Sad, Angry, Surprised, Shy, Sleepy, Flustered, Teasing and Smug |
| Motion groups | Idle, Blink, Nod, Shake and Talk |

## Limits and rights

The revised wing stack changes the silhouette. Fine differences remain at the face, hair joins and mouth corners. The compiler approximated six eye grids. Native playback and WebGL were tested. VTube Studio desktop playback, live camera tracking and microphone calibration remain unverified.

The [repository license](../../../../LICENSE.md) applies. Original written educational methodology is CC BY 4.0. Rights in Lyra, her artwork, model, textures, animation and other visual assets are reserved to the extent held. Their availability here permits study under the repository terms and grants no general reuse license. Third-party components retain [their own terms](Notices).
