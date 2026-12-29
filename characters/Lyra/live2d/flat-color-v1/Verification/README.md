# What was tested

[Study](../README.md) · [Demo](../Lyra.mp4) · [Results](results.json) · [Reproduction](../Reproduction/README.md)

## Before rigging

The original and recomposed illustration were compared on the same canvas before fitting the rig. [Full comparison](source_and_rebuild.png) · [Face](compare.png) · [Detached components](tiles.jpg) · [Overlap](overlap.png)

| Comparison | Silhouette intersection over union | Mean absolute premultiplied RGB error, 0–255 |
| --- | ---: | ---: |
| Rebuilt neutral stack vs. approved flat art | 89.53% | 33.424 |
| Reopened PSD vs. registered stack | 100% | 0.018 |

These scores use alpha ≥ 128 for the silhouette and the union of the two foreground masks for color. They measure overlap and channel differences. They cannot establish likeness by themselves. The corrected wing pairs have different feather placement and outer contours. In the separate [foreground crop check](foreground_metrics.json), 97.84% of sampled body pixels and 64.57% of sampled face pixels differed by at most five levels in every RGB channel. The face needed more reconstruction than the clothing.

The PSD reopened with 56 named pixel layers in the expected order. The registration map covers the 43 visible layers. The runtime adds the eight hidden mouth, blink and blush components. It omits the five alternate vowel paintings, giving 51 meshes. Each registered wing crop was compared as RGBA bytes after undoing the mirror. All four were identical.

## Native playback

The compiled model loaded through live2d-py 1.1.1 with the Cubism SDK 5-r.5 and OpenGL. The editable project reopened with the same canvas and 51 meshes. The model exposes 58 parameters and ten physics groups. [Pose inputs and readback](poses.json) · [Motion measurements](motion.json)

| Check | Observed result |
| --- | --- |
| [Head turns](head.png) and [body movement](wing.png) | Separate XYZ sweeps moved the face and jacket. Combined turns were reviewed at the edges of the fitted range. |
| [Gaze](gaze.png) and [eyelids](eyes.png) | Across its range, each independent gaze control moved the selected iris about 11.23 px horizontally or 8.03 px vertically. The other iris remained stationary to the recorded precision. |
| [Blink during speech](speak.png) | Both eye openings reached zero with mouth opening above 0.55. Winks and reopening were checked separately. |
| [Vowels](vowels.png) and [return to rest](release.png) | Five individual vowel weights were driven at zero general opening. Three mouth forms were checked through eleven opening values each. |
| [Faces](../Expressions.png) and [expression transitions](transitions.png) | All nine expression files played. The transition sheet follows Angry into Smile during mouth movement. |
| [Motion clips](clips.png) | Idle, Blink, Nod, Shake and Talk were played from the exported motion files. |
| [Wing coverage](rest.png) | No missing foreground among 229,524 tested pixels in two lower side regions of the neutral frame. The stack used alpha above 185. The render had to differ from its background by more than 16 in at least one channel. This test cannot see a fully occluded wing. |

The [film](../Lyra.mp4) updates the model at 60 Hz and presents 480 frames at 30 fps. The first 4.8 seconds combine head and body turns. The next 4.2 seconds isolate vowels and blinking. Expression changes, wing spread and return to rest follow. The eye tracking in the captions refers to scripted gaze. No microphone, camera or voice audio was used.

## Mesh checks and fixes

The [WebGL check](web.json) set Smile, head yaw, wing fan, mouth opening and one closed eye together. [Frame](web.png) · [Interactive preview](interactive.png). The local viewer also loaded all 58 parameters and 51 meshes with the separately sourced runtime.

Feather tips needed more mesh coverage. A 6.5-pixel outer margin and alpha-aware mesh fitting protected their contours. The tongue received its own smaller margin. Independent gaze was checked again after changes to eyelid behavior. Separate X and Y hair responses and the staggered wing tiers were checked through turns. The four wings, fringe, rear hair and two sidelocks each passed a 240-frame yaw sweep with no detected triangle inversion or collapse. The audit flags triangle area below 5% of its baseline magnitude. [Per-mesh results](results.json)

## Limits

- The [Cubism report](../Cubism/Lyra.moc3.report.json) records six eyelash and eye-white grids reduced from four axes to three. Another 37 internal identifiers were shortened with references updated. There were no dropped records or unmatched physics outputs.
- Fine artifacts can remain at enlarged mouth corners and hair joins. Front-view overlap can make the four wings hard to count. The [construction view](../Wings.png) shows each complete wing.
- The [VTube Studio report](../VTube%20Studio/Lyra/Lyra.vtube-studio.report.json) records partial automatic tracking coverage. Five voice-to-vowel mappings were added. Desktop playback, webcam behavior and live microphone calibration were not tested.
- The release check rebuilt all 56 layer PNGs, the layered PSD, 55 layout files, native model binary and film with identical SHA-256 values on the build machine. Editor project history, other platforms and different encoders can produce different bytes. The approved files are identified by the [inventory](../SHA256SUMS.txt).
