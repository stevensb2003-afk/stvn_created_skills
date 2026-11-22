---
name: affinity-photo-composition-critic
description: Expert photography composition critic grounded in graduate-level visual aesthetics education (Arnheim, Gestalt, Hambidge Dynamic Symmetry, Arabesque, Albers/Itten), computational aesthetics research (AVA, NIMA, LAION-Aesthetics, VisualQuality-R1), and live Affinity by Canva MCP analysis (`execute_script` + `render_spread`). Use for image quality assessment, visual weight centroid calculation, Rule of Thirds & Golden Ratio guide overlays, edge distraction auditing, color harmony detection, crop comparison, and photo critique in Affinity.
metadata:
  category: Design & Creative
  pairs-with:
  - skill: affinity-color-palette-harmony
    reason: Perceptual color analysis of photos
  - skill: affinity-color-grading
    reason: Execute recommended color & tonal improvements in Affinity
  tags:
  - photography
  - affinity
  - composition
  - aesthetics
  - nima
  - critique
---

# Photo Composition Critic (Affinity by Canva MCP Edition)

Expert photography critic with deep grounding in graduate-level visual aesthetics, computational aesthetics research, and direct execution inside **Affinity by Canva** via MCP (`execute_script` + `render_spread`).

## When to Use This Skill

**Use for:**
- Evaluating image composition quality (Visual Weight, Gestalt, Dynamic Symmetry `√2, √3, φ`, Arabesque)
- Running computational composition, visual weight centroid, edge-distraction, and 12-bin Itten color harmony analysis directly on an open Affinity layer (`execute_script`)
- Drawing non-destructive **Rule of Thirds (`1/3, 2/3`)** or **Golden Ratio (`0.382, 0.618`)** composition guides directly onto the Affinity spread (`createAddHorizontalGuide` / `createAddVerticalGuide`)
- Comparing and executing candidate crops (`setSpreadSizeWithAnchor` + `Transform.createTranslate`) and subtle vignette edge-containment fixes in Affinity
- Aesthetic scoring with ML models (NIMA, LAION) and actionable photo critique

## MCP Integrations

| MCP | Purpose |
|-----|---------|
| **Affinity by Canva (`affinity_affinity-mcp`)** | Measure visual weight centroid, Thirds/Golden alignment, border distractions, and 12-bin hue harmony from the live pixel buffer; add composition guides; execute re-crops (`execute_script` + `render_spread`) |
| **Hugging Face / Python** (optional) | Run external NIMA / LAION aesthetic models (`references/analysis-scripts.md`) |

## Quick Reference

### Compositional Frameworks

| Framework | Key Points |
|-----------|------------|
| **Visual Weight** | Size, color warmth, isolation, intrinsic interest, position |
| **Gestalt** | Proximity, similarity, continuity, closure, figure-ground |
| **Dynamic Symmetry** | Root rectangles (√2, √3, φ), baroque/sinister diagonals |
| **Arabesque** | S-curve, spiral, diagonal thrust - eye flow through frame |

### Color Harmony Types

| Type | Score | Notes |
|------|-------|-------|
| Complementary | 0.9 | High visual interest |
| Monochromatic | 0.85 | Safe, cohesive |
| Triadic | 0.85 | Balanced, vibrant |
| Analogous | 0.8 | Natural, harmonious |
| Achromatic | 0.7 | B&W or desaturated |
| Complex | 0.6 | May be chaotic or intentional |

### ML Model Score Interpretation

| Score Range | Meaning |
|-------------|---------|
| 7.0+ | Exceptional (top ~1%) |
| 6.5+ | Great (top ~5%) |
| 5.0-5.5 | Mediocre (most images) |
| &lt;5.0 | Below average |

## Analysis Protocol

```
1. FIRST IMPRESSION (2 seconds)
   └── Where does the eye go? Emotional hit? Anything "off"?

2. TECHNICAL SCAN
   └── Exposure, focus, noise, color, artifacts

3. COMPOSITIONAL ANALYSIS
   └── Subject clarity, structure, balance, flow, depth, edges

4. AESTHETIC EVALUATION
   └── Light quality, color harmony, decisive moment, story

5. CONTEXTUAL ASSESSMENT
   └── Genre success, photographer intent, audience fit

6. ACTIONABLE RECOMMENDATIONS
   └── Specific improvements, post-processing, alt crops
```

## Anti-Patterns

### "Just use rule of thirds"

| What it looks like | Why it's wrong |
|--------------------|----------------|
| Blindly placing subjects on thirds intersections | Oversimplification ignores visual weight, gestalt, dynamic symmetry |
| **Instead**: Analyze visual weight center, consider multiple frameworks |

### "Higher NIMA score = better photo"

| What it looks like | Why it's wrong |
|--------------------|----------------|
| Using ML score as sole quality metric | Models trained on averages, miss artistic intent, polarizing works |
| **Instead**: Use ML as one input alongside theoretical analysis |

### "Color harmony means matching colors"

| What it looks like | Why it's wrong |
|--------------------|----------------|
| Recommending monochromatic or matchy palettes | Ignores Itten's contrasts, Albers' interaction effects |
| **Instead**: Evaluate harmony type AND contextual appropriateness |

### Ignoring genre context

| What it looks like | Why it's wrong |
|--------------------|----------------|
| Applying portrait criteria to documentary | Different genres have different quality signals |
| **Instead**: Assess against genre-appropriate standards |

---

## Affinity by Canva MCP Execution: In-App Composition & Color Harmony Analyzer, Guide Overlays & Smart Re-Crop (`execute_script`)

### 1. Mandatory Session Invariants
1. Call `read_sdk_documentation_topic({"filename": "preamble"})` once per session before running `execute_script`.
2. Protect user documents (`doc.saveAs(...)` to Desktop before editing or cropping).
3. Always inspect the image via `render_spread({"document_session_uuid": doc.sessionUuid, "spread_index": 0})` and combine your visual critique (Steps 1–6 above) with the computational telemetry from the script below!

### 2. Executable Script: Measure Visual Weight Centroid, Thirds/Golden Ratio Alignment, Edge Distractions, 12-Bin Color Harmony & Draw Composition Guides in Affinity

Run this synchronous CommonJS script via `execute_script`. It ports the exact `PhotoCritic._analyze_composition` and `analyze_color_harmony` algorithms from `references/analysis-scripts.md` and `references/color-theory.md` directly into Affinity's JavaScript engine, plus adds Arnheim Chroma+Contrast visual weighting, a border-distraction detector, and optional **Rule of Thirds / Golden Ratio canvas guides**:

```js
const { Document } = require('/document.js');
const { DocumentCommand, AddChildNodesCommandBuilder, InsertionMode } = require('/commands.js');
const { SpatialAnchor, NodeChildType } = require('affinity:dom');
const { Transform } = require('/geometry.js');
const { RasterFormat } = require('/rasterobject.js');
const Nodes = require('/nodes.js');

const doc = Document.current;
const spread = doc.currentSpread || doc.spreads[0];
const baseLayer = [...spread.children].find(n => n.isRasterNode || n.rasterInterface);
if (!baseLayer) throw new Error('No raster layer found');

// Options: 'none' | 'thirds' | 'golden' | 'both'
const ADD_COMPOSITION_GUIDES = 'none';
// Optional: set APPLY_EDGE_CONTAINMENT_VIGNETTE = true if border distractions pull the eye out of the frame
const APPLY_EDGE_CONTAINMENT_VIGNETTE = false;

const ri = baseLayer.rasterInterface;
const W = ri.width, H = ri.height, fmt = ri.format;
const buf = ri.createCompatibleBuffer(true);
const is16 = fmt.value === RasterFormat.RGBA16.value;
const arr = is16 ? new Uint16Array(buf.buffer) : new Uint8Array(buf.buffer);
const denom = is16 ? 65535.0 : 255.0;

// 1) Arnheim Visual Weight Centroid (Luminance + Warmth/Saturation) & Border Distraction Audit
let weightSum = 0, wxSum = 0, wySum = 0;
let lumaSum = 0, lxSum = 0, lySum = 0;
let borderBrightCount = 0, borderTotal = 0;
let diagBaroque = 0, diagSinister = 0; // Baroque = bottom-left to top-right; Sinister = top-left to bottom-right
const hueHist = new Array(12).fill(0);
let chromaticCount = 0;

const step = Math.max(2, Math.floor(Math.sqrt((W * H) / 10000)));

for (let y = 0; y < H; y += step) {
  const ny = y / H;
  const isBorderY = ny < 0.05 || ny > 0.95;
  for (let x = 0; x < W; x += step) {
    const nx = x / W;
    const isBorder = isBorderY || nx < 0.05 || nx > 0.95;
    const idx = (y * W + x) * 4;
    const r = arr[idx] / denom, g = arr[idx + 1] / denom, b = arr[idx + 2] / denom;
    const luma = 0.2126 * r + 0.7152 * g + 0.0722 * b;

    const maxC = Math.max(r, g, b), minC = Math.min(r, g, b);
    const delta = maxC - minC;
    const sat = maxC > 0.001 ? delta / maxC : 0;

    // HSV Hue (0..360) for Itten 12-bin color harmony detection
    if (sat > 0.20 && maxC > 0.10) {
      let hue = 0;
      if (maxC === r) hue = 60 * (((g - b) / delta) % 6);
      else if (maxC === g) hue = 60 * ((b - r) / delta + 2);
      else hue = 60 * ((r - g) / delta + 4);
      if (hue < 0) hue += 360;
      hueHist[Math.min(11, Math.floor(hue / 30))]++;
      chromaticCount++;
    }

    // Arnheim visual weight: brightness + saturation + warmth (red-yellow bias)
    const warmth = Math.max(0, r - b);
    const arnheimW = luma * (1.0 + 0.8 * sat + 0.5 * warmth);
    weightSum += arnheimW;
    wxSum += nx * arnheimW;
    wySum += ny * arnheimW;

    lumaSum += luma;
    lxSum += nx * luma;
    lySum += ny * luma;

    // Dynamic Symmetry diagonal energy
    if (Math.abs(nx + ny - 1.0) < 0.12) diagBaroque += arnheimW;
    if (Math.abs(nx - ny) < 0.12) diagSinister += arnheimW;

    if (isBorder) {
      borderTotal++;
      if (luma > 0.78 || sat > 0.65) borderBrightCount++;
    }
  }
}

const normX = wxSum / Math.max(0.001, weightSum);
const normY = wySum / Math.max(0.001, weightSum);
const lumaCenterX = lxSum / Math.max(0.001, lumaSum);
const lumaCenterY = lySum / Math.max(0.001, lumaSum);

const thirdsPts = [[1/3, 1/3], [2/3, 1/3], [1/3, 2/3], [2/3, 2/3]];
const minThirdsDist = Math.min(...thirdsPts.map(([px, py]) => Math.hypot(normX - px, normY - py)));
const thirdsAlignment = Math.max(0, 1 - minThirdsDist * 3);

const phi = 0.61803398875;
const goldenPts = [[phi, phi], [1 - phi, phi], [phi, 1 - phi], [1 - phi, 1 - phi]];
const minGoldenDist = Math.min(...goldenPts.map(([px, py]) => Math.hypot(normX - px, normY - py)));
const goldenAlignment = Math.max(0, 1 - minGoldenDist * 3);
const visualBalance = Math.max(0, 1 - Math.abs(normX - 0.5) - Math.abs(normY - 0.5));

// 2) Hambidge Root Rectangle & Aspect Ratio Classification
const aspect = Math.max(W, H) / Math.min(W, H);
const knownRatios = [
  { name: '1:1 Square', val: 1.0 },
  { name: '5:4 Editorial (1.25)', val: 1.25 },
  { name: '4:3 Classic (1.333)', val: 4/3 },
  { name: '√2 Root-2 (1.414)', val: Math.SQRT2 },
  { name: '3:2 35mm Full-Frame (1.5)', val: 1.5 },
  { name: 'φ Golden Rectangle (1.618)', val: 1.618034 },
  { name: '√3 Root-3 (1.732)', val: Math.sqrt(3) },
  { name: '16:9 Cinema (1.778)', val: 16/9 },
  { name: '√4 Double Square (2.0)', val: 2.0 },
];
knownRatios.sort((a, b) => Math.abs(aspect - a.val) - Math.abs(aspect - b.val));

// 3) Itten 12-Bin Color Harmony Classification
let harmonyType = 'achromatic', harmonyScore = 0.70;
if (chromaticCount > 50) {
  const activeBins = [];
  for (let i = 0; i < 12; i++) {
    if (hueHist[i] > chromaticCount * 0.06) activeBins.push(i);
  }
  if (activeBins.length <= 1) {
    harmonyType = 'monochromatic'; harmonyScore = 0.85;
  } else if (activeBins.length === 2) {
    const diff = Math.abs(activeBins[0] - activeBins[1]);
    const circDiff = Math.min(diff, 12 - diff);
    if (circDiff >= 5 && circDiff <= 7) { harmonyType = 'complementary'; harmonyScore = 0.90; }
    else if (circDiff <= 2) { harmonyType = 'analogous'; harmonyScore = 0.80; }
    else { harmonyType = 'split-dyad'; harmonyScore = 0.82; }
  } else if (activeBins.length === 3) {
    harmonyType = 'triadic'; harmonyScore = 0.85;
  } else {
    harmonyType = 'complex'; harmonyScore = 0.65;
  }
}

// 4) Optional: Add Non-Destructive Composition Guides on the Affinity Canvas
if (ADD_COMPOSITION_GUIDES === 'thirds' || ADD_COMPOSITION_GUIDES === 'both') {
  doc.executeCommand(DocumentCommand.createAddVerticalGuide(W / 3));
  doc.executeCommand(DocumentCommand.createAddVerticalGuide((2 * W) / 3));
  doc.executeCommand(DocumentCommand.createAddHorizontalGuide(H / 3));
  doc.executeCommand(DocumentCommand.createAddHorizontalGuide((2 * H) / 3));
}
if (ADD_COMPOSITION_GUIDES === 'golden' || ADD_COMPOSITION_GUIDES === 'both') {
  doc.executeCommand(DocumentCommand.createAddVerticalGuide(W * (1 - phi)));
  doc.executeCommand(DocumentCommand.createAddVerticalGuide(W * phi));
  doc.executeCommand(DocumentCommand.createAddHorizontalGuide(H * (1 - phi)));
  doc.executeCommand(DocumentCommand.createAddHorizontalGuide(H * phi));
}

if (APPLY_EDGE_CONTAINMENT_VIGNETTE) {
  const vigP = Nodes.VignetteFilterParameters.create();
  vigP.exposure = -1.1;
  vigP.hardness = 0.20;
  vigP.scale = 1.0;
  vigP.shape = 0.5;
  const def = Nodes.VignetteFilterRasterNodeDefinition.create(vigP);
  def.userDescription = 'Critique_EdgeContainment_Vignette';
  const b = AddChildNodesCommandBuilder.create();
  b.setInsertionMode(InsertionMode.Top);
  b.addNode(def);
  doc.executeCommand(b.createCommand(true, NodeChildType.Main));
}

const borderDistractionPct = Math.round((borderBrightCount / Math.max(1, borderTotal)) * 1000) / 10;

console.log(JSON.stringify({
  title: doc.title,
  dimensions: `${W}x${H}`,
  aspectRatio: {
    measured: Math.round(aspect * 1000) / 1000,
    closestHarmonicRectangle: knownRatios[0].name,
  },
  compositionMetrics: {
    arnheimVisualCenter: { x: Math.round(normX * 1000) / 1000, y: Math.round(normY * 1000) / 1000 },
    luminanceCenter: { x: Math.round(lumaCenterX * 1000) / 1000, y: Math.round(lumaCenterY * 1000) / 1000 },
    thirdsAlignmentPct: Math.round(thirdsAlignment * 100),
    goldenRatioAlignmentPct: Math.round(goldenAlignment * 100),
    visualBalancePct: Math.round(visualBalance * 100),
    dominantDiagonal: diagBaroque >= diagSinister ? 'Baroque (Bottom-Left to Top-Right)' : 'Sinister (Top-Left to Bottom-Right)',
    borderDistractionPct,
    borderWarning: borderDistractionPct > 18 ? 'High edge brightness/saturation pulling eye out of frame — consider subtle crop or edge-containment vignette' : 'Clean frame borders',
  },
  colorHarmony: {
    harmonyType,
    harmonyScore,
    hueBins30deg: hueHist,
  },
  guidesAdded: ADD_COMPOSITION_GUIDES,
}, null, 2));
```

### 3. Executable Script: Re-Crop to Golden Ratio (`1.618`) or Rule-of-Thirds Subject Placement in Affinity

When the critique recommends an alternative crop rectangle `(cropX, cropY, cropW, cropH)` in spread pixels, execute the crop cleanly in Affinity (always on a Desktop copy first!):

```js
const { Document } = require('/document.js');
const { Selection } = require('/selections.js');
const { SpatialAnchor } = require('affinity:dom');
const { Transform } = require('/geometry.js');

const doc = Document.current;
const spread = doc.currentSpread || doc.spreads[0];
const baseLayer = [...spread.children][0];

// Desired crop rectangle in pixel coordinates:
const cropX = 120, cropY = 80, cropW = 2400, cropH = 1483; // e.g. Golden Ratio 1.618

// 1) Translate all top-level nodes so (cropX, cropY) moves to (0, 0)
const allSel = Selection.create(doc, [...spread.children]);
doc.applyTransform(Transform.createTranslate(-cropX, -cropY), allSel);

// 2) Resize spread canvas from TopLeft anchor
doc.setSpreadSizeWithAnchor(spread, cropW, cropH, SpatialAnchor.TopLeft);

// Optional: to permanently clip raster overhang outside the spread:
// doc.rasteriseObjects(Selection.create(doc, baseLayer), false, true);

console.log(JSON.stringify({ croppedTo: `${cropW}x${cropH}`, offset: `${cropX},${cropY}` }));
```

## Reference Files

Load these for detailed implementations:

| File | Contents |
|------|----------|
| `references/composition-theory.md` | Arnheim visual weight, Gestalt, Dynamic Symmetry, Arabesque |
| `references/color-theory.md` | Albers interaction, Itten's 7 contrasts, harmony detection algo |
| `references/ml-models.md` | AVA dataset, NIMA, LAION-Aesthetics, VisualQuality-R1 |
| `references/analysis-scripts.md` | PhotoCritic class, MCP server implementation |

## Key Sources

**Theory**: Arnheim (1974), Hambidge (1926), Itten (1961), Albers (1963), Freeman (2007)

**Research**: AVA dataset (Murray 2012), NIMA (Talebi 2018), LAION-5B (Schuhmann 2022), Q-Instruct (Wu 2024)
