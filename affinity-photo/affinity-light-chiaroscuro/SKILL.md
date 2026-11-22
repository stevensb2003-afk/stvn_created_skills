---
name: affinity-light-chiaroscuro
description: "Build high-contrast chiaroscuro, tenebrism, Rembrandt 8:1, Caravaggio 16:1+, and Film Noir lighting & falloff directly in Affinity by Canva via MCP (AI subject isolation, background shadow crushing, grazing texture revelation, and chiaroscuro ratio measurement)."
version: 2.0.0
author: 0xzgbot, Hermes Agent (Merged with Affinity by Canva 3.3.x MCP SDK)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [lighting, affinity, chiaroscuro, rembrandt, caravaggio, noir, media, cinematic]
    category: lighting
---

# SKILL: Dramatic Chiaroscuro (Affinity by Canva MCP Edition)
## Version: 2.0 | Baroque Light-Dark Contrast, Tenebrism & Affinity SDK Relighting

---

### DESCRIPTION
The Baroque technique of extreme light-dark contrast using a single dominant source. Derived from Italian *chiaro* (light) and *scuro* (dark). Creates psychological depth, volumetric form, and narrative tension. Associated with Caravaggio, Rembrandt, and modern film noir. Prioritizes shadow as an active compositional element rather than absence of light — and translates directly into **Affinity by Canva MCP (`execute_script`)** via AI subject isolation (`doc.selectSubject()`), feathered background tenebrism, Zone II–III shadow sculpting, and grazing texture revelation (`ClarityFilter` + `UnsharpMaskFilter`).

### TRIGGER KEYWORDS
chiaroscuro, dramatic lighting, Rembrandt lighting, single light source, film noir lighting, dramatic shadow, dark portrait, spotlight, Caravaggio lighting, theatrical light, high contrast, dark and moody, tenebrism, shadow play

### CORE RULES
- Single dominant source; any fill is minimal and preserves shadow depth
- Shadow occupies majority of frame — 50-80% darkness is correct
- Rembrandt triangle: lit triangle on shadow-side cheek, no wider than eye, no taller than nose
- Key light at 45°–90° from camera axis, above eye level for drama
- No flat ambient light — any bounce must be very weak
- Shadow is active and intentional, not absence of light
- Texture revelation: light grazing surfaces at 5–15° reveals skin, fabric, stone detail

---

### TECHNICAL PARAMETERS

**Single Source Characteristics:**
- Source Type: Hard directional (bare bulb, window, candle, spotlight)
- Source Size: Small relative to subject = harder shadows, more drama
- Distance: Inverse square law creates rapid falloff
- Angle: 45°–90° from camera axis (side or three-quarter)
- Height: Above eye level for Rembrandt triangle; below for horror/unnatural

**Shadow Depth Control:**
- Deep Black: No fill, 16:1+ ratio (Caravaggio style)
- Textured Shadow: Minimal fill or reflected ambient (Rembrandt style)
- Shadow Detail: Zone II–III on Ansel Adams scale (barely perceptible detail)
- Core Shadow: Darkest area, no detail, pure black
- Penumbra: Soft edge of shadow (controlled by source size)

**Texture Revelation:**
- Grazing Angle: Light at 5°–15° to surface plane reveals maximum texture
- Surface Imperfections: Wrinkles, fabric weave, stone grain, skin pores
- Specular Highlight: Controlled by source size and surface glossiness
- Three-Dimensionality: Single source creates clear light-to-dark gradient across form

**The Rembrandt Triangle:**
- Definition: Illuminated triangle on shadow-side cheek, below eye
- Dimensions: No wider than eye, no longer than nose
- Creation: Key at 45°, above eye level, nose shadow connects to cheek shadow
- Variation: Break "rules" by moving source for emotional effect

---

### PROMPT ARCHITECTURE

**Core Prompt Template:**
```
Dramatic chiaroscuro [portrait/still life/scene], 
single [source type] light source from [direction] creating extreme contrast, 
deep rich shadows consuming [percentage] of frame, 
[subject] emerging from darkness into a beam of [warm/cool/neutral] light, 
texture of [material/skin/fabric] revealed by grazing light angle, 
Rembrandt triangle of light on shadow-side cheek [if portrait], 
sharp shadow edges with soft subtle penumbra, 
volumetric atmosphere catching light rays, 
Baroque painting aesthetic, cinematic noir lighting, 
psychological depth and mystery
```

**Negative Prompts:**
```
flat lighting, even illumination, multiple light sources without motivation, 
overexposed shadows, HDR look, fill light eliminating shadow mystery, 
high-key lighting, softbox look, clean studio lighting, 
white background, colorful ambient fill
```

---

### ADVANCED TECHNIQUES

**1. Caravaggio Spotlight**
- Single hard source from high angle
- Subject isolated in pool of light
- Background: Pure black, no detail
- Emotional effect: Divine revelation, theatrical drama
- Ratio: 32:1 or greater

**2. Rembrandt Psychological Portrait**
- Single window or soft directional source
- Warm golden light (candle/window quality)
- Rich brown shadows with subtle warm reflected fill
- Triangle of light on shadow cheek
- Emotional effect: Introspection, wisdom, humanity
- Ratio: 8:1 to 16:1

**3. Film Noir Hard Shadow**
- Venetian blind shadow patterns ("barndoor" effect)
- Hard single source through slats or bars
- Deep shadows with sharp edges
- Smoke/atmosphere for visible light beams
- Emotional effect: Suspense, entrapment, moral ambiguity
- Ratio: 16:1 to 32:1

**4. Volumetric God-Ray**
- Single source through atmospheric medium (dust, smoke, water)
- Visible light beam (Tyndall effect)
- Subject partially illuminated within beam
- Emotional effect: Supernatural, sacred, revelation
- Ratio: Variable within beam

**5. Subsurface Texture Reveal**
- Single source at extreme grazing angle to surface
- Reveals: Canvas weave, wood grain, skin pores, fabric texture
- Shadow becomes textural map of surface topology
- Emotional effect: Raw authenticity, age, material truth

---

### SHADOW-TO-LIGHT RATIO SCALE
| Ratio | Style | Shadow Detail | Affinity Preset ID | Use Case |
|-------|-------|---------------|--------------------|----------|
| 16:1 | Caravaggio | Pure black, no detail | `'caravaggio_16_1'` | Maximum drama, religious, tenebrism |
| 8:1 | Rembrandt | Minimal detail, warm | `'rembrandt_8_1'` | Psychological portrait |
| 4:1 | Cinematic Noir | Some detail, textured B&W | `'film_noir_hard'` | Film noir, dramatic scene |
| 2:1 | Soft Chiaroscuro | Moderate detail | `'soft_chiaroscuro_2_1'` | Moody editorial, artistic |

---

### AFFINITY BY CANVA MCP EXECUTION: CHIAROSCURO RATIO ANALYZER & RELIGHTING ENGINE (`execute_script`)

#### 1. Mandatory Session Invariants
1. Call `read_sdk_documentation_topic({"filename": "preamble"})` once per session before running `execute_script`.
2. Protect user documents (`doc.saveAs(...)` to Desktop before editing).
3. Always visually verify shadow depth, falloff, and subject separation via `render_spread({"document_session_uuid": doc.sessionUuid, "spread_index": 0})`.

#### 2. Executable Script: Measure Chiaroscuro Darkness % & Contrast Ratio + Apply Baroque / Noir Relighting in Affinity

Run this synchronous CommonJS script via `execute_script`. It first measures the current **% of frame in deep shadow (`Y < 0.20`, target `50%–80%`)** and the **Key-to-Shadow Ratio (`P90 / P15`)**, then applies the chosen chiaroscuro preset (`'caravaggio_16_1'`, `'rembrandt_8_1'`, `'film_noir_hard'`, or `'soft_chiaroscuro_2_1'`), optionally isolating the subject with `doc.selectSubject()` to plunge the background into tenebrist darkness!

```js
const { Document } = require('/document.js');
const { AddChildNodesCommandBuilder, InsertionMode } = require('/commands.js');
const { NodeChildType, TonalRangeType, AddNoiseType } = require('affinity:dom');
const { ColourSpaceType } = require('affinity:colours');
const { RasterFormat } = require('/rasterobject.js');
const Nodes = require('/nodes.js');

const doc = Document.current;
const spread = doc.currentSpread || doc.spreads[0];
const baseLayer = [...spread.children].find(n => n.isRasterNode || n.rasterInterface);
if (!baseLayer) throw new Error('No raster layer found');

// Options: 'none' | 'caravaggio_16_1' | 'rembrandt_8_1' | 'film_noir_hard' | 'soft_chiaroscuro_2_1'
const CHIAROSCURO_PRESET = 'rembrandt_8_1';
const ISOLATE_SUBJECT_BACKGROUND = true; // Uses doc.selectSubject() + invert + feather to darken background

// 1) Measure current Chiaroscuro Darkness % (target 50%-80%) and Key-to-Shadow Ratio
const ri = baseLayer.rasterInterface;
const W = ri.width, H = ri.height, fmt = ri.format;
const buf = ri.createCompatibleBuffer(true);
const is16 = fmt.value === RasterFormat.RGBA16.value;
const arr = is16 ? new Uint16Array(buf.buffer) : new Uint8Array(buf.buffer);
const denom = is16 ? 65535.0 : 255.0;

const step = Math.max(2, Math.floor(Math.sqrt((W * H) / 8000)));
const fineY = new Array(256).fill(0);
let darkPixels = 0, total = 0;

for (let y = 0; y < H; y += step) {
  for (let x = 0; x < W; x += step) {
    const idx = (y * W + x) * 4;
    const luma = 0.2126 * (arr[idx] / denom) + 0.7152 * (arr[idx + 1] / denom) + 0.0722 * (arr[idx + 2] / denom);
    fineY[Math.min(255, Math.floor(luma * 255))]++;
    if (luma < 0.22) darkPixels++;
    total++;
  }
}

function pctY(p) {
  const target = total * p;
  let acc = 0;
  for (let i = 0; i < 256; i++) {
    acc += fineY[i];
    if (acc >= target) return Math.max(0.01, i / 255.0);
  }
  return 1.0;
}

const darknessRatioPct = Math.round((darkPixels / total) * 1000) / 10;
const keyToShadowRatio = Math.round((pctY(0.90) / pctY(0.15)) * 10) / 10;

function addTopNode(def, desc) {
  def.userDescription = desc;
  const b = AddChildNodesCommandBuilder.create();
  b.setInsertionMode(InsertionMode.Top);
  b.addNode(def);
  doc.executeCommand(b.createCommand(true, NodeChildType.Main));
  return doc.selection.firstNode;
}

function addCurve(points, desc) {
  const cp = Nodes.CurvesAdjustmentParameters.create();
  const sp = cp.masterSpline.clone();
  for (const [x, y] of points) sp.replaceOrInsertPointXY(x, y);
  cp.masterSpline = sp;
  return addTopNode(Nodes.CurvesAdjustmentRasterNodeDefinition.create(cp, ColourSpaceType.RGB), desc);
}

// 2) Optional AI Subject Isolation -> Tenebrist Background Falloff
if (CHIAROSCURO_PRESET !== 'none' && ISOLATE_SUBJECT_BACKGROUND) {
  doc.selection.clear();
  doc.selection.addNode(baseLayer);
  doc.selectSubject();
  doc.rasterInvertSelection();
  doc.featherRasterSelection(95);
  const bgExp = Nodes.ExposureAdjustmentParameters.create();
  bgExp.exposure = CHIAROSCURO_PRESET === 'caravaggio_16_1' ? -2.4 : -1.45;
  addTopNode(Nodes.ExposureAdjustmentRasterNodeDefinition.create(bgExp), 'Chiaroscuro_Tenebrist_BG');
  doc.rasterDeselect();
}

// 3) Apply Chiaroscuro Preset Stack
if (CHIAROSCURO_PRESET === 'caravaggio_16_1') {
  // 16:1+ Caravaggio Spotlight: Pure black shadows, dramatic highlight separation, grazing texture
  addCurve([[0.0, 0.0], [0.12, 0.01], [0.30, 0.12], [0.55, 0.50], [0.80, 0.88], [1.0, 0.98]], 'Chiaroscuro_Curve_Caravaggio16to1');
  const cl = Nodes.ClarityFilterParameters.create();
  cl.strength = 0.28; // Grazing light surface texture revelation
  addTopNode(Nodes.ClarityFilterRasterNodeDefinition.create(cl), 'Chiaroscuro_GrazingTexture_Clarity');
  const vig = Nodes.VignetteFilterParameters.create();
  vig.exposure = -3.2;
  vig.hardness = 0.25;
  vig.scale = 0.85;
  vig.shape = 0.5;
  addTopNode(Nodes.VignetteFilterRasterNodeDefinition.create(vig), 'Chiaroscuro_Spotlight_Vignette');
} else if (CHIAROSCURO_PRESET === 'rembrandt_8_1') {
  // 8:1 Rembrandt Psychological Portrait: Warm golden key, rich brown Zone II-III shadows
  addCurve([[0.0, 0.015], [0.22, 0.11], [0.50, 0.48], [0.78, 0.84], [1.0, 0.95]], 'Chiaroscuro_Curve_Rembrandt8to1');
  const cb = Nodes.ColourBalanceAdjustmentParameters.create();
  cb.preserveLuminosity = true;
  cb.setValues(TonalRangeType.Shadows, { cyanRed: 0.12, magentaGreen: -0.04, yellowBlue: -0.16 });   // Rich warm brown shadows
  cb.setValues(TonalRangeType.Midtones, { cyanRed: 0.10, magentaGreen: 0.01, yellowBlue: -0.14 });  // Dutch Golden Age warmth
  cb.setValues(TonalRangeType.Highlights, { cyanRed: 0.16, magentaGreen: 0.05, yellowBlue: -0.22 }); // Candle/window golden key
  addTopNode(Nodes.ColourBalanceAdjustmentRasterNodeDefinition.create(cb), 'Chiaroscuro_CB_RembrandtGolden');
  const cl = Nodes.ClarityFilterParameters.create();
  cl.strength = 0.18;
  addTopNode(Nodes.ClarityFilterRasterNodeDefinition.create(cl), 'Chiaroscuro_Texture_Rembrandt');
  const vig = Nodes.VignetteFilterParameters.create();
  vig.exposure = -2.1;
  vig.hardness = 0.20;
  vig.scale = 0.95;
  addTopNode(Nodes.VignetteFilterRasterNodeDefinition.create(vig), 'Chiaroscuro_Vignette_Rembrandt');
} else if (CHIAROSCURO_PRESET === 'film_noir_hard') {
  // 16:1 Film Noir Hard Shadow: High-contrast B&W, subtle warm/silver tone, 35mm grain
  const bw = Nodes.BlackAndWhiteAdjustmentParameters.create();
  bw.red = 1.30;
  bw.yellow = 1.45;
  bw.green = 0.65;
  bw.cyan = -0.35;
  bw.blue = -0.55;
  bw.magenta = 1.0;
  addTopNode(Nodes.BlackAndWhiteAdjustmentRasterNodeDefinition.create(bw), 'Chiaroscuro_Noir_BW');
  addCurve([[0.0, 0.0], [0.10, 0.01], [0.28, 0.13], [0.52, 0.52], [0.76, 0.88], [1.0, 0.99]], 'Chiaroscuro_Noir_HardCurve');
  const gn = Nodes.AddNoiseFilterParameters.create();
  gn.intensity = 0.12;
  gn.isMonochromatic = true;
  gn.noiseType = AddNoiseType.Gaussian;
  addTopNode(Nodes.AddNoiseFilterRasterNodeDefinition.create(gn), 'Chiaroscuro_Noir_35mmGrain');
  const vig = Nodes.VignetteFilterParameters.create();
  vig.exposure = -2.5;
  vig.hardness = 0.35;
  vig.scale = 0.90;
  addTopNode(Nodes.VignetteFilterRasterNodeDefinition.create(vig), 'Chiaroscuro_Noir_Vignette');
} else if (CHIAROSCURO_PRESET === 'soft_chiaroscuro_2_1') {
  // 2:1 Soft Chiaroscuro: Moody editorial falloff with lifted matte shadow detail
  addCurve([[0.0, 0.038], [0.24, 0.17], [0.50, 0.49], [0.78, 0.82], [1.0, 0.94]], 'Chiaroscuro_Curve_Soft2to1');
  const vig = Nodes.VignetteFilterParameters.create();
  vig.exposure = -1.35;
  vig.hardness = 0.15;
  vig.scale = 1.05;
  addTopNode(Nodes.VignetteFilterRasterNodeDefinition.create(vig), 'Chiaroscuro_Vignette_Soft2to1');
}

console.log(JSON.stringify({
  title: doc.title,
  initialDarknessPct_Target50to80: darknessRatioPct,
  initialKeyToShadowRatio: `${keyToShadowRatio}:1`,
  appliedPreset: CHIAROSCURO_PRESET,
  isolatedSubject: ISOLATE_SUBJECT_BACKGROUND,
}, null, 2));
```

---

### EXAMPLE PROMPTS

**Rembrandt Portrait:**
> Baroque-inspired portrait in dramatic chiaroscuro, single window light from camera left at 45° above eye level, deep warm golden light illuminating subject's face while rich brown shadows consume the right side, Rembrandt triangle of warm light visible below right eye, skin texture and pores revealed by directional light, subject emerging from pure black background, volumetric dust catching light beam, psychological depth, painterly quality reminiscent of Dutch Golden Age, cinematic color science with warm highlights and cool shadow depths

**Noir Scene:**
> Film noir interrogation scene, single bare bulb hanging from ceiling creating harsh downward light, deep shadows under eyes and chin, sharp shadow edges on concrete wall behind subject, smoke in air catching light creating visible beams, subject half-lit half-hidden in darkness, high contrast black and white aesthetic with subtle warm tone, cinematic 35mm film grain, dramatic chiaroscuro lighting, suspenseful atmosphere

---

### TECHNICAL NOTES FOR AI GENERATION
- Use "single light source" explicitly to prevent AI from adding invisible fills
- Specify "deep shadows" or "pure black shadows" to control shadow density
- Include "grazing light" or "raking light" for texture revelation
- Mention painter references ("Caravaggio style", "Rembrandt lighting") for aesthetic anchoring
- Use "volumetric" or "atmospheric" for visible light beams
- Specify warm or cool shadow color to prevent gray flat shadows
