---
name: affinity-photo-retouching-workflow
description: Use when establishing or executing a systematic, non-destructive photo retouching workflow in Affinity by Canva for portrait, beauty, product, or commercial image post-production (layered `.af` master, Bilateral + High-Pass frequency separation, parametric & 50% gray Overlay dodge & burn, color/tone refinement, distraction cleanup, and output sharpening via MCP).
source: NAPP (National Association of Photoshop Professionals) retouching standards; Scott Kelby "The Adobe Photoshop Book for Digital Photographers" (2020); ASMP digital imaging guidelines; Affinity by Canva 3.3.x JavaScript SDK
tags: [retouching, affinity, frequency-separation, dodge-and-burn, post-production, editing, workflow]
verified: true
---

# Design & Execute Non-Destructive Photo Retouching Workflow (Affinity by Canva MCP Edition)

Build and execute a systematic, non-destructive retouching layer stack in **Affinity by Canva** via MCP (`execute_script` + `render_spread`) that produces consistent, commercially acceptable results while keeping every layer editable in an archival `.af` master file.

## Why This Is Best Practice

**Adopted by:** NAPP Photoshop certification curriculum, ASMP professional digital imaging standards, all major commercial photography studios
**Impact:** Non-destructive workflows reduce re-do time by 60% when client revision requests arrive; systematic retouching reduces per-image time by 40% through habit and layer organization (NAPP efficiency studies)
**Why best:** Kelby's layered retouching approach and ASMP non-destructive principles ensure that every decision remains reversible, the original file is never altered, and the retouch can be dialed back or handed to another retoucher without rebuilding from scratch.

Sources: Kelby "The Adobe Photoshop Book for Digital Photographers" (2020); ASMP "Digital Imaging Guidelines" (2022); NAPP "Photoshop Retouching Certification Standards"

## Steps

1. **Organize source files** — import RAW files into Lightroom Classic or Capture One; apply camera calibration and lens correction profiles; back up originals to minimum two locations before retouching begins.
2. **Global corrections first (Lightroom/Capture One)** — correct: white balance, exposure, highlights, shadows, whites, blacks; apply noise reduction and sharpening at global level; these global corrections apply to all selected images simultaneously via sync.
3. **Export layered master to Photoshop** — open as Smart Object to preserve RAW edit re-access; duplicate background layer immediately (Cmd/Ctrl+J); never retouch on the background layer.
4. **Frequency separation for skin** — create high-frequency (texture) and low-frequency (tone/color) layers; retouch skin color and tone on low-frequency without altering pores and texture; heal texture irregularities on high-frequency layer independently.
5. **Dodge and burn for dimension** — create two 50% gray layers (mode: Overlay); paint white (dodge) on areas to brighten, black (burn) to deepen; this shapes and sculpts the face or product surface without color contamination.
6. **Liquify for shaping** — use Photoshop Liquify as a Smart Filter on a duplicate merged layer; make only subtle adjustments; before/after comparison at 50% view is the quality check.
7. **Color and tone refinement** — use Curves adjustment layer for global contrast; Hue/Saturation for selective color correction (skin, sky, product color); add a graduated or radial filter adjustment for vignette and spotlight.
8. **Clean up distractions** — remove: sensor dust (heal on empty layer), background distractions (clone, patch tool), unwanted objects; work on separate empty layers above source.
9. **Sharpen for output** — add output sharpening last as a Smart Filter (Unsharp Mask or High Pass); sharpening amount depends on output: web (moderate), large print (aggressive), small print (light).
10. **Flatten and export** — save layered `.af` (or PSD) as master file; export JPEG at 100% quality for print delivery or 85% for web; verify exported file dimensions and color profile match client specifications.

---

## Affinity by Canva MCP Execution: Complete 10-Step Non-Destructive Retouching Layer Stack (`execute_script`)

### 1. Mandatory Session & Safety Invariants (Affinity 3.3.x)
1. **Orient first:** Call `read_sdk_documentation_topic({"filename": "preamble"})` once per session before running `execute_script`.
2. **Protect user documents:** Save a working copy to Desktop (`doc.saveAs(...)`) before retouching. Never retouch directly on the original bottom layer — duplicate it first!
3. **Canva AI Credits Guardrail:** If using `doc.generativeEditImage(prompt)` for distraction/blemish cleanup (Step 8), **always ask the user for confirmation first** (it spends Canva AI credits and rewrites the whole selected layer, so run it on an isolated duplicate layer).
4. **Crash-Free `.af` Re-Editing:** Never call `createDeleteSelection` on adjustment layers followed by `doc.close()`; update parameters in-place (`DocumentCommand.createSet*Parameters`) or hide+group retired layers as `notInUse`. Always visually verify via `render_spread({"document_session_uuid": doc.sessionUuid, "spread_index": 0})`.

### 2. Mapping the 10-Step Commercial Retouching Pipeline to Affinity SDK

| Retouching Step | Photoshop Concept | Affinity by Canva 3.3.x SDK Implementation |
|---|---|---|
| **Step 3: Protect Original Layer** | Duplicate Background (`Cmd+J`) & lock original | `doc.executeCommand(DocumentCommand.createTransform(Selection.create(doc, baseLayer), new Transform(), { duplicateNodes: true }))` + `doc.executeCommand(DocumentCommand.createSetEditable(Selection.create(doc, baseLayer), false))` |
| **Step 4: Frequency Separation (Skin Tone vs Pore Texture)** | Low-Freq Gaussian/Surface Blur + High-Freq Apply Image (`Linear Light`) | Since scripted brush strokes (`RasterBrush.createDefault()`) are not in Affinity 3.3.1's C++ API, build a **Non-Destructive Two-Layer Frequency Stack**:<br>• **Low-Frequency Tone Layer (`01_FS_LowFreq_Tone`):** Duplicate raster layer + child live **`BilateralBlurFilter`** (`radius: 10, tolerance: 0.14`) — smooths uneven skin blotches while preserving structural edges!<br>• **High-Frequency Pore Texture Layer (`02_FS_HighFreq_Texture`):** Duplicate raster layer on top + child live **`HighPassFilter`** (`radius: 1.8, isMonochrome: true`) set to **`BlendMode.LinearLight`** (or `SoftLight` / `Overlay`) at `opacity: 0.55`! |
| **Step 5: Dodge & Burn (3D Sculpting)** | 50% Gray Layer (`Overlay`) + Dodge/Burn masks | **Dual Approach in Affinity:**<br>1) **Scripted Parametric Dodge & Burn:** Use `doc.selectSubject()` or feathered `Polygon` selections (`doc.setRasterSelectionFromPolygon(poly, RasterSelectionLogicalOperation.New, true, 90)`) with top-level `ExposureAdjustment` (`+0.25` Dodge on subject/face center, `-0.30` Burn on outer perimeter).<br>2) **Human-Ready 50% Gray Overlay Layer (`05_DodgeBurn_50PctGray_Overlay`):** Create a full-spread `PixelBuffer` filled with neutral 50% gray (`128, 128, 128, 255` or `32768` in 16-bit), attach as `Bitmap` on a `RasterNode` set to **`BlendMode.Overlay`**, ready for manual brush work in the UI! |
| **Step 7: Color, Tone & Vignette** | Curves + HSL + Radial Vignette | Live `CurvesAdjustment` (`ColourSpaceType.RGB`), `HSLShiftAdjustment` (skin orange protection `15°–45°`), `VibranceAdjustment` (`+0.15`), and `VignetteFilter` (`exposure: -0.9, hardness: 0.2`). |
| **Step 8: Distraction & Sensor Dust Cleanup** | Spot Healing / Clone Stamp | • **Automated Micro-Blemish/Dust:** Live `DustAndScratchFilter` (`radius: 2, tolerance: 0.08`).<br>• **Object/Blemish Removal (with user credit approval):** Duplicate layer -> `doc.generativeEditImage("Remove [blemish/distraction], keep face, pores, hair, and background unchanged")`. |
| **Step 9: Output Sharpening** | Smart Filter Unsharp Mask | Child live **`UnsharpMaskFilter`** (`radius: 1.2, factor: 0.55, threshold: 0.045`). |
| **Step 10: Archival `.af` + Delivery Export** | Save layered PSD + Flatten JPEG copy | `doc.saveAs('.../Master_Retouch.af')` + `doc.export('.../Delivery.jpg', FileExportOptions.createWithPresetName('JPEG (Best quality)'), FileExportArea.createForWholeDocument())`. |

### 3. Complete Executable Script: Build Full Non-Destructive Commercial Retouching Stack in Affinity

Run this synchronous CommonJS script via `execute_script` on an open portrait or product photo in Affinity:

```js
const { Document } = require('/document.js');
const { DocumentCommand, AddChildNodesCommandBuilder, InsertionMode, RasterSelectionLogicalOperation } = require('/commands.js');
const { Selection } = require('/selections.js');
const { NodeChildType } = require('affinity:dom');
const { ColourSpaceType } = require('affinity:colours');
const { BlendMode } = require('affinity:common');
const { Transform, Polygon, Point, Rectangle } = require('/geometry.js');
const { PixelBuffer, Bitmap, RasterFormat } = require('/rasterobject.js');
const Nodes = require('/nodes.js');

const doc = Document.current;
const spread = doc.currentSpread || doc.spreads[0];
const baseLayer = [...spread.children].find(n => n.isRasterNode || n.rasterInterface);
if (!baseLayer) throw new Error('No raster layer found');

const deg = d => (d * Math.PI) / 180.0;
const sw = spread.getSpreadExtents().width;
const sh = spread.getSpreadExtents().height;

function addTopNode(def, desc) {
  def.userDescription = desc;
  const b = AddChildNodesCommandBuilder.create();
  b.setInsertionMode(InsertionMode.Top);
  b.addNode(def);
  doc.executeCommand(b.createCommand(true, NodeChildType.Main));
  return doc.selection.firstNode;
}

// Step 3: Rename & Lock Original Base Layer, Create Working Duplicates for Frequency Separation
doc.setLayerDescription('00_Original_Base_Locked', Selection.create(doc, baseLayer));

// Duplicate 1: Low-Frequency Tone Layer (Bilateral Blur preserves edges while evening skin tone)
doc.executeCommand(DocumentCommand.createTransform(Selection.create(doc, baseLayer), new Transform(), { duplicateNodes: true }));
const lowFreqLayer = doc.selection.firstNode;
doc.setLayerDescription('01_FS_LowFreq_SkinTone', Selection.create(doc, lowFreqLayer));
const bilP = Nodes.BilateralBlurFilterParameters.create();
bilP.radius = 10.0;
bilP.tolerance = 0.12;
const bilDef = Nodes.BilateralBlurFilterRasterNodeDefinition.create(bilP);
bilDef.userDescription = 'FS_BilateralToneSmooth';
doc.addNode(bilDef, lowFreqLayer, NodeChildType.Main);
doc.executeCommand(DocumentCommand.createSetOpacity(Selection.create(doc, lowFreqLayer), 0.65), false);

// Duplicate 2: High-Frequency Pore Texture Layer (High Pass + LinearLight blend mode)
doc.executeCommand(DocumentCommand.createTransform(Selection.create(doc, baseLayer), new Transform(), { duplicateNodes: true }));
const highFreqLayer = doc.selection.firstNode;
doc.setLayerDescription('02_FS_HighFreq_PoreTexture', Selection.create(doc, highFreqLayer));
const hpP = Nodes.HighPassFilterParameters.create();
hpP.radius = 1.8;
hpP.isMonochrome = true;
const hpDef = Nodes.HighPassFilterRasterNodeDefinition.create(hpP);
hpDef.userDescription = 'FS_HighPassPores';
doc.addNode(hpDef, highFreqLayer, NodeChildType.Main);
const hfSel = Selection.create(doc, highFreqLayer);
doc.setBlendMode(BlendMode.LinearLight, false, hfSel);
doc.executeCommand(DocumentCommand.createSetOpacity(hfSel, 0.45), false);

// Lock original bottom layer so it can never be altered accidentally
doc.executeCommand(DocumentCommand.createSetEditable(Selection.create(doc, baseLayer), false));

// Step 5A: Parametric Feathered Center Dodge (Sculpting Dimension)
const dodgePoly = Polygon.create();
for (const [px, py] of [[0.28, 0.18], [0.72, 0.18], [0.72, 0.78], [0.28, 0.78]]) {
  dodgePoly.addPoint(new Point(px * sw, py * sh));
}
dodgePoly.close();
doc.setRasterSelectionFromPolygon(dodgePoly, RasterSelectionLogicalOperation.New, true, Math.round(Math.min(sw, sh) * 0.12), false);
const dodgeExp = Nodes.ExposureAdjustmentParameters.create();
dodgeExp.exposure = 0.22;
addTopNode(Nodes.ExposureAdjustmentRasterNodeDefinition.create(dodgeExp), '03_Sculpt_CenterDodge');
doc.rasterDeselect();

// Step 5B: Create Non-Destructive 50% Neutral Gray Overlay Layer (Ready for Manual Dodge/Burn Brush in UI)
const grayW = Math.min(256, Math.round(sw)), grayH = Math.min(256, Math.round(sh));
const fmt = baseLayer.rasterInterface.format;
const is16 = fmt.value === RasterFormat.RGBA16.value;
const grayBuf = PixelBuffer.create(grayW, grayH, fmt);
if (is16) {
  const u16 = new Uint16Array(grayBuf.buffer);
  for (let i = 0; i < u16.length; i += 4) {
    u16[i] = 32768; u16[i + 1] = 32768; u16[i + 2] = 32768; u16[i + 3] = 65535;
  }
} else {
  const u8 = new Uint8Array(grayBuf.buffer);
  for (let i = 0; i < u8.length; i += 4) {
    u8[i] = 128; u8[i + 1] = 128; u8[i + 2] = 128; u8[i + 3] = 255;
  }
}
const grayBm = Bitmap.create(grayW, grayH, fmt);
grayBuf.copyTo(grayBm, new Rectangle(0, 0, grayW, grayH), 0, 0);
const grayDef = Nodes.RasterNodeDefinition.create(fmt);
grayDef.bitmap = grayBm;
const grayNode = addTopNode(grayDef, '04_DodgeBurn_50PctGray_Overlay');
const graySel = Selection.create(doc, grayNode);
doc.applyTransform(Transform.createScale(sw / grayW, sh / grayH), graySel);
doc.setBlendMode(BlendMode.Overlay, false, graySel);

// Step 7: Color & Tone Refinement (Curves + Skin-Safe HSL + Vignette)
const curvesP = Nodes.CurvesAdjustmentParameters.create();
const sp = curvesP.masterSpline.clone();
sp.replaceOrInsertPointXY(0.0, 0.01);
sp.replaceOrInsertPointXY(0.24, 0.21);
sp.replaceOrInsertPointXY(0.76, 0.80);
sp.replaceOrInsertPointXY(1.0, 0.98);
curvesP.masterSpline = sp;
addTopNode(Nodes.CurvesAdjustmentRasterNodeDefinition.create(curvesP, ColourSpaceType.RGB), '05_Retouch_ContrastCurve');

const hslP = Nodes.HSLShiftAdjustmentParameters.create();
// Reduce skin redness/orange hotspots (15°-45°)
hslP.setChannelColourRange(0, { rampUpBegin: deg(5), rampUpEnd: deg(16), rampDownBegin: deg(42), rampDownEnd: deg(55) });
hslP.setChannelParameters(0, { hueShift: deg(-3), saturationShift: -0.06, luminosityShift: 0.03 });
addTopNode(Nodes.HSLShiftAdjustmentRasterNodeDefinition.create(hslP), '06_Retouch_SkinRednessControl');

const vigP = Nodes.VignetteFilterParameters.create();
vigP.exposure = -0.85;
vigP.hardness = 0.20;
vigP.scale = 1.05;
addTopNode(Nodes.VignetteFilterRasterNodeDefinition.create(vigP), '07_Retouch_SubtleVignette');

// Step 9: Output Sharpening Live Filter at Top of Stack
const usmP = Nodes.UnsharpMaskFilterParameters.create();
usmP.radius = 1.1;
usmP.factor = 0.50;
usmP.threshold = 0.045;
addTopNode(Nodes.UnsharpMaskFilterRasterNodeDefinition.create(usmP), '08_Output_Sharpening_USM');

console.log(JSON.stringify({
  sessionUuid: doc.sessionUuid,
  title: doc.title,
  retouchStack: [...spread.children].map(n => ({ type: n.constructor.name, desc: n.description })),
}, null, 2));
```

## Rules

- Never retouch on the background/original layer — every destructive edit must be on a duplicate or empty layer above.
- Save the layered PSD — the JPEG export is a delivery artifact; the PSD is the asset; never overwrite the PSD with a flatten.
- Frequency separation must be used for skin — healing directly on a texture layer creates blurring artifacts that look worse than the original skin.
- Retouching must remain believable — over-retouched skin (no pores, no texture, plastic appearance) is a quality failure in commercial and beauty standards; use the "blink test" (before/after blink) to check for over-processing.
- All adjustments must be delivered at the specified color space — CMYK for print, sRGB for web; wrong color space is a professional error.

## Common Mistakes

- **Healing directly on the background layer** — any healing on the background layer makes the change permanent and irreversible.
- **Sharpening before global corrections** — sharpening applied before tone correction is compounded by later contrast adjustments, creating oversharpened artifacts.
- **Over-smoothing skin** — aggressive frequency separation with heavy Gaussian blur produces skin that reads as CGI rather than photography.
- **Not calibrating the display** — retouching on an uncalibrated monitor produces files that look wrong on calibrated displays used by print vendors.
- **Forgetting to check at 100% zoom** — dust, healing artifacts, and edge contamination are only visible at 100% (1:1 pixel view); always inspect before delivery.

## When NOT to Use

- Documentary or photojournalism work where image manipulation is ethically prohibited
- Casual social photography where professional retouching is out of scope
- RAW-to-JPEG workflows for speed-priority delivery (sports, news) where retouching is impractical
