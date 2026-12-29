# Reproduce the study

[Overview](../README.md) · [Input provenance and licenses](../INPUTS.md) · [Tests](../Verification/README.md)

The original [editable project](../Project/Lyra.psd2live) retains the actual mesh edits. Open it with [PSD2Live 4.1.4](https://github.com/tsunehimatoi/psd2live/releases/tag/v4.1.4). The [native model](../Cubism) is already compiled. The following steps are for inspecting the work under the [repository terms](../../../../../LICENSE.md).

The PowerShell examples use a fresh working directory outside the checkout. Set `$release` to the absolute path of the version folder before changing directory. Keep the outputs separate from the approved originals. Use an isolated Python 3.12 environment. The original run used Windows, Python 3.12.16 and the versions below.

## Preview with no compiler

The WebGL preview uses the PSD2Live model in [Viewer](../Viewer). The release omits the engine and its JavaScript bindings. The [helper](web.py) verifies two SHA-256 values against the pinned upstream [web target](https://github.com/tsunehimatoi/psd2live/tree/9970edfba04e050da5aabeff750353f5e82c123a/targets/web) and assembles the preview locally. No model upload is needed.

```powershell
git clone --depth 1 --branch v4.1.4 https://github.com/tsunehimatoi/psd2live.git psd2live
python -I "$release/Reproduction/web.py" psd2live
python "Preview/Start viewer.py"
```

The launcher binds only to loopback. Select **No motion clip**, disable **Auto motion**, and use **Parameters** for independent tests. Double-click a held slider to release it. Stop the server with Ctrl+C. The preview uses `Lyra.p2lrt`. For compiled Cubism behavior use the native test below.

## Rebuild the artwork and layout

Use the [pinned workflow](https://github.com/shino369/live2d-from-image/tree/257ec422a364940b49818238b90725b924375ba3). Its [setup guide](https://github.com/shino369/live2d-from-image/blob/257ec422a364940b49818238b90725b924375ba3/SKILL.md) covers Node, pnpm, uv, Chromium and headless PSD2Live. Only the local shared pipeline scripts are needed for this artwork route. The contact sheets and demo use locally installed Arial and Arial Bold.

```powershell
git clone https://github.com/shino369/live2d-from-image.git reference/live2d-from-image
git -C reference/live2d-from-image checkout --detach 257ec422a364940b49818238b90725b924375ba3
python -m pip install pillow==13.0.0 numpy==2.5.5 scipy==1.18.1 opencv-python-headless==5.1.0.95 aggdraw==1.5.0 psd-tools==1.27.0 attrs==26.1.0
python -I "$release/Reproduction/paint.py" artPublic
python -I reference/live2d-from-image/scripts/rig_tools.py register artPublic/parts.json regPublic
```

[paint.py](paint.py) contains the drawn paths, ownership masks, original-pixel reprojection and hidden paint. It saves the clipped PSD preview and verifies the reopened stack. Inspect `artPublic/source_and_rebuild.png`, `compare.png`, `construction.png` and `expose.png` in that directory before fitting. Compare the new registration with the [approved measurements](../Verification/results.json). The Python registration command runs the same script as `pnpm rig register`.

```powershell
python -I "$release/Reproduction/recipe.py" Public publicLayout
```

[recipe.py](recipe.py) combines the neutral registration with the complete irises, hidden mouth and eyelid components, high-resolution speech textures and Lyra-specific controls. The resulting 51 textures and four JSON files can be compared to [Project/Layout](../Project/Layout).

## Fit and export

Set `$app` to the extracted PSD2Live 4.1.4 application directory. It must contain the installed application files. The example uses the fresh layout. To skip art generation, set `$plan` to the absolute path of the supplied Project/Layout folder.

```powershell
$plan = (Resolve-Path publicLayout).Path
python -I -B -X utf8 "$release/Reproduction/build.py" run-p2l --layout "$plan/layout.json" --out "$PWD/rebuild" --name Lyra --p2l-dir "$app" --app-version 4.1.4 --post-rig "$plan/post_rig.json" --expressions "$plan/expressions.json" --extra-poses "$plan/extra_poses.json" --face-rect '305,115,340,330'
python -I reference/live2d-from-image/scripts/live2d_pipeline.py validate-moc3 "$PWD/rebuild/export_moc3" --json
```

[build.py](build.py) uses the workflow's headless client and modern-standard preset. Before rig generation it sets mesh coverage on the wings and tongue. It adjusts the WebGL model filename to match the project. Review the export reports, the voice mappings in the VTube Studio folder and the final renders. A fresh project includes new editor history.

## Replay the native checks and demo

Obtain a compatible Cubism playback environment separately, subject to its own license. The test machine used live2d-py 1.1.1 with Cubism SDK 5-r.5, OpenGL, pygame-ce 2.5.9, PyOpenGL 4.0.0, NumPy and Pillow. The demo also requires FFmpeg with libx264 on the command path. No SDK, application, font files, encoder or runtime binaries are bundled.

```powershell
python -I "$release/Reproduction/native.py" poses
python -I "$release/Reproduction/native.py" motion
python -I "$release/Reproduction/native.py" demo
```

[native.py](native.py) loads the released .moc3 via its model JSON. Each command uses a fresh process and a new output directory. Compare the images, sampled parameters and decoded video against [Verification](../Verification/README.md). The scripts regenerate timing and motion traces locally. Raw session logs are excluded.

The additional web tests used the workflow's `scripts/verify_web.mjs`, the `e2e/capture.e2e.mjs` yaw sweep and `pnpm rig audit`. For the capture probe, stage the verified JS and WASM locally and name a copy of the .p2lrt file `layout.p2lrt`. The [results](../Verification/results.json) identify each mesh and driver. Compare all 240 samples per mesh, including turns back through neutral.

## Integrity

[SHA256SUMS.txt](../SHA256SUMS.txt) covers every other file in this version folder. Verify against a checkout that preserves original bytes. From inside the version folder run `sha256sum -c SHA256SUMS.txt` with GNU coreutils, or use the following PowerShell check.

```powershell
Get-Content -LiteralPath SHA256SUMS.txt | ForEach-Object {
    $digest, $file = $_ -split '  ', 2
    if ((Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -ne $digest) {
        throw "Hash mismatch for $file"
    }
}
```

[Workflow notice](../Notices/live2d-from-image.txt) · [PSD2Live web notice](../Notices/PSD2Live-Web.txt) · [Scope of rights](../../../../../LICENSE.md)
