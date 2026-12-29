# Inputs and prompt history

[Back to the study](README.md) · [Reproduction notes](Reproduction/README.md)

## The only visual inputs

| Original file | Role in this study | SHA-256 |
| --- | --- | --- |
| [Flat-color concept](Inputs/Flat-concept.png) | 941 × 1672 RGBA. Fixed canvas, body proportions, expression, visible colors and linework. | `8c9ef3174341bc44b7744496b4ff132ab5cadf0fa1f619b317305d40081daa99` |
| [Separation revision 02](Inputs/Separation-r02.png) | 2100 × 1450 RGB. Complete wing master, root separation, front and rear hair ownership and waist ornaments. | `bbbfae81f6424565cc005e70f38241f956f1e418617192267bad1fc8c5c57eff` |

Both files retain their original bytes. The [registration reference](Artwork/approved.png) has the same decoded RGBA pixels as the concept. The separation sheet is a study at several scales. Only the registered PNGs belong in the editable stack.

## How the brief evolved

The two finished images were supplied as approved inputs. Their original generation prompts were unavailable for this build. The [earlier settei prompts](../../PROMPTS.md) describe a separate body of work. No image generation service was used to prepare this model.

The following production directions are excerpts of the supplied brief in task order. They record the constraints used here without publishing conversation history.

1. **Identity.** “Use the attached approved flat-color Lyra illustration and corrected separation study as the only design references. Do not redesign Lyra or reuse previous failed Lyra rigs. Preserve her proportions, hairstyle, amber eyes, expression, palette, clothing and accessories.”
2. **Construction.** “Follow the exact wing construction: four identical complete wings, two upper and two lower, offset vertically and mirrored across the body. No truncated wings. Preserve the peach jacket back panel separating their roots, and keep the waist feather ornaments separate from the real wings.”
3. **Separation.** “Produce actual individually painted, transparent, pixel-registered layers on one fixed canvas, with reconstructed hidden surfaces and no duplicated hair, pupils or facial features.” The requested subdivisions included the head and neck, rear hair, fringe, sidelocks, pin, limbs, clothing, wings, waist details, independent eye components and the anatomy of speech.
4. **Validation.** “Preserve the original visible pixels wherever possible. Verify the recomposite against Lyra's reference before rigging.” The final brief called for head and body turns, gaze, blinking during speech, five vowels, expressions, hair physics and wing movement in an exported viewer.

## Technical references

- [live2d-from-image at 257ec42](https://github.com/shino369/live2d-from-image/tree/257ec422a364940b49818238b90725b924375ba3) supplied the [skill](https://github.com/shino369/live2d-from-image/blob/257ec422a364940b49818238b90725b924375ba3/SKILL.md), [registered-parts workflow, rigging and motion checks](https://github.com/shino369/live2d-from-image/tree/257ec422a364940b49818238b90725b924375ba3/references) and the verification scripts. The local registered-PNG route was used.
- [PSD2Live 4.1.4 at 9970edf](https://github.com/tsunehimatoi/psd2live/tree/9970edfba04e050da5aabeff750353f5e82c123a) supplied the editor, headless project operations, rig generation, physics and export targets. The study uses the modern-standard preset plus Lyra-specific changes. See the [upstream licensing breakdown](https://github.com/tsunehimatoi/psd2live/tree/v4.1.4#license).
- [E-chan source at ba2fb3c](https://github.com/shino369/echan/tree/ba2fb3cd1d1957ebc5845e7c5061edd65fb1501f) and the [2.3 release](https://github.com/shino369/echan/releases/tag/model-v2.3) informed the grouping of eye and mouth controls, the separation of expressions from motion clips and the organization of interactive parameters. The release archive was checked against its [upstream manifest](https://github.com/shino369/echan/blob/ba2fb3cd1d1957ebc5845e7c5061edd65fb1501f/assets.json) and only the control metadata in `rig.json` and `web_ui.json` was read from it. Lyra's geometry, paint, expression weights, pivots and physics were built for her own layers. No E-chan files are included or required.
- The [Cubism SDK](https://www.live2d.com/en/sdk/download/) and [live2d-py](https://pypi.org/project/live2d-py/1.1.1/) were used for native playback. [VTube Studio](https://denchisoft.com/) was an export target. Obtain any tools separately under their respective terms. No endorsement is implied.

The [repository license](../../../../LICENSE.md) distinguishes general methodology from character-specific materials. The two supplied illustrations, character directions, expressive assets and model are part of the Lyra study.
