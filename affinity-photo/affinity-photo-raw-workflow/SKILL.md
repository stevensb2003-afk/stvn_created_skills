---
name: affinity-photo-raw-workflow
description: Use when processing camera RAW image files (`.CR2`, `.CR3`, `.NEF`, `.ARW`, `.RAF`, `.DNG`) in Affinity by Canva — applying Jeff Schewe's systematic 7-step 16-bit RAW workflow (`DevelopNode` calibration, lens/CA correction, white balance, exposure/tone, Apple Silicon ML denoise, AI upscale, live color layers, and 16-bit `.af` + JPEG export) via the Affinity MCP server.
source: Schewe "The Digital Negative" 3rd ed. (2018); Evening "Adobe Photoshop Lightroom Classic" (2019); McNally "The Moment It Clicks" (2008); Affinity by Canva 3.3.x 16-bit RAW (`DevelopNode`) & CoreML SDK
tags: [photography, affinity, raw-processing, develop-node, coreml-denoise, editing, post-processing, exposure]
---

# Apply 16-bit RAW Processing Workflow (Affinity by Canva MCP Edition)

Apply a systematic 16-bit RAW file processing workflow — correcting calibration/lens profiles, white balance, exposure/tone, CoreML noise reduction, and detail in a consistent dependency-aware sequence — directly inside **Affinity by Canva** (`DevelopNode` -> 16-bit `RasterFormat.RGBA16` `RasterNode` -> Live Adjustment Layers) via MCP (`execute_script`).

## Why This Is Best Practice

**Why best:** RAW processing operations are not commutative — white balance, exposure, and color corrections interact, so applying them in a fixed, dependency-aware sequence (calibration → white balance → exposure/tone → color → detail) avoids rework and preserves the RAW file's full tonal range, unlike ad hoc or randomly ordered edits.
**Adopted by:** Jeff Schewe's "The Digital Negative" is the definitive technical reference for RAW processing, used by professional retouchers, photographers, and digital imaging technicians globally. Adobe Lightroom's Develop module and Phase One's Capture One are the two dominant professional RAW processing applications; both organizations publish workflow documentation consistent with the sequence described here.
**Impact:** RAW files contain significantly more tonal information than JPEG exports — typically 12–14 bits of per-channel information vs. 8 bits in JPEG. Processing RAW correctly recovers highlight and shadow detail that is irreversibly lost in JPEG. A photographer who captures RAW but processes it incorrectly (random edits, wrong sequence) discards much of the quality advantage of shooting RAW. The systematic workflow described here preserves and maximizes the RAW file's full tonal range.

## Steps

### 1. Set the foundation: calibration and lens corrections

Before any tonal or color adjustments, apply objective corrections:
- **Camera calibration profile:** choose the correct camera profile (Adobe Standard or the manufacturer's profile calibrated to your camera model); this is the color foundation — all subsequent corrections build on it
- **Lens profile corrections:** enable automatic lens distortion and vignette correction (Lightroom and Capture One have profiles for most lens/camera combinations); corrects barrel/pincushion distortion and lens vignetting automatically
- **Remove chromatic aberration:** enables correction of color fringing at high-contrast edges; apply globally in RAW processing

### 2. Set white balance for accurate or intended color

White balance correction comes early because all subsequent color adjustments depend on it:
- **As-shot:** the white balance the camera recorded; correct for most cameras with accurate AWB in consistent lighting
- **Custom setting:** set the Kelvin temperature or use the eyedropper tool on a neutral gray or white surface in the frame
- **Creative intent:** white balance can be used creatively — slightly warmer WB produces golden-hour feel; slightly cooler produces clean, modern feel

**Sequence importance:** white balance affects the mathematical underlying color data; adjusting white balance after color grading requires re-doing all color work. Set white balance first.

### 3. Adjust exposure and contrast

**Exposure slider:** global brightness adjustment; think of it as your primary exposure correction
- Move the Exposure slider until the histogram peaks sit within the tonal range without clipping

**Highlights and Shadows sliders (recovery):**
- Highlights: reduce to recover blown-out highlight detail (sky, specular reflections); recover up to 3–4 stops of overexposure in RAW vs. JPEG's ~1 stop
- Shadows: increase to open up blocked shadows; recovery capacity varies by camera sensor dynamic range

**Whites and Blacks sliders (clipping control):**
- Whites: hold Option/Alt while adjusting to see clipping overlay; set Whites to just below clipping (some white point definition is normal and desirable)
- Blacks: hold Option/Alt; set Blacks to begin clipping just slightly (a small amount of deep black anchors the tonal range)

**Histogram reading:** after Step 3, the histogram should show a full tonal range from near-black to near-white without significant clipping (unless the creative intent requires it).

### 4. Adjust tone curve for contrast and midtone control

After setting the overall exposure and clipping points, the tone curve refines contrast in the midtones:
- **S-curve:** slight S-shape (slight bump in the upper-midtones; slight dip in the lower-midtones) adds punch and contrast; the standard starting point for most images
- **Linear:** leave the tone curve linear and control contrast with the Contrast slider if the image is already well-exposed with good contrast
- **Per-channel curves:** adjust the Red, Green, and Blue curves individually for color grading effects (lower the blue channel in the shadows = warm shadow toning)

### 5. Adjust color saturation, vibrance, and hue

**Vibrance:** selectively increases saturation of less-saturated colors while protecting skin tones; preferred for portraits
**Saturation:** global saturation increase; can push skin tones toward oversaturation; use carefully
**HSL/Color panel:** adjust Hue, Saturation, and Luminance of individual color ranges (reds, oranges, yellows, greens, aquas, blues, purples, magentas):
- Reduce orange saturation slightly to reduce skin redness
- Reduce blue luminance to make sky darker and more dramatic
- Adjust green hue to shift grass toward yellow-green or blue-green depending on palette

### 6. Apply noise reduction and sharpening

**Noise reduction (Lightroom Detail panel / Capture One Noise Reduction):**
- **Luminance noise reduction:** smooth grainy texture in flat areas (sky, skin); set between 20–50 for ISO 3200–6400; higher ISO requires more NR
- **Color noise reduction:** default 25 in Lightroom handles most color noise; reduce if color detail is being lost
- **Balance:** noise reduction softens fine detail; use the minimum necessary to produce an acceptable result

**Output sharpening:**
- RAW files require sharpening (they are intentionally unsharpened to allow user control)
- **Amount:** 50–75 typical starting point; **Radius:** 0.8–1.0 (smaller = finer detail); **Detail:** 25–50; **Masking:** hold Option/Alt to see the masking overlay — increase masking to restrict sharpening to edges only (prevents amplifying noise in flat areas)

### 7. Export at the correct format and quality settings

RAW processing must be exported for sharing or printing:
- **For print or archive:** Layered 16-bit `.af` master (`doc.saveAs(...)`) or 16-bit TIFF (`TIFF (16-bit)`); full resolution
- **For web/screen:** JPEG via `FileExportOptions.createWithPresetName('JPEG (Best quality)')` (`sRGB` color space)

---

## Affinity by Canva MCP Execution: Complete 7-Step 16-bit RAW (`DevelopNode`) + CoreML Pipeline (`execute_script`)

### 1. Mandatory Session & Batch Invariants (Affinity 3.3.x)
1. **Orient first:** Call `read_sdk_documentation_topic({"filename": "preamble"})` once per session before calling `execute_script`.
2. **Batch Cap:** When processing heavy RAW + CoreML Denoise (`doc.rasterMLDenoise`) + Generative Upscale (`doc.generativeUpscale`), process **at most 3 RAW files per `execute_script` call** (~40–48s per warm photo; first cold NPU compile takes ~90s) and call `doc.close()` after saving/exporting each batch file.
3. **16-bit Format Matching:** RAW files open in Affinity as `RasterFormat.RGBA16` (`1`). If placing any PNG overlay onto a developed RAW document, load the bitmap with `const fmt = baseLayer.rasterInterface.format; Bitmap.loadFromFile(path, fmt)` and `Nodes.RasterNodeDefinition.create(fmt)`.
4. **Spread Resize after `generativeUpscale`:** `doc.generativeUpscale(2.0, doc.selection)` doubles `baseLayer.rasterInterface.width/height` in-place without resizing the spread — always call `doc.setSpreadSizeWithAnchor(spread, ri.width, ri.height, SpatialAnchor.TopLeft)` and `doc.applyTransform(Transform.createScale(ri.width / origW, ri.height / origH), doc.selection)`.

### 2. Mapping Jeff Schewe's 7 RAW Steps to Affinity `DevelopParameters` & Live Nodes

| Schewe RAW Step | Affinity `DevelopParameters` (`rawLayer.parameters`) | Post-Develop 16-bit Live Layer / ML Equivalent |
|---|---|---|
| **Step 1: Calibration, Lens & CA** | `p.profileEnabled = true;`<br>`p.lensCorrectionEnabled = true; p.lensProfileDistortion = true;`<br>`p.lensVignetteEnabled = true; p.lensVignetteUseProfile = true;`<br>`p.chromaticAberrationEnabled = true; p.chromaticAberrationUseProfile = true;`<br>`p.defringeEnabled = true;` | `DefringeFilterParameters` (`hue`, `radius`, `tolerance`, `edgeBrightnessThreshold`, `removeComplementary`) |
| **Step 2: White Balance** | `p.whiteBalanceEnabled = true; p.rawWhiteBalance = false;`<br>`p.whiteBalance = 0.08;` (`[-1, 1]`)<br>`p.tint = 0.02;` (`[-1, 1]`) | `doc.mixedLightCorrection(sel, 0.35, true, 0.0)` + `WhiteBalanceAdjustment` |
| **Step 3: Exposure, Shadows/Highlights, Blacks/Whites** | `p.exposureEnabled = true; p.exposure = 0.30;`<br>`p.blackpoint = 0.01; p.whitepoint = 0.0;`<br>`p.contrast = 1.06; p.clarity = 0.14; p.texture = 0.08;`<br>`p.shadowsHighlightsEnabled = true; p.shadowsIntensity = 0.35; p.highlightsIntensity = -0.25;` | `ExposureAdjustment`, `ShadowsHighlightsAdjustment`, `LevelsAdjustment` (`ColourSpaceType.RGB`) |
| **Step 4: Tone Curve** | `p.toneCurveEnabled = true; p.applyToneCurve = true;`<br>`p.toneCurveMethod = DevelopToneCurveMethod.Natural;` (or `Standard`, `Compressed`, `HighContrast`, `Log`) | `CurvesAdjustmentRasterNodeDefinition.create(curvesP, ColourSpaceType.RGB)` |
| **Step 5: Vibrance, Saturation & HSL** | `p.vibrance = 0.16; p.saturation = 0.0;`<br>`p.hslEnabled = true;` (`p.hsl`) | `VibranceAdjustment` + `HSLShiftAdjustment` (radians) |
| **Step 6: Noise Reduction & Output Sharpening** | `p.noiseReductionEnabled = true; p.noiseReductionLuminanceSigma = ...;`<br>`p.detailRefinementEnabled = true; p.detailRefinementMethod = DevelopDetailRefinementMethod.MultiBand;` | **Best Quality:** Commit `DevelopNode` via `doc.rasteriseObjects(doc.selection, false, true)` -> run Apple Silicon CoreML **`doc.rasterMLDenoise(doc.selection, 0.32, 0.55)`** -> add child **`UnsharpMaskFilter`** (`radius: 1.3, factor: 0.55, threshold: 0.04`)! |
| **Step 7: Archival `.af` + Delivery Export** | Commit via `DocumentCommand.createSetDevelopParameters(doc.selection, p)` | `doc.saveAs('.../out_af/photo.af')` + `doc.export('.../out_jpg/photo.jpg', FileExportOptions.createWithPresetName('JPEG (Best quality)'), FileExportArea.createForWholeDocument())` |

### 3. Complete Executable Script: 7-Step 16-bit RAW Develop + CoreML Denoise + Live Tone/Color Stack in Affinity

Run this synchronous CommonJS script via `execute_script` on an open RAW file (or adapt `Document.load(...)` for up to 3 RAW files on Desktop):

```js
const { Document, FileExportOptions, FileExportArea } = require('/document.js');
const { DocumentCommand, AddChildNodesCommandBuilder, InsertionMode } = require('/commands.js');
const { SpatialAnchor, NodeChildType, DevelopToneCurveMethod } = require('affinity:dom');
const { ColourSpaceType } = require('affinity:colours');
const { Transform } = require('/geometry.js');
const Nodes = require('/nodes.js');

const doc = Document.current;
const spread = doc.currentSpread || doc.spreads[0];
const deg = d => (d * Math.PI) / 180.0;
const RUN_UPSCALE_2X = false; // Set true to also run 2x AI generativeUpscale (~35s)

function addTopNode(def, desc) {
  def.userDescription = desc;
  const b = AddChildNodesCommandBuilder.create();
  b.setInsertionMode(InsertionMode.Top);
  b.addNode(def);
  doc.executeCommand(b.createCommand(true, NodeChildType.Main));
  return doc.selection.firstNode;
}

let topLayer = [...spread.children][0];

// Steps 1–3: If currently a 16-bit RAW DevelopNode, configure Calibration, Lens, CA, WB, Exposure & Shadows/Highlights
if (topLayer && topLayer.constructor.name === 'DevelopNode') {
  doc.selection.clear();
  doc.selection.addNode(topLayer);
  const p = topLayer.parameters;

  // Step 1: Calibration & Lens / Chromatic Aberration Corrections
  p.profileEnabled = true;
  p.lensCorrectionEnabled = true;
  p.lensProfileDistortion = true;
  p.lensVignetteEnabled = true;
  p.lensVignetteUseProfile = true;
  p.chromaticAberrationEnabled = true;
  p.chromaticAberrationUseProfile = true;

  // Step 2: White Balance Foundation
  p.whiteBalanceEnabled = true;
  p.rawWhiteBalance = false;
  p.whiteBalance = 0.06; // [-1..1] subtle warmth
  p.tint = 0.02;

  // Step 3: Exposure, Shadows/Highlights, Blackpoint, Clarity & Vibrance
  p.exposureEnabled = true;
  p.exposure = 0.25;
  p.blackpoint = 0.008;
  p.contrast = 1.06;
  p.clarity = 0.12;
  p.texture = 0.06;
  p.vibrance = 0.14;
  p.shadowsHighlightsEnabled = true;
  p.shadowsIntensity = 0.35;
  p.highlightsIntensity = -0.25;
  p.toneCurveEnabled = true;
  p.applyToneCurve = true;
  p.toneCurveMethod = DevelopToneCurveMethod.Natural;

  doc.executeCommand(DocumentCommand.createSetDevelopParameters(doc.selection, p));

  // Commit 16-bit DevelopNode to 16-bit RGBA16 RasterNode for CoreML & Live Adjustment Layers
  doc.rasteriseObjects(doc.selection, false, true);
  doc.selectAll();
  topLayer = [...spread.children][0];
  doc.setLayerDescription('00_Base_Developed_RAW16', doc.selection);
}

// Step 6A: Apple Silicon CoreML Noise Reduction & Mixed Light Polish on 16-bit RasterNode
doc.selection.clear();
doc.selection.addNode(topLayer);
doc.rasterMLDenoise(doc.selection, 0.30, 0.55);
doc.mixedLightCorrection(doc.selection, 0.25, true, 0.0);

if (RUN_UPSCALE_2X) {
  const origW = spread.getSpreadExtents().width;
  const origH = spread.getSpreadExtents().height;
  doc.generativeUpscale(2.0, doc.selection);
  const ri = topLayer.rasterInterface;
  if (ri.width > origW) {
    doc.setSpreadSizeWithAnchor(spread, ri.width, ri.height, SpatialAnchor.TopLeft);
    doc.selection.clear();
    doc.selection.addNode(topLayer);
    doc.applyTransform(Transform.createScale(ri.width / origW, ri.height / origH), doc.selection);
  }
}

// Step 4: Non-Destructive Live Tone Curve (ColourSpaceType.RGB mandatory)
const curvesP = Nodes.CurvesAdjustmentParameters.create();
const sp = curvesP.masterSpline.clone();
sp.replaceOrInsertPointXY(0.0, 0.0);
sp.replaceOrInsertPointXY(0.22, 0.18);
sp.replaceOrInsertPointXY(0.50, 0.51);
sp.replaceOrInsertPointXY(0.78, 0.83);
sp.replaceOrInsertPointXY(1.0, 0.97);
curvesP.masterSpline = sp;
addTopNode(Nodes.CurvesAdjustmentRasterNodeDefinition.create(curvesP, ColourSpaceType.RGB), '01_RAW_ToneCurve');

// Step 5: Non-Destructive Live HSL & Vibrance
const hslP = Nodes.HSLShiftAdjustmentParameters.create();
// Protect skin oranges (15°-45°) on Channel 0
hslP.setChannelColourRange(0, { rampUpBegin: deg(8), rampUpEnd: deg(18), rampDownBegin: deg(42), rampDownEnd: deg(55) });
hslP.setChannelParameters(0, { hueShift: deg(-4), saturationShift: -0.06, luminosityShift: 0.04 });
// Deepen sky Blues on Channel 4
hslP.setChannelParameters(4, { hueShift: 0.0, saturationShift: 0.08, luminosityShift: -0.08 });
addTopNode(Nodes.HSLShiftAdjustmentRasterNodeDefinition.create(hslP), '02_RAW_HSL');

// Step 6B: Child Output Sharpening (Unsharp Mask with edge threshold masking)
const usmP = Nodes.UnsharpMaskFilterParameters.create();
usmP.radius = 1.2;
usmP.factor = 0.55;
usmP.threshold = 0.04; // Threshold acts like Option/Alt Edge Masking to avoid sharpening flat sky/skin noise
const usmDef = Nodes.UnsharpMaskFilterRasterNodeDefinition.create(usmP);
usmDef.userDescription = '03_Output_Sharpening_USM';
doc.addNode(usmDef, topLayer, NodeChildType.Main);

console.log(JSON.stringify({
  sessionUuid: doc.sessionUuid,
  title: doc.title,
  format: topLayer.rasterInterface ? topLayer.rasterInterface.format.key : 'Unknown',
  layers: [...spread.children].map(n => ({ type: n.constructor.name, desc: n.description })),
}, null, 2));
```

## Common Mistakes

- **Processing in wrong order:** adjusting saturation before white balance, or sharpening before noise reduction — operations applied in the wrong order produce suboptimal results. Follow the sequence: calibration → white balance → exposure/tone → color → detail.
- **Relying on JPEG-output NR:** in-camera JPEG noise reduction is applied before RAW, permanently; RAW files retain full noise and can be processed more carefully with full control over the NR/detail trade-off.
- **Over-processing:** excessive clarity, heavy-handed tone mapping, over-saturated colors — the goal of RAW processing is to maximize the captured information, not to create visually extreme images.

## When NOT to Use

- JPEG-only cameras or smartphone RAW: processed JPEGs have already had all the RAW data discarded by the camera; JPEG processing in Lightroom has far less recovery range and produces different quality ceiling; the full RAW processing workflow with highlight/shadow recovery applies only to unprocessed RAW files.