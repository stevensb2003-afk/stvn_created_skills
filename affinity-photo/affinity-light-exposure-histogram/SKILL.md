---
name: affinity-light-exposure-histogram
description: Use when evaluating a shot's exposure in Affinity by Canva (or in-camera/post-processing) — computes real RGB & Luminance histograms from 8-bit/16-bit Affinity pixel buffers via MCP, detects per-channel highlight/shadow clipping, evaluates ETTR, and applies automated RAW DevelopNode or Live Adjustment recovery.
source: 'Reichmann, Michael. "Exposing to the Right" (luminous-landscape.com, 2003); Cambridge in Colour, "Histograms" (cambridgeincolour.com); Affinity by Canva 3.3.x JavaScript SDK'
tags: [exposure, affinity, histogram, post-processing, raw, ettr, clipping-recovery]
verified: true
---

# Review Histogram for Exposure & Auto-Recover in Affinity by Canva

Read the RGB & Luminance histogram rather than relying on visual guesswork to make accurate exposure judgments, detect single-channel clipping, and recover dynamic range in 16-bit RAW (`DevelopNode`) or raster layers directly in **Affinity by Canva** via MCP (`execute_script`).

## Why This Is Best Practice

**Adopted by:** Universal in professional RAW workflow. Michael Reichmann's 2003 "Expose to the Right" article popularized histogram-based exposure for digital photography; the technique is now standard in Adobe Lightroom's documentation and all major RAW processors.

**Impact:** LCD screens lie — they look brighter or darker depending on ambient light. The histogram is always accurate. Photographers who check the histogram recover more shadow detail in post and avoid unrecoverable blown highlights on critical shots.

**Why best:** A RAW file stores more data in the brighter stops. Systematic histogram reading enables "ETTR" (expose to the right) — the practice of exposing as brightly as possible without clipping, then pulling down in post to maximize dynamic range and minimize noise.

## Steps

### Step 1: Enable the histogram in-camera

- Most cameras: **Info** or **Disp** button while reviewing an image cycles through overlay modes
- Enable **RGB histogram** (separate channels) if available — better than luminosity-only for detecting channel clipping
- Enable **highlight alert / "blinkies"** — overexposed areas flash in playback

### Step 2: Read the histogram shape

The x-axis = brightness (pure black left → pure white right). The y-axis = number of pixels at each brightness level.

```
Correct (normal scene):
     ▄▄▄
   ▄▄   ▄▄
  ▄        ▄
 ▄          ▄
|            |
0            255

Underexposed (left-heavy):
▄▄▄
▄   ▄
▄     ▄
▄       ▄
|            |
0            255

Overexposed / blown highlights (right clipped):
                 ▄▄▄▄▄▄
           ▄▄▄▄▄      |
      ▄▄▄▄▄             |
|                        |
0                       255  ← spike at right wall = clipped
```

### Step 3: Identify clipping

**Highlight clipping** (right wall): Data is permanently lost — pixels record as pure white with no color information. In RAW, slight clipping in 1–2 channels may be recoverable; all-3-channels blown is unrecoverable.

**Shadow clipping** (left wall): Pixels record as pure black. In RAW, shadows are recoverable up to 3–4 stops with noise penalty. Shadow clipping is less critical than highlight clipping.

Action on clipping:
- Right clipped on critical subject (skin, bright dress): reduce exposure by 1/3–1 stop, reshoot
- Left clipped on intentional dark background: acceptable
- Both walls clipped: scene has contrast beyond sensor range — use fill flash, HDR, or reframe

### Step 4: Apply ETTR (Expose to the Right)

ETTR = push exposure as far right as possible without clipping highlights. This technique maximizes signal-to-noise ratio in the RAW file because the brightest stop contains 50% of all digital values.

1. Shoot in RAW (not JPEG — JPEG clips before the RAW does)
2. Raise exposure until the histogram touches the right wall without overflowing it
3. In post, use the Exposure slider to bring brightness back to natural look
4. Result: noticeably cleaner shadows than if you had exposed for "correct" in-camera metering

**Do not apply ETTR for:** JPEGs, fast-moving scenes with no time to chimp, night sky (stars clip), deliberate high-contrast artistic choices.

### Step 5: Use RGB channels to detect color clipping

On an RGB histogram, if the Red channel clips while Green and Blue don't, you have blown reds (common with red flowers, warning lights). Adjust white balance or reduce exposure to recover.

Cameras that show only luminosity histogram can miss channel-specific clipping — a single-channel tool is less reliable.

---

## Affinity by Canva MCP Execution: Live RGB/Luminance Histogram Analyzer & Clipping Recovery (`execute_script`)

### 1. Mandatory Session Invariants
- Always call `read_sdk_documentation_topic({"filename": "preamble"})` once per session before calling `execute_script`.
- Protect user files (`doc.saveAs(...)` to Desktop before editing).
- After applying exposure/highlight/shadow recovery, verify visually with `render_spread({"document_session_uuid": doc.sessionUuid, "spread_index": 0})`.

### 2. Affinity Exposure & Clipping SDK Mapping

| Diagnostic / Action | Affinity SDK API (`/nodes.js` & `affinity:dom`) | Notes & Valid Ranges |
|---|---|---|
| **RAW Clipping Overlay Flags** | `DevelopParameters`: `p.showClippedHighlights`, `p.showClippedShadows`, `p.showClippedTones` (`bool`) | Available on 16-bit RAW `DevelopNode` before `doc.rasteriseObjects(...)`. |
| **RAW Exposure & Endpoint Recovery** | `DevelopParameters`: `p.exposureEnabled = true`, `p.exposure`, `p.blackpoint`, `p.whitepoint`, `p.shadowsHighlightsEnabled = true`, `p.shadowsIntensity`, `p.highlightsIntensity` | Commit with `doc.executeCommand(DocumentCommand.createSetDevelopParameters(doc.selection, p))`. |
| **Live Exposure Adjustment** | `ExposureAdjustmentParameters`: `exposure` in `[-20.0, 20.0]` | Normalizes ETTR captures (`exposure: -0.35` to `-1.2`) or lifts underexposed frames. |
| **Live Shadows / Highlights Recovery** | `ShadowsHighlightsAdjustmentParameters` (`shadows`, `highlights` in `[-2.0, 2.0]`) or `ShadowsHighlightsFilterParameters` (`version = 1` / `ShadowsHighlightsVersion.V16`, `shadowsStrength`, `highlightsStrength`, `shadowsRange`, `highlightsRange`) | Use `ShadowsHighlightsAdjustment` for fast tonal recovery, or `ShadowsHighlightsFilter` (`V16`) for radius-controlled local recovery. |
| **Black / White Point Anchoring (`Levels`)** | `LevelsAdjustmentParameters`: `masterParameters` (`blackLevel`, `whiteLevel`, `outputBlackLevel`, `outputWhiteLevel` in `[0.0, 1.0]`, `gamma` in `[0.0, 2.0]`) | Pass `ColourSpaceType.RGB` from `'affinity:colours'` to `LevelsAdjustmentRasterNodeDefinition.create(params, ColourSpaceType.RGB)`. |

### 3. Executable Script: Compute 16-Bin RGB + Luminance Histogram, Detect Channel Clipping & Auto-Recover in Affinity

Run this synchronous CommonJS script via `execute_script`. Set `AUTO_RECOVER = true` to automatically add non-destructive `ExposureAdjustment`, `ShadowsHighlightsAdjustment`, and `LevelsAdjustment` layers tailored to the measured histogram percentiles (`P01`, `P50`, `P99`) and per-channel clipping!

```js
const { Document } = require('/document.js');
const { AddChildNodesCommandBuilder, InsertionMode } = require('/commands.js');
const { NodeChildType } = require('affinity:dom');
const { ColourSpaceType } = require('affinity:colours');
const { RasterFormat } = require('/rasterobject.js');
const Nodes = require('/nodes.js');

const doc = Document.current;
const spread = doc.currentSpread || doc.spreads[0];
const baseLayer = [...spread.children].find(n => n.isRasterNode || n.rasterInterface);
if (!baseLayer) throw new Error('No raster layer found (if RAW DevelopNode, rasterise or inspect after develop)');

const AUTO_RECOVER = false; // Set true to auto-insert recovery adjustment layers

const ri = baseLayer.rasterInterface;
const W = ri.width, H = ri.height, fmt = ri.format;
const buf = ri.createCompatibleBuffer(true);
const is16 = fmt.value === RasterFormat.RGBA16.value;
const arr = is16 ? new Uint16Array(buf.buffer) : new Uint8Array(buf.buffer);
const denom = is16 ? 65535.0 : 255.0;
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

const BINS = 16;
const histY = new Array(BINS).fill(0);
const histR = new Array(BINS).fill(0);
const histG = new Array(BINS).fill(0);
const histB = new Array(BINS).fill(0);
const fineY = new Array(256).fill(0);

let clipHighY = 0, clipLowY = 0;
let clipHighR = 0, clipHighG = 0, clipHighB = 0;
let clipLowR = 0, clipLowG = 0, clipLowB = 0;
let sumY = 0, sumY2 = 0, total = 0;

const step = Math.max(1, Math.floor(Math.sqrt((W * H) / 12000)));

for (let y = 0; y < H; y += step) {
  for (let x = 0; x < W; x += step) {
    const idx = (y * W + x) * 4;
    const r = arr[idx] / denom;
    const g = arr[idx + 1] / denom;
    const b = arr[idx + 2] / denom;
    const luma = 0.2126 * r + 0.7152 * g + 0.0722 * b;

    sumY += luma;
    sumY2 += luma * luma;
    total++;

    histY[Math.min(BINS - 1, Math.floor(luma * BINS))]++;
    histR[Math.min(BINS - 1, Math.floor(r * BINS))]++;
    histG[Math.min(BINS - 1, Math.floor(g * BINS))]++;
    histB[Math.min(BINS - 1, Math.floor(b * BINS))]++;
    fineY[Math.min(255, Math.floor(luma * 255))]++;

    if (luma >= 0.985) clipHighY++;
    if (luma <= 0.015) clipLowY++;
    if (r >= 0.99) clipHighR++;
    if (g >= 0.99) clipHighG++;
    if (b >= 0.99) clipHighB++;
    if (r <= 0.01) clipLowR++;
    if (g <= 0.01) clipLowG++;
    if (b <= 0.01) clipLowB++;
  }
}

function percentile(p) {
  const target = total * p;
  let acc = 0;
  for (let i = 0; i < 256; i++) {
    acc += fineY[i];
    if (acc >= target) return Math.round((i / 255.0) * 1000) / 1000;
  }
  return 1.0;
}

const meanY = sumY / total;
const stdY = Math.sqrt(Math.max(0, sumY2 / total - meanY * meanY));
const p01 = percentile(0.01), p05 = percentile(0.05), p50 = percentile(0.50), p95 = percentile(0.95), p99 = percentile(0.99);
const pct = c => Math.round((c / total) * 10000) / 100;
const dynamicRangeStops = Math.round(Math.log2(Math.max(p99, 0.001) / Math.max(p01, 0.002)) * 100) / 100;

let diagnosis = 'Balanced exposure';
if (pct(clipHighY) > 1.5 || Math.max(pct(clipHighR), pct(clipHighG), pct(clipHighB)) > 3.0) {
  diagnosis = 'Highlight clipping detected (right wall spike / single-channel blow-out)';
} else if (p50 > 0.65 && pct(clipHighY) <= 1.5) {
  diagnosis = 'ETTR / High-Key (right-shifted without severe clipping — pull exposure down in post for clean shadows)';
} else if (p50 < 0.25 || pct(clipLowY) > 12.0) {
  diagnosis = 'Underexposed / Left-heavy (shadow recovery needed)';
} else if (p99 - p01 < 0.45) {
  diagnosis = 'Low-contrast / Narrow tonal range (stretch blackLevel & whiteLevel in Levels)';
}

const maxBin = Math.max(...histY, 1);
const sparkChars = ' ▂▃▄▅▆▇█';
const asciiSparkline = histY.map(v => sparkChars[Math.min(7, Math.floor((v / maxBin) * 7.99))]).join('');

const appliedFixes = [];
if (AUTO_RECOVER) {
  function addTopNode(def, desc) {
    def.userDescription = desc;
    const b = AddChildNodesCommandBuilder.create();
    b.setInsertionMode(InsertionMode.Top);
    b.addNode(def);
    doc.executeCommand(b.createCommand(true, NodeChildType.Main));
    return doc.selection.firstNode;
  }

  // 1) Exposure shift if median is too dark (<0.32) or ETTR-bright (>0.64)
  if (p50 < 0.32 || p50 > 0.64) {
    const expShift = clamp((0.46 - p50) * 1.8, -1.5, 1.5);
    const exP = Nodes.ExposureAdjustmentParameters.create();
    exP.exposure = expShift;
    addTopNode(Nodes.ExposureAdjustmentRasterNodeDefinition.create(exP), 'AutoHist_Exposure');
    appliedFixes.push({ layer: 'AutoHist_Exposure', exposure: Math.round(expShift * 100) / 100 });
  }

  // 2) Shadow / Highlight recovery if walls are stressed
  const needHighRec = p99 > 0.96 || Math.max(pct(clipHighR), pct(clipHighG), pct(clipHighB)) > 1.0;
  const needShadRec = p05 < 0.08 || pct(clipLowY) > 4.0;
  if (needHighRec || needShadRec) {
    const shP = Nodes.ShadowsHighlightsAdjustmentParameters.create();
    shP.shadows = needShadRec ? 0.45 : 0.0;
    shP.highlights = needHighRec ? -0.45 : 0.0;
    addTopNode(Nodes.ShadowsHighlightsAdjustmentRasterNodeDefinition.create(shP), 'AutoHist_ShadowsHighlights');
    appliedFixes.push({ layer: 'AutoHist_ShadowsHighlights', shadows: shP.shadows, highlights: shP.highlights });
  }

  // 3) Levels endpoint stretch if tonal range is flat (p01 > 0.06 or p99 < 0.90)
  if (p01 > 0.06 || p99 < 0.90) {
    const lvP = Nodes.LevelsAdjustmentParameters.create();
    lvP.masterParameters.blackLevel = p01 > 0.06 ? clamp(p01 - 0.02, 0, 0.20) : 0.0;
    lvP.masterParameters.whiteLevel = p99 < 0.90 ? clamp(p99 + 0.03, 0.78, 1.0) : 1.0;
    addTopNode(Nodes.LevelsAdjustmentRasterNodeDefinition.create(lvP, ColourSpaceType.RGB), 'AutoHist_LevelsEndpoints');
    appliedFixes.push({
      layer: 'AutoHist_LevelsEndpoints',
      blackLevel: lvP.masterParameters.blackLevel,
      whiteLevel: lvP.masterParameters.whiteLevel
    });
  }
}

console.log(JSON.stringify({
  title: doc.title,
  format: fmt.key,
  asciiHistogram16Bin: `|${asciiSparkline}|`,
  bins16: { luma: histY, red: histR, green: histG, blue: histB },
  stats: {
    meanY: Math.round(meanY * 1000) / 1000,
    stdY: Math.round(stdY * 1000) / 1000,
    percentiles: { p01, p05, p50, p95, p99 },
    dynamicRangeStops,
  },
  clippingPct: {
    lumaHighlights: pct(clipHighY),
    lumaShadows: pct(clipLowY),
    perChannelHighlights: { R: pct(clipHighR), G: pct(clipHighG), B: pct(clipHighB) },
    perChannelShadows: { R: pct(clipLowR), G: pct(clipLowG), B: pct(clipLowB) },
  },
  diagnosis,
  appliedFixes,
}, null, 2));
```

## Rules

- Trust the histogram over the LCD in all lighting conditions
- Highlight clipping on the subject is a reshoot; clipping in unimportant sky or speculars is acceptable
- ETTR works only in RAW — never push JPEG exposure to the right
- One stop of underexposure in RAW adds ~2× the noise compared to correct exposure; ETTR reduces this
- Check the histogram immediately after the first frame of any new scene or lighting change

## Common Mistakes

**"Chimping" off the LCD:** The LCD misleads in bright sun (looks dark) and at night (looks bright). Histograms are environment-independent.

**Treating any right-leaning histogram as "overexposed":** A high-key scene (white dress on white background) naturally produces a right-heavy histogram. Context determines correct exposure, not a centered bell curve.

**Ignoring channel clipping:** A clean luminosity histogram can still have a blown red channel. Use RGB histograms or enable per-channel blinkies.

**Correcting underexposure in JPEG:** Pulling shadows up in a JPEG reveals banding and noise. The fix must happen before the shutter.

## When NOT to Use

- Studio with controlled, reproducible light: set exposure once with a grey card or incident meter, no need to chimp each frame
- Video production: waveform monitor is more precise than a histogram for exposure evaluation
