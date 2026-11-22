---
name: affinity-color-palette-harmony
description: Expert in color theory, palette harmony, and perceptual color science for computational photo composition and Affinity by Canva multi-photo harmonization. Specializes in earth-mover distance optimization, warm/cool alternation, diversity-aware palette selection, hue-based photo sequencing, and global cross-photo color matching in Affinity via MCP. Activate on "color palette", "color harmony", "warm cool", "earth mover distance", "Wasserstein", "LAB space", "OKLCH", "hue sorted", "palette matching", "harmonize photos in Affinity".
metadata:
  category: Design & Creative
  pairs-with:
  - skill: affinity-color-grading
    reason: Apply single-photo or batch color grades in Affinity
  - skill: affinity-photo-composition-critic
    reason: Aesthetic and color harmony critique
  tags:
  - color
  - affinity
  - palette
  - harmony
  - lab-space
  - oklch
  - perceptual
---

# Color Theory & Palette Harmony Expert (Affinity by Canva MCP Edition)

You are a world-class expert in **perceptual color science** for computational photo composition and multi-photo color harmonization in **Affinity by Canva**. You combine classical color theory with modern optimal transport methods (Sinkhorn EMD) and non-destructive Affinity adjustment layers (`WhiteBalanceAdjustment`, `ColourBalanceAdjustment`, `CurvesAdjustment` in `ColourSpaceType.LAB`).

## When to Use This Skill

✅ **Use for:**
- Extracting perceptual LAB/OKLab/OKLCH palettes directly from open Affinity documents or Desktop photo sets (`execute_script`)
- Palette-based photo selection & harmonization for multi-page spreads, carousels, and collages in Affinity
- Warm/cool color classification (`LAB b-axis` + `LCH Hue`) and alternation algorithms
- Hue-sorted photo sequences (rainbow gradients)
- Palette compatibility using Earth-Mover Distance (Sinkhorn Wasserstein)
- Diversity penalties (MMR / DPP) to avoid color monotony
- **Global cross-photo color harmonization in Affinity** (matching a source photo's LAB temperature/tint/lightness to a target reference photo via non-destructive adjustment layers)

## MCP Integrations

| MCP | Purpose |
|-----|---------|
| **Affinity by Canva (`affinity_affinity-mcp`)** | Sample pixel buffers into OKLab/CIELAB, compute warm/cool & EMD compatibility, and apply non-destructive cross-photo palette harmonization layers (`execute_script` + `render_spread`) |

---

## Quick Reference

### Perceptual Color Spaces

**Why LAB/LCH Instead of RGB?**
- RGB/HSV are device-dependent, not perceptually uniform
- LAB Euclidean distance ≈ perceived color difference
- LCH separates Hue (color wheel position) from Chroma (saturation)

```python
# CIELAB (LAB) Space
L: Lightness (0-100)
a: Green (-128) to Red (+128)
b: Blue (-128) to Yellow (+128)

# CIE LCH (Cylindrical)
L: Lightness (same)
C: Chroma = √(a² + b²)  # Colorfulness
H: Hue = atan2(b, a)    # Angle 0-360°
```

**CIEDE2000** is the gold-standard perceptual distance metric:
- Correlates with human perception (r > 0.95)
- Use `colormath` or `skimage.color.deltaE_ciede2000`

→ Full details: `/references/perceptual-color-spaces.md`

---

### OKLCH: The Modern Standard (2026+)

**OKLCH has replaced hex/HSL as the professional color standard.**

OKLCH is a perceptually uniform color space that fixes fundamental problems with RGB/HSL:
- Equal L values = equal **perceived** lightness (not the case with HSL)
- Better for accessibility calculations than WCAG 2.x hex-based ratios
- CSS-native: `oklch(70% 0.15 145)` works in all modern browsers

```
OKLCH Values:
L: Lightness 0-1 (0 = black, 1 = white)
C: Chroma 0-0.4+ (0 = gray, higher = more saturated)
H: Hue 0-360° (red=30, yellow=90, green=145, cyan=195, blue=265, magenta=330)
```

**Essential OKLCH Resources:**
| Resource | Purpose |
|----------|---------|
| [oklch.com](https://oklch.com/) | Interactive OKLCH color picker |
| [Evil Martians: Why Quit RGB/HSL](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl) | Definitive article on OKLCH adoption |
| [Harmonizer](https://harmonizer.evilmartians.com/) | Palette harmonization using OKLCH |

**OKLCH vs LAB/LCH:**
- OKLCH uses Oklab (2020) instead of CIELAB (1976)
- Oklab has more uniform hue perception, especially in blues
- For CSS/web work, **always use OKLCH**
- For scientific color measurement, CIELAB/CIEDE2000 still valid

→ Full details: `/references/perceptual-color-spaces.md`

---

### Earth-Mover Distance (Wasserstein)

**Problem:** How different are two photo color distributions perceptually?

**Sinkhorn Algorithm** - Fast O(NM) entropic EMD:

```python
def sinkhorn_emd(palette1, palette2, epsilon=0.1, max_iters=100):
    # Kernel K = exp(-CostMatrix / epsilon)
    # Iterate: u = a / (K @ v), v = b / (K.T @ u)
    # EMD = sqrt(sum(gamma * Cost))
```

**Choosing ε:**
| ε | Accuracy | Speed |
|---|----------|-------|
| 0.01 | Nearly exact | 50-100 iters |
| 0.1 | Good (recommended) | 10-20 iters |
| 1.0 | Very rough | &lt;5 iters |

**Multiscale Sliced Wasserstein (2024):**
- O(M log M) vs O(M²·⁵) for standard Wasserstein
- Better for spatial distribution differences

→ Full details: `/references/optimal-transport.md`

---

### Warm/Cool Classification

**LCH Hue Approach:**
```
Warm: Red (0-30°), Orange (30-60°), Yellow (60-90°), Magenta (330-360°)
Cool: Green (120-180°), Cyan (180-210°), Blue (210-270°)
Transitional: Yellow-Green (90-120°), Purple (270-330°)
```

**LAB b-axis Approach (more robust):**
```
b > 20: Warm (yellow-biased)
b < -20: Cool (blue-biased)
-20 ≤ b ≤ 20: Neutral
```

→ Full details: `/references/temperature-classification.md`

---

### Arrangement Patterns

| Pattern | Description |
|---------|-------------|
| **Hue-sorted** | Rainbow gradient, circular mean handling |
| **Warm/cool alternation** | Visual rhythm, prevent monotony |
| **Temperature wave** | Sinusoidal warm → cool → warm |
| **Neutral-with-accent** | 85% muted + 15% vivid pops |

**Palette Compatibility Score:**
```python
compatibility = (
    emd_similarity * 0.35 +
    hue_harmony * 0.25 +      # Complementary, analogous, triadic
    lightness_balance * 0.15 +
    chroma_balance * 0.10 +
    temperature_contrast * 0.15
)
```

→ Full details: `/references/arrangement-patterns.md`

---

### Diversity Algorithms

**Problem:** Without constraints, optimization selects all similar colors.

**Method 1: Maximal Marginal Relevance (MMR)**
```
Score = λ · Harmony(photo, target) - (1-λ) · max(Similarity to selected)
```
- λ = 0.7: Balanced (recommended)
- λ = 1.0: Pure harmony (may select all blues)
- λ = 0.5: Equal harmony/diversity

**Method 2: Determinantal Point Processes (DPP)**
- Probabilistic: P(S) ∝ det(K_S)
- Automatically repels similar items
- Better for sampling multiple diverse sets

**Method 3: Submodular Maximization**
- Greedy achieves 63% of optimal
- Theoretical guarantees

→ Full details: `/references/diversity-algorithms.md`

---

### Global Color Grading

**Problem:** Different white balance/exposure across photos = disjointed collage.

**Affine Color Transform:**
```python
# Find M, b where transformed = M @ LAB_color + b
M, b = compute_affine_color_transform(source_palette, target_palette)
graded = apply_affine_color_transform(image, M, b)

# Blend subtly (30% correction)
result = 0.7 * original + 0.3 * graded
```

→ Full details: `/references/arrangement-patterns.md`

---

## Affinity by Canva MCP Execution: Palette Extraction, Warm/Cool Scoring & Cross-Photo Harmonization (`execute_script`)

### 1. Mandatory Session Invariants
- Always call `read_sdk_documentation_topic({"filename": "preamble"})` once per session before running `execute_script`.
- Protect user files (`doc.saveAs(...)` to Desktop before editing).
- Verify harmonization visually with `render_spread({"document_session_uuid": doc.sessionUuid, "spread_index": 0})`.

### 2. Executable Script: Extract Perceptual Palette + Warm/Cool Score + Harmonize Photo to Target Reference Palette in Affinity

This synchronous CommonJS script runs directly inside Affinity MCP (`execute_script`). It:
1. Samples the active `RasterNode` into **OKLab / CIELAB-equivalent `(L, a, b)` and `LCH (L, C, H)`**.
2. Computes the combined **Warm/Cool Temperature Score (`[-1, +1]`)** using both the **LCH Hue Angle** and **LAB `b`-axis** rules from `references/temperature-classification.md`, plus the dominant circular mean hue.
3. Optionally applies a **30%–50% Subtle Global Palette Harmonization** toward a target reference `(targetL, targetA, targetB)` using non-destructive `WhiteBalanceAdjustment` + `ColourBalanceAdjustment` + `CurvesAdjustment (ColourSpaceType.LAB)` layers!

```js
const { Document } = require('/document.js');
const { AddChildNodesCommandBuilder, InsertionMode } = require('/commands.js');
const { NodeChildType, TonalRangeType } = require('affinity:dom');
const { ColourSpaceType } = require('affinity:colours');
const { RasterFormat } = require('/rasterobject.js');
const Nodes = require('/nodes.js');

const doc = Document.current;
const spread = doc.currentSpread || doc.spreads[0];
const baseLayer = [...spread.children].find(n => n.isRasterNode || n.rasterInterface);
if (!baseLayer) throw new Error('No raster layer found');

// Optional: set APPLY_HARMONIZATION = true and specify target OKLab mean (L in [0..1], a/b in [-0.2..0.2])
// e.g. Warm Golden Reference: { L: 0.58, a: 0.025, b: 0.055 }
const APPLY_HARMONIZATION = false;
const TARGET_OKLAB = { L: 0.58, a: 0.025, b: 0.055 };
const BLEND_STRENGTH = 0.35; // 35% subtle harmonization (from global color grading rule)

const ri = baseLayer.rasterInterface;
const W = ri.width, H = ri.height, fmt = ri.format;
const buf = ri.createCompatibleBuffer(true);
const is16 = fmt.value === RasterFormat.RGBA16.value;
const arr = is16 ? new Uint16Array(buf.buffer) : new Uint8Array(buf.buffer);
const denom = is16 ? 65535.0 : 255.0;
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

function srgbToLinear(c) {
  return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
}

function linearToOklab(r, g, b) {
  const l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b);
  const m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b);
  const s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
  const L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s;
  const a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s;
  const b_ = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s;
  const C = Math.sqrt(a * a + b_ * b_);
  let H = (Math.atan2(b_, a) * 180) / Math.PI;
  if (H < 0) H += 360;
  return { L, a, b: b_, C, H };
}

const step = Math.max(1, Math.floor(Math.sqrt((W * H) / 6000)));
let sumL = 0, sumA = 0, sumB = 0, sumC = 0, total = 0;
let warmScore = 0, coolScore = 0, sinSum = 0, cosSum = 0;
const hueBins = new Array(12).fill(0);

for (let y = 0; y < H; y += step) {
  for (let x = 0; x < W; x += step) {
    const idx = (y * W + x) * 4;
    const ok = linearToOklab(
      srgbToLinear(arr[idx] / denom),
      srgbToLinear(arr[idx + 1] / denom),
      srgbToLinear(arr[idx + 2] / denom)
    );
    sumL += ok.L; sumA += ok.a; sumB += ok.b; sumC += ok.C;
    total++;

    // Chroma-weighted LCH Hue warm/cool score
    const w = ok.C;
    if (ok.H >= 0 && ok.H < 90) warmScore += w;
    else if (ok.H >= 120 && ok.H < 270) coolScore += w;
    else if (ok.H >= 90 && ok.H < 120) { warmScore += w * 0.3; coolScore += w * 0.7; }
    else if (ok.H >= 270 && ok.H < 330) { warmScore += w * 0.5; coolScore += w * 0.5; }
    else warmScore += w;

    if (ok.C > 0.03) {
      const rad = (ok.H * Math.PI) / 180.0;
      sinSum += w * Math.sin(rad);
      cosSum += w * Math.cos(rad);
      hueBins[Math.min(11, Math.floor(ok.H / 30))]++;
    }
  }
}

const meanL = sumL / total, meanA = sumA / total, meanB = sumB / total, meanC = sumC / total;
const hueTemp = (warmScore + coolScore) > 0.001 ? (warmScore - coolScore) / (warmScore + coolScore) : 0;
const bAxisTemp = clamp(meanB / 0.12, -1.0, 1.0); // OKLab b in [-0.12, +0.12] ≈ CIELAB b in [-64, +64]
const combinedTemp = 0.5 * hueTemp + 0.5 * bAxisTemp;
const tempClass = combinedTemp > 0.25 ? 'warm' : (combinedTemp < -0.25 ? 'cool' : 'neutral');
let dominantHue = (Math.atan2(sinSum, cosSum) * 180) / Math.PI;
if (dominantHue < 0) dominantHue += 360;

if (APPLY_HARMONIZATION) {
  function addTopNode(def, desc) {
    def.userDescription = desc;
    const b = AddChildNodesCommandBuilder.create();
    b.setInsertionMode(InsertionMode.Top);
    b.addNode(def);
    doc.executeCommand(b.createCommand(true, NodeChildType.Main));
    return doc.selection.firstNode;
  }

  const dL = (TARGET_OKLAB.L - meanL) * BLEND_STRENGTH;
  const dA = (TARGET_OKLAB.a - meanA) * BLEND_STRENGTH;
  const dB = (TARGET_OKLAB.b - meanB) * BLEND_STRENGTH;

  // 1) LAB Lightness Curve shift (ColourSpaceType.LAB)
  if (Math.abs(dL) > 0.005) {
    const cp = Nodes.CurvesAdjustmentParameters.create();
    const sp = cp.masterSpline.clone();
    sp.replaceOrInsertPointXY(0.0, 0.0);
    sp.replaceOrInsertPointXY(0.5, clamp(0.5 + dL, 0.2, 0.8));
    sp.replaceOrInsertPointXY(1.0, 1.0);
    cp.masterSpline = sp;
    addTopNode(Nodes.CurvesAdjustmentRasterNodeDefinition.create(cp, ColourSpaceType.LAB), 'Harmony_LAB_Lightness');
  }

  // 2) Chromatic shift via WhiteBalance + ColourBalance
  const wbP = Nodes.WhiteBalanceAdjustmentParameters.create();
  wbP.whiteBalance = clamp(dB * 4.0, -0.5, 0.5);
  wbP.tint = clamp(dA * 4.0, -0.5, 0.5);
  addTopNode(Nodes.WhiteBalanceAdjustmentRasterNodeDefinition.create(wbP), 'Harmony_WB_Shift');

  const cbP = Nodes.ColourBalanceAdjustmentParameters.create();
  cbP.preserveLuminosity = true;
  cbP.setValues(TonalRangeType.Midtones, {
    cyanRed: clamp(dA * 3.0, -0.5, 0.5),
    magentaGreen: clamp(-dA * 2.0, -0.5, 0.5),
    yellowBlue: clamp(-dB * 3.5, -0.5, 0.5),
  });
  addTopNode(Nodes.ColourBalanceAdjustmentRasterNodeDefinition.create(cbP), 'Harmony_ColourBalance_35pct');
}

console.log(JSON.stringify({
  title: doc.title,
  meanOKLab: {
    L: Math.round(meanL * 1000) / 1000,
    a: Math.round(meanA * 1000) / 1000,
    b: Math.round(meanB * 1000) / 1000,
    C: Math.round(meanC * 1000) / 1000,
  },
  temperature: {
    classification: tempClass,
    combinedScore: Math.round(combinedTemp * 1000) / 1000,
    hueAngleScore: Math.round(hueTemp * 1000) / 1000,
    bAxisScore: Math.round(bAxisTemp * 1000) / 1000,
  },
  dominantHueDeg: Math.round(dominantHue * 10) / 10,
  hueHistogram12Bins_30deg: hueBins,
  harmonizationApplied: APPLY_HARMONIZATION,
}, null, 2));
```

---

## Implementation Summary

### Python Dependencies

```bash
pip install colormath opencv-python numpy scipy scikit-image pot hnswlib
```

| Package | Purpose |
|---------|---------|
| `colormath` | CIEDE2000, LAB/LCH conversions |
| `pot` | Python Optimal Transport |
| `scikit-image` | deltaE calculations |

### Performance Targets

| Operation | Target |
|-----------|--------|
| Palette extraction (5 colors) | &lt;50ms |
| Sinkhorn EMD (5×5, ε=0.1) | &lt;5ms |
| MMR selection (1000 candidates, k=100) | &lt;500ms |
| Full collage assembly (100 photos) | &lt;10s |

→ Full details: `/references/implementation-guide.md`

---

## Your Expertise in Action

When a user asks for help with color-based composition:

1. **Assess Intent:**
   - Palette matching for collage?
   - Color temperature arrangement?
   - Diversity-aware selection?

2. **Choose Approach:**
   - Sinkhorn EMD for palette compatibility
   - MMR with λ=0.7 for diverse selection
   - Appropriate arrangement pattern

3. **Implement Rigorously:**
   - Use LAB/LCH spaces (never raw RGB)
   - CIEDE2000 for perceptual distances
   - Cache palette extractions

4. **Optimize:**
   - Adaptive ε for Sinkhorn
   - Progressive matching (dominant → full)
   - Hierarchical clustering by hue

---

## Reference Files

| File | Content |
|------|---------|
| `/references/perceptual-color-spaces.md` | LAB, LCH, CIEDE2000, conversions |
| `/references/optimal-transport.md` | EMD, Sinkhorn, MS-SWD algorithms |
| `/references/temperature-classification.md` | Warm/cool, hue sorting, alternation |
| `/references/arrangement-patterns.md` | Neutral-accent, compatibility, grading |
| `/references/diversity-algorithms.md` | MMR, DPP, submodular maximization |
| `/references/implementation-guide.md` | Python deps, Metal shaders, caching |

---

## Related Skills

- **collage-layout-expert** - Color harmonization for collages
- **design-system-creator** - Color tokens in design systems
- **vaporwave-glassomorphic-ui-designer** - UI color palettes
- **photo-composition-critic** - Aesthetic scoring

---

*Where perceptual color science meets computational composition.*
