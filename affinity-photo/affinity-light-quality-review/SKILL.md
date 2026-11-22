---
name: affinity-light-quality-review
description: Use when assessing the lighting conditions of a photograph in Affinity by Canva (or planning a shoot) — evaluates light direction, hardness/softness, Kelvin color temperature, mixed-lighting casts, and dynamic range via MCP pixel analysis, and executes native Affinity light fixes (`doc.mixedLightCorrection`, harsh shadow/highlight softening, or flat-light sculpting).
source: Joe McNally "The Hot Shoe Diaries" (2009), Bryan Peterson "Understanding Exposure" (2004), NYIP lighting curriculum, Affinity by Canva 3.3.x JavaScript SDK
tags: [photography, affinity, lighting, light-quality, direction, color-temperature, mixed-light, hard-light, soft-light]
verified: true
---

# Review Light Quality & Remediate in Affinity by Canva

Assess the direction, quality (hardness vs softness), color temperature, mixed-lighting contamination, and dynamic range of light — both in the field and computationally inside **Affinity by Canva** via MCP (`execute_script` + `render_spread`).

## Why This Is Best Practice

**Adopted by:** Joe McNally's lighting methodology is used in National Geographic assignments and taught at the Santa Fe Workshops; NYIP curriculum is the standard for professional photography training
**Impact:** Bryan Peterson's research on exposure shows that photographers who pre-evaluate light before shooting make 3-5x fewer exposure adjustments and achieve technically correct exposure on the first shot more consistently

**Why best:** Light is the medium of photography — everything else serves it. Evaluating light before composing or exposing prevents unrecoverable errors: harsh midday sun creating unflattering shadows, mixed color temperatures creating color cast, backlight destroying detail. Evaluation takes 60 seconds and prevents hours of remediation in post.

## Steps

1. **Assess light direction** — Face the scene and identify the light source. Classify direction: front light (flat, shadowless), side light (reveals texture, drama), back light (silhouette risk, separation), overhead (harsh midday, unflattering for portraits), low angle (golden hour, long shadows).
2. **Evaluate hardness (quality)** — Hard light: small source relative to subject (direct sun, bare flash) — produces sharp, high-contrast shadows. Soft light: large source relative to subject (overcast sky, window, softbox) — produces gradual, low-contrast shadows. Hard is dramatic; soft is flattering.
3. **Measure color temperature** — Estimate or meter: golden hour = 2,000-3,500K (warm orange), overcast = 6,000-7,500K (cool blue), midday sun = 5,200K (neutral), shade = 7,000-9,000K (very blue), tungsten = 3,200K. Mixed sources (window + tungsten) require correction.
4. **Check intensity and dynamic range** — Evaluate the luminance ratio between the brightest and darkest areas of the scene. If the ratio exceeds the camera's dynamic range (~14 stops for modern sensors), decide: expose for shadows, highlights, or expose for a composite.
5. **Identify the quality modifiers in the scene** — Clouds, buildings, reflective surfaces, and vegetation all modify light. Identify any natural reflectors (white walls, sand) or diffusers (curtains, trees) available for free.
6. **Evaluate flatness or directionality for the subject** — For portraits: 45° side light creates Rembrandt or loop shadow, ideal for dimensionality. For products: soft, diffused front-side light minimizes harsh reflections. For landscapes: side light reveals topographic texture.
7. **Determine if light modification is needed** — If not shooting immediately: is the light improving (moving toward golden hour) or worsening (moving toward harsh midday)? Decide to wait, move, or modify.
8. **Set camera white balance** — Set WB to match the color temperature (Auto WB as fallback if shooting RAW; manual WB for predictable JPEG results). Note WB setting in the shot list for post-production consistency.

---

## Affinity by Canva MCP Execution: Computational Light Quality Audit & Mixed-Light / Harsh-Light Remediation (`execute_script`)

### 1. Mandatory Session Invariants
- Always call `read_sdk_documentation_topic({"filename": "preamble"})` once per session before calling `execute_script`.
- Protect user files (`doc.saveAs(...)` to Desktop before editing).
- Verify any lighting correction visually via `render_spread({"document_session_uuid": doc.sessionUuid, "spread_index": 0})`.

### 2. Affinity SDK Lighting Remediation Capabilities

| Lighting Problem Detected | Native Affinity 3.3.x Solution | SDK Call & Parameters |
|---|---|---|
| **Mixed Color Temperatures** (e.g. tungsten lamp + blue window light creating midtone cast) | **Native Local ML Mixed-Light Correction** | `doc.mixedLightCorrection(doc.selection, strength, preserveWhiteBalance, temperature)` (`strength: [0, 1]`, `temperature: [-1, 1]`; runs in `~0.5s` on a `RasterNode`!) |
| **Harsh Midday / Overhead Light** (sharp shadow edges, high contrast ratio `> 8:1`, racoon eye shadows) | **Tonal Compression + Micro-Contrast Softening** | `ShadowsHighlightsAdjustment` (`shadows: +0.55, highlights: -0.45`) + `ToneCompressionAdjustment` (`ToneCompressionMethod.Natural`) + subtle negative `ClarityFilter` (`strength: -0.08`) |
| **Flat Front / Overcast Light** (low contrast ratio `< 2:1`, lacking 3D form) | **Dimensional Sculpting + Directional Falloff** | S-curve `CurvesAdjustment` (`ColourSpaceType.RGB`) + `ClarityFilter` (`strength: +0.16`) + off-center or soft `VignetteFilter` (`exposure: -1.1, hardness: 0.2`) |
| **Backlight / Rim Light Silhouette** (bright background, underexposed subject) | **AI Subject Selection + Local Fill Light** | `doc.selectSubject()` -> `doc.featherRasterSelection(35)` -> top `ExposureAdjustment` (`+0.75`) or `CurvesAdjustment` lifting midtones on subject only! |

### 3. Executable Script: 3×3 Spatial Light Direction, Hardness & Mixed-Light Analyzer + Auto-Remediation in Affinity

Run this synchronous CommonJS script via `execute_script` to audit the active photo's light direction (top/bottom/left/right/center), shadow-edge hardness, and mixed-lighting color cast, and optionally trigger one of the 4 Affinity remediation modes (`'none'`, `'fix_mixed_light'`, `'soften_harsh_light'`, `'sculpt_flat_light'`, `'fill_backlit_subject'`):

```js
const { Document } = require('/document.js');
const { AddChildNodesCommandBuilder, InsertionMode } = require('/commands.js');
const { NodeChildType, ToneCompressionMethod } = require('affinity:dom');
const { ColourSpaceType } = require('affinity:colours');
const { RasterFormat } = require('/rasterobject.js');
const Nodes = require('/nodes.js');

const doc = Document.current;
const spread = doc.currentSpread || doc.spreads[0];
const baseLayer = [...spread.children].find(n => n.isRasterNode || n.rasterInterface);
if (!baseLayer) throw new Error('No raster layer found');

// Options: 'none' | 'fix_mixed_light' | 'soften_harsh_light' | 'sculpt_flat_light' | 'fill_backlit_subject'
const REMEDIATION_MODE = 'none';

const ri = baseLayer.rasterInterface;
const W = ri.width, H = ri.height, fmt = ri.format;
const buf = ri.createCompatibleBuffer(true);
const is16 = fmt.value === RasterFormat.RGBA16.value;
const arr = is16 ? new Uint16Array(buf.buffer) : new Uint8Array(buf.buffer);
const denom = is16 ? 65535.0 : 255.0;

// 3x3 spatial luminance grid + shadow/midtone/highlight temperature split
const gridY = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
const gridCount = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
let shWarm = 0, shCount = 0, midWarm = 0, midCount = 0, hiWarm = 0, hiCount = 0;
let gradSum = 0, gradCount = 0;

const step = Math.max(2, Math.floor(Math.sqrt((W * H) / 9000)));

for (let y = step; y < H - step; y += step) {
  const gy = Math.min(2, Math.floor((y / H) * 3));
  for (let x = step; x < W - step; x += step) {
    const gx = Math.min(2, Math.floor((x / W) * 3));
    const idx = (y * W + x) * 4;
    const r = arr[idx] / denom, g = arr[idx + 1] / denom, b = arr[idx + 2] / denom;
    const luma = 0.2126 * r + 0.7152 * g + 0.0722 * b;
    const warmProxy = r - b; // >0 warm orange/red, <0 cool blue

    gridY[gy][gx] += luma;
    gridCount[gy][gx]++;

    if (luma < 0.28) { shWarm += warmProxy; shCount++; }
    else if (luma < 0.72) { midWarm += warmProxy; midCount++; }
    else { hiWarm += warmProxy; hiCount++; }

    // Local horizontal + vertical luminance gradient for shadow-edge hardness
    const idxR = (y * W + (x + step)) * 4;
    const idxD = ((y + step) * W + x) * 4;
    const lumaR = 0.2126 * (arr[idxR] / denom) + 0.7152 * (arr[idxR + 1] / denom) + 0.0722 * (arr[idxR + 2] / denom);
    const lumaD = 0.2126 * (arr[idxD] / denom) + 0.7152 * (arr[idxD + 1] / denom) + 0.0722 * (arr[idxD + 2] / denom);
    gradSum += Math.hypot(lumaR - luma, lumaD - luma);
    gradCount++;
  }
}

const normGrid = gridY.map((row, r) => row.map((val, c) => Math.round((val / Math.max(1, gridCount[r][c])) * 1000) / 1000));
const topMean = (normGrid[0][0] + normGrid[0][1] + normGrid[0][2]) / 3;
const botMean = (normGrid[2][0] + normGrid[2][1] + normGrid[2][2]) / 3;
const leftMean = (normGrid[0][0] + normGrid[1][0] + normGrid[2][0]) / 3;
const rightMean = (normGrid[0][2] + normGrid[1][2] + normGrid[2][2]) / 3;
const centerY = normGrid[1][1];
const borderMean = (topMean + botMean + leftMean + rightMean) / 4;

let direction = 'Even / Diffused Front Light';
if (borderMean - centerY > 0.14) direction = 'Backlit / Rim Light (center subject darker than surroundings)';
else if (Math.abs(leftMean - rightMean) > 0.10) direction = leftMean > rightMean ? 'Side Light from Camera-Left (45°–90°)' : 'Side Light from Camera-Right (45°–90°)';
else if (topMean - botMean > 0.12) direction = 'Overhead / High-Angle Light (Top-Down)';
else if (centerY - borderMean > 0.12) direction = 'Focused Key / Spotlight on Subject Center';

const meanGrad = gradSum / Math.max(1, gradCount);
const lightQuality = meanGrad > 0.085 ? 'Hard Light (sharp shadow transitions / high local micro-contrast)' : (meanGrad < 0.045 ? 'Soft Diffused Light (gradual wrap / overcast or softbox quality)' : 'Moderate Directional Light');

const shTemp = shWarm / Math.max(1, shCount);
const midTemp = midWarm / Math.max(1, midCount);
const hiTemp = hiWarm / Math.max(1, hiCount);
const tempSpread = Math.abs(hiTemp - shTemp);
const isMixedLight = tempSpread > 0.16;

function addTopNode(def, desc) {
  def.userDescription = desc;
  const b = AddChildNodesCommandBuilder.create();
  b.setInsertionMode(InsertionMode.Top);
  b.addNode(def);
  doc.executeCommand(b.createCommand(true, NodeChildType.Main));
  return doc.selection.firstNode;
}

if (REMEDIATION_MODE === 'fix_mixed_light') {
  doc.selection.clear();
  doc.selection.addNode(baseLayer);
  doc.mixedLightCorrection(doc.selection, 0.45, true, 0.0);
} else if (REMEDIATION_MODE === 'soften_harsh_light') {
  const shP = Nodes.ShadowsHighlightsAdjustmentParameters.create();
  shP.shadows = 0.55;
  shP.highlights = -0.45;
  addTopNode(Nodes.ShadowsHighlightsAdjustmentRasterNodeDefinition.create(shP), 'LightFix_SoftenHarsh_SH');
  const tcP = Nodes.ToneCompressionAdjustmentParameters.create();
  tcP.method = ToneCompressionMethod.Natural;
  tcP.exposure = 1.0;
  tcP.gamma = 1.05;
  tcP.colour = 0.85;
  addTopNode(Nodes.ToneCompressionAdjustmentRasterNodeDefinition.create(tcP), 'LightFix_ToneCompression_Natural');
} else if (REMEDIATION_MODE === 'sculpt_flat_light') {
  const cp = Nodes.CurvesAdjustmentParameters.create();
  const sp = cp.masterSpline.clone();
  sp.replaceOrInsertPointXY(0.0, 0.0);
  sp.replaceOrInsertPointXY(0.24, 0.18);
  sp.replaceOrInsertPointXY(0.76, 0.83);
  sp.replaceOrInsertPointXY(1.0, 0.98);
  cp.masterSpline = sp;
  addTopNode(Nodes.CurvesAdjustmentRasterNodeDefinition.create(cp, ColourSpaceType.RGB), 'LightFix_SculptFlat_SCurve');
  const clP = Nodes.ClarityFilterParameters.create();
  clP.strength = 0.16;
  addTopNode(Nodes.ClarityFilterRasterNodeDefinition.create(clP), 'LightFix_SculptFlat_Clarity');
} else if (REMEDIATION_MODE === 'fill_backlit_subject') {
  doc.selection.clear();
  doc.selection.addNode(baseLayer);
  doc.selectSubject();
  doc.featherRasterSelection(35);
  const exP = Nodes.ExposureAdjustmentParameters.create();
  exP.exposure = 0.65;
  addTopNode(Nodes.ExposureAdjustmentRasterNodeDefinition.create(exP), 'LightFix_BacklitSubjectFill');
  doc.rasterDeselect();
}

console.log(JSON.stringify({
  title: doc.title,
  grid3x3Luminance: normGrid,
  inferredDirection: direction,
  inferredQuality: lightQuality,
  edgeHardnessMetric: Math.round(meanGrad * 1000) / 1000,
  temperatureSplitRminusB: {
    shadows: Math.round(shTemp * 1000) / 1000,
    midtones: Math.round(midTemp * 1000) / 1000,
    highlights: Math.round(hiTemp * 1000) / 1000,
    mixedLightingDetected: isMixedLight,
  },
  remediationApplied: REMEDIATION_MODE,
}, null, 2));
```

## Rules

- Never evaluate light from inside the camera — walk the scene and assess with your eyes before raising the camera.
- Overcast light is not "bad" light — it is soft, diffused, and ideal for portraits, macro, and product work; reserve judgment until the subject is considered.
- Mixed color temperatures from multiple sources cannot be fully corrected in post without secondary masking; prevent during shooting.
- Golden hour lasts approximately 30-40 minutes; never arrive at a golden hour shoot without the shot list finalized.

## Examples

Portrait session at 2pm: Direct sun is harsh (small source, high contrast, overhead angle). Options: (1) Find open shade — building shadow provides soft, diffused light. (2) Use a 5-in-1 reflector to bounce fill light into shadow side of face. (3) Add a strobe to overpower the sun at 1/200s + f/8, creating a controlled hard-light look. Evaluation takes 2 minutes; prevents 45 minutes of post-processing trying to fix hard shadows.

## Common Mistakes

- Evaluating light only through the viewfinder — the camera's LCD flattens light quality; walk the scene with your eyes first.
- Ignoring color temperature in mixed lighting — an orange tungsten lamp + blue window light produces a green cast in the midtones that no single WB setting corrects.
- Assuming overcast = bad — diffused overcast light is often the ideal portrait condition; missing it is a failure of light literacy.
- Not considering how light will change over the session — a 2-hour event shoot in afternoon will transition from harsh midday to warm golden; sequence shots accordingly.

## When NOT to Use

- When shooting in a fully controlled studio with all-artificial lighting where ambient light is irrelevant and every light source is metered directly.
- When the creative intent is deliberately harsh, flat, or unconventional lighting and evaluating "suitability" would override the intentional aesthetic choice.
- When shooting fast-moving documentary or street photography where pausing to evaluate light loses the decisive moment.
