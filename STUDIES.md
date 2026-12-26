# Lyra · Design Studies and Lessons

This document is an agent-facing study of Lyra's design and the work needed to make that design consistent. It distinguishes approved visual direction, observations from existing studies, and proposed production methods. Read [Lyra's character guide](characters/Lyra/README.md) first. No study replaces the original settei.

## 1. Lyra's visual language

| Study | What the agent should learn | Review |
| --- | --- | --- |
| [LYR-007 · Everyday outfit](characters/Lyra/settei/LYR-007-Everyday-outfit.png) | Silhouette, layering, fastening, sleeves, footwear, four distinct back wings, and accessory placement. | Match the same character and construction from each angle. Do not move wing roots when they overlap. |
| [LYR-008 · Training uniform](characters/Lyra/settei/LYR-008-Training-uniform.png) | How to design another costume for the same character. | Keep face, body proportions and identity; do not merge outfits. |
| [LYR-009 · After the rain](characters/Lyra/settei/LYR-009-After-the-rain.png) | Wetness changes surface reflections, folds and feather weight without changing the base design. | Localize material effects rather than applying generic gloss. |
| [LYR-010 · Everyday expressions](characters/Lyra/settei/LYR-010-Everyday-expressions.png) | Restrained acting via eyelids, lips, eyebrows and subtle gaze. | Preserve the original facial structure and apparent maturity. |
| [LYR-011 · Flight expressions](characters/Lyra/settei/LYR-011-Flight-expressions.png) | Exertion and wind change the expression, hair and feather motion. | Do not turn physical effort into a different character or alter costume construction. |
| [LYR-012 · Head angles](characters/Lyra/settei/LYR-012-Head-angles.png) | Foreshortening of eye, cheek, jaw and hair, with consistent head volume. | Single feather on anatomical left; do not mirror the ornament or flatten the face. |
| [LYR-013 · Action expressions](characters/Lyra/settei/LYR-013-Action-expressions.png) | More forceful expressions, controlled mouth shapes and blink/eye detail. | Change acting, not facial proportions; use these expressions as performance references rather than neutral masters. |

## 2. Findings from iteration

- **Identity before finish.** The original face was preferred to alternative facial designs. Keep the narrow honey-amber eyes, half-lidded gaze, tapered jaw, indigo bob and restrained expression. A successful painterly treatment does not excuse a different face.
- **Four wings are a design constraint.** Two upper and two lower, all rooted on the back. Upper wings angle down, the pairs remain distinct and the resting shape stays compact. Do not lose a pair in front or profile, attach it to the arms, or replace the silhouette with two generic wings. Maintain the wing bands and gold accents.
- **Follow the form with color.** Use fine colored contours, soft reflected light, violet shadows, cobalt hair highlights and tapered feather strokes. Fabric should read as layered cloth, feathers as layered feathers, and gold as controlled accents. Avoid broad plastic highlights or flattening outlines.
- **One view is not a model sheet.** Establish one approved master. Match head size, eye height, jaw, body scale, sole line, wing roots, jewelry and garment closure in the other views. Resolve ambiguity before creating extra sheets. Do not average unrelated generations.
- **Keep art and production variants separate.** The detailed watercolor look is useful for illustrations; simplified cel-shaded rendering can help a 3D pipeline interpret shapes. It must retain the same identity and construction. An in-progress production render cannot supersede the art reference.
- **Natural motion is a visual requirement.** Adjacent frames matter. A head should turn with believable volume, not slide like a flat mask. Lips, cheeks, eyelids and hair must follow the same face. Inspect source-matched head turns, individual expressions and the whole motion rather than accepting a metric alone.
- **Respect the source.** When a workflow depends on a documented sequence, complete and inspect each stage before proceeding. Do not substitute custom fixes, silently skip steps, or mark an unresolved experiment approved.

## 3. New character design study

The method applies to any character design. Follow the new brief first: choose subject, anatomy, personality, silhouette, visual treatment, palette and construction to fit that concept. Lyra's bird-associated attributes, feathers, wings, colors and clothes are examples specific to her design, not transferable requirements. If the brief calls for a different style, use it. If the brief calls for her art direction, transfer rendering techniques without transferring identity. Build a single coherent master and then create a settei with construction views, a head-turn grid, everyday acting and one action sheet. Use the [general design guide](AGENTS.md) and, only when the requested style fits, the [optional art-direction example](characters/Lyra/README.md#guide-for-design-agents).

## 4. Earlier exploration: Sena (pre-Lyra)

Sena is an archived precursor study. These lessons illustrate development of an original character and garment architecture; they are not a second master for Lyra.

### Historical comparison sheets

- [Sena 01, individual comparison](sheets/studies/Sena-01-individual-comparison.png): use this sneaker shape and visible ankle gap, not the group-sheet pair.
- [Face study 2](sheets/studies/Sena-01-face-study-2.png): stronger illustrated volume than the first test, but not a final approval of the face.
- [Hybrid finish, rejected study 1](sheets/studies/Sena-01-hybrid-finish.png): hard shadows and heavy edges flattened the result. Do not use hard cel shading as a shortcut for a dimensional illustrated render.
- [Sena with the dimensional illustrated finish, before matting](sheets/studies/Sena-01-illustrated-finish.png): the source for the approved 16:9 framing and a direct comparison for the matte pass. The sleeves, shoulders, and back were too glossy.
- [Outfits 01–06](sheets/studies/Sena-outfits-1.png) and [07–12](sheets/studies/Sena-outfits-2.png): exploration boards, not group approvals.
- [Outfit 07 without the ring](sheets/studies/Sena-07-no-ring.png): the dress and sandals worked; remove the ring because it crossed the arm's movement path.
- [Outfit 12, hem length comparison](sheets/studies/Sena-12-hem-length-comparison.png): keep the tall boots. The shorter skirt was tested to improve apparent height; no final option was selected.
- Ida was a separate study: [views](sheets/studies/Ida-views.png), [natural poses](sheets/studies/Ida-natural-poses.png), and [subtle expressions](sheets/studies/Ida-subtle-expressions.png). The garment and accessory breakdown worked, but the hairstyle and face felt generic. Ida is not an approved base for Sena or Lyra.

### Historical lessons

- Returning to generic fieldwear fixed parts of the outfit logic but lost the curved uniform silhouette. Formal pants and ankle boots could work together but clashed with the rest. Outfit 01 kept its point of view without that clash.
- The side/back bellows from versions 8–9 was rejected. It did not read as intended, and the face became too adult and realistic. The later image labeled “V7” was actually version 10.
- Study garment architecture (pieces, hierarchy, fastenings, and clearance) before adding decoration. Some references build interest into the silhouette; others concentrate detail on the surface.
- Hair can suggest a wing shape through the flow of its locks, but it must still read as hair. Subtle changes in gaze, lids, and lips can carry the expression.
- Start comparisons as neutral observations, then assess the techniques worth transferring using the approved visual direction as the benchmark. Transfer technique, not identity or costume.
- Muse responded better to one visual authority for soft illumination and illustrated volume than to hard “2D over 3D” contours and shadows. Start from the right sheet and request one local change at a time.
- The wind-meter sequence was rejected: the malfunction was not visible, and removing the meter from the stand in the last panel read as breaking it. It is not part of Sena's approved concept.

## Public bibliography

The following publicly available catalog entries and model-sheet collections were consulted during earlier design research. They are supplementary visual-study references, not canonical character assets, style mandates or permission to reproduce their designs. No original third-party artwork or models are included in the archive.
- [ECHOKEEPER](https://yoyogi-mori.booth.pm/items/4380164) · [TUNER](https://yoyogi-mori.booth.pm/items/4302538) · [A-Z:[S]](https://yoyogi-mori.booth.pm/items/6036556) · [Noaris](https://yoyogi-mori.booth.pm/items/6380413) · [Haysblanks](https://yoyogi-mori.booth.pm/items/6195966)
- [KAGURA](https://yoyogi-mori.booth.pm/items/7797764) · [NH-01](https://yoyogi-mori.booth.pm/items/5314574) · [kei](https://yoyogi-mori.booth.pm/items/2040716) · [CONTAINER](https://yoyogi-mori.booth.pm/items/5157084) · [Notia](https://yoyogi-mori.booth.pm/items/2040746) · [Shinonome](https://yoyogi-mori.booth.pm/items/5015395) · [Undone Kittens CHIBI](https://yoyogi-mori.booth.pm/items/4837683)
- [Mya](https://yoyogi-mori.booth.pm/items/4589718) · [Uru](https://yoyogi-mori.booth.pm/items/9048943) · [fille ange](https://yoyogi-mori.booth.pm/items/5643875) · [Kasuka](https://yoyogi-mori.booth.pm/items/3433144) · [Kurohebi](https://yoyogi-mori.booth.pm/items/3933938) · [CZR100](https://yoyogi-mori.booth.pm/items/8536202) · [KRONOS](https://yoyogi-mori.booth.pm/items/2032707) · [Shiratori](https://yoyogi-mori.booth.pm/items/2482022) · [Yuzuki](https://yoyogi-mori.booth.pm/items/8419420)
- [Oguri Cap model sheets in Cinderella Gray](https://setteidreams.net/settei/uma-musume-cinderella-gray/): composition and documentation reference for Sena's settei (expressions, body acting, and accessory callouts), not an identity or rendering reference.
