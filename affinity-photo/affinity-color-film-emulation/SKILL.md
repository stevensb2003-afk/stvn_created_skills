---
name: affinity-color-film-emulation
description: "Grade photographs toward analog film stocks (Kodak Vision3 500T/250D, Fujifilm Eterna 500, Kodak Ektachrome 100, Ilford Delta 3200, CineStill 800T) and cinematic looks (Teal & Orange, Bleach Bypass, Kodak Gold, Documentary) directly in Affinity by Canva via MCP."
version: 2.0.0
author: 0xzgbot, Hermes Agent (Merged with Affinity by Canva 3.3.x MCP SDK)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [post-production, affinity, film-emulation, media, cinematic, color-grading]
    category: post-production
---

# SKILL: Color Grading & Film Emulation (Affinity by Canva MCP Edition)
## Version: 2.0 | Post-Production, Look Development & Native Affinity SDK Presets

---

### DESCRIPTION
Mastery of cinematic color science and analog film emulation for both real photography (RAW/`.af`/JPEG) in **Affinity by Canva** and AI-generated imagery. This skill bridges the gap between raw camera/render output and finished cinematic film looks by encoding the vocabulary of professional color grading — film stock characteristics, tonal toe/shoulder curves, split toning, halation bloom, and 16mm/35mm grain — directly into non-destructive **Affinity Live Adjustment & Filter Layers** via `execute_script`.

---

### TECHNICAL PARAMETERS

**The 5-Pillar Color System:**
- **Primary Palette:** 60% of frame — sets emotional temperature
- **Secondary Palette:** 30% of frame — provides contrast and depth
- **Accent Color:** 10% of frame — draws eye, punctuates story
- **Shadow Tint:** Color cast in blacks (cool = mystery, warm = nostalgia)
- **Highlight Roll-Off:** How bright areas transition to white (hard = digital, soft = film)

**Film Stock Emulation Lookup & Affinity Layer Mapping:**

| Film Stock | Color Character | Shadow Tint | Highlight Roll-Off | Affinity SDK Recipe Summary | Best For |
|------------|----------------|-------------|-------------------|-----------------------------|----------|
| **Kodak Vision3 500T** (`vision3_500t`) | Warm highlights, cool shadows, wide latitude | Cool blue-black | Soft, creamy (`y_max = 0.93`) | Lifted toe `(0, 0.04)`, soft shoulder `(1, 0.93)`; `SplitToning` shadows `215°` (`0.16`), highlights `40°` (`0.14`); `ColourBalance` cool shadows / warm highs; fine 35mm `AddNoiseFilter` (`0.04`) | Night interiors, moody drama |
| **Kodak Vision3 250D** (`vision3_250d`) | Neutral daylight, rich saturation, tight grain | Neutral warm black | Moderate (`y_max = 0.96`) | Clean S-curve `(0, 0.02) -> (1, 0.96)`; `Vibrance` `+0.20`; `SelectiveColour` rich reds/yellows & natural greens; ultra-fine grain (`0.025`) | Day exteriors, commercial, Kodak Gold nostalgia |
| **Fujifilm Eterna 500** (`fuji_eterna_500`) | Creamy highlights, pastel shadows, organic grain | Warm brown-black | Very soft (`y_max = 0.90`) | Low-contrast logarithmic curve `(0, 0.065) -> (1, 0.90)`; `HSLShift` greens shifted toward cyan/sage, muted saturation `-0.12`; warm brown `ColourBalance.Shadows`; soft grain (`0.035`) | Romance, nostalgia, golden age |
| **Kodak Ektachrome 100** (`ektachrome_100`) | Saturated, punchy reds and greens, high contrast | Cool neutral | Hard clip (`y_max = 0.99`) | Steep slide-film S-curve `(0.04, 0.0) -> (0.96, 0.99)`; `Vibrance` `+0.22, saturation: +0.10`; `SelectiveColour` deep cyans/blues & punchy reds; minimal reversal grain (`0.02`) | Fashion, pop, 1970s throwback |
| **Ilford Delta 3200** (`ilford_delta_3200`) | Aggressive grain, high contrast, pushed B&W | Pure/pushed black | Hard (`y_max = 0.98`) | `BlackAndWhiteAdjustment` (`red: 1.35, yellow: 1.45, green: 0.70, blue: -0.45`); aggressive S-curve; `ClarityFilter` `+0.24`; heavy monochromatic `AddNoiseFilter` (`intensity: 0.16, isMonochromatic: true`) | Documentary, gritty realism |
| **CineStill 800T** (`cinestill_800t`) | Tungsten balanced, halation bloom in highlights | Deep blue-teal black | Red/amber blooming | Tungsten `WhiteBalance` (`-0.12`); `SplitToning` shadows `210°` (`0.22`), highlights `22°` (`0.20`); live **`BloomFilter`** (`highlightBlend: 0.45, colour: 0.75, method: BloomMethod.Bright`) for red/amber halation; 35mm grain (`0.055`) | Neon nights, music videos, bars |

**Tonal Curve Descriptors (Translated to `CurvesAdjustmentParameters.masterSpline`):**
- **S-Curve:** `(0.0, 0.0) -> (0.25, 0.18) -> (0.50, 0.50) -> (0.75, 0.82) -> (1.0, 1.0)` — Increased contrast, cinematic punch
- **Linear:** `(0.0, 0.0) -> (1.0, 1.0)` — Flat, log-like, maximum latitude for grading
- **Lifted Blacks (Film Toe):** `(0.0, 0.055) -> (0.22, 0.19)` — Filmic shadow fade, vintage print feel
- **Crushed Blacks:** `(0.0, 0.0) -> (0.07, 0.0) -> (0.25, 0.16)` — Deep shadows, high contrast
- **Soft Highlights (Film Shoulder):** `(0.78, 0.82) -> (1.0, 0.91)` — Gentle analog highlight roll-off
- **Hard Clip:** `(0.93, 1.0) -> (1.0, 1.0)` — Digital/reversal precision, sharp edge at white point

**Color Temperature & Look Grading:**
- **Day-for-Night (American):** `ExposureAdjustment` `-1.4`, `WhiteBalance` `-0.45`, desaturate reds/yellows, crush shadows
- **Teal & Orange (`teal_orange`):** Push shadows toward cyan/teal (`195°`), highlights/skin toward warm amber (`35°`)
- **Bleach Bypass (`bleach_bypass`):** Desaturate `-0.42`, aggressive S-curve, metallic `ClarityFilter` `+0.30`, pushed 35mm grain (`0.09`)
- **Cross-Process (`cross_process`):** Per-channel RGB curves (`0=R, 1=G, 2=B`) + magenta shadows (`315°`) & yellow-green highlights (`85°`)
- **Desaturated Documentary (`documentary_16mm`):** `Vibrance` `saturation: -0.28, vibrance: +0.08` (protects skin), lifted blacks `(0, 0.05)`, 16mm grain (`0.065`)

---

### AFFINITY BY CANVA MCP EXECUTION: FILM EMULATION ENGINE (`execute_script`)

#### 1. Mandatory Session & Safety Rules
1. Always call `read_sdk_documentation_topic({"filename": "preamble"})` once per session before running `execute_script`.
2. Protect user documents: save a working copy to Desktop (`doc.saveAs(...)`) or write to `out_af/` before applying presets. Never call `createDeleteSelection` on existing adjustment layers (update in-place or hide+group into `notInUse`).
3. Always inspect the result via `render_spread({"document_session_uuid": doc.sessionUuid, "spread_index": 0})`.

#### 2. Complete Affinity Film Stock & Look Emulation Script
Run this self-contained CommonJS script in `execute_script`. Change `PRESET_NAME` to any of:
`'vision3_500t'`, `'vision3_250d'`, `'fuji_eterna_500'`, `'ektachrome_100'`, `'ilford_delta_3200'`, `'cinestill_800t'`, `'teal_orange'`, `'bleach_bypass'`, `'documentary_16mm'`.

```js
const { Document } = require('/document.js');
const { AddChildNodesCommandBuilder, InsertionMode } = require('/commands.js');
const { NodeChildType, TonalRangeType, SelectiveColour, BloomMethod, AddNoiseType } = require('affinity:dom');
const { ColourSpaceType } = require('affinity:colours');
const Nodes = require('/nodes.js');

const doc = Document.current;
const spread = doc.currentSpread || doc.spreads[0];
const deg = d => (d * Math.PI) / 180.0;

// Pick the target film stock or cinematic grade:
const PRESET_NAME = 'vision3_500t';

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

function addSplitTone(shDeg, shSat, hiDeg, hiSat, balance, desc) {
  const st = Nodes.SplitToningAdjustmentParameters.create();
  st.shadowsHue = deg(shDeg);
  st.shadowsSaturation = shSat;
  st.highlightsHue = deg(hiDeg);
  st.highlightsSaturation = hiSat;
  st.balance = balance;
  return addTopNode(Nodes.SplitToningAdjustmentRasterNodeDefinition.create(st), desc);
}

function addColourBalance(sh, mid, hi, desc) {
  const cb = Nodes.ColourBalanceAdjustmentParameters.create();
  cb.preserveLuminosity = true;
  if (sh) cb.setValues(TonalRangeType.Shadows, sh);
  if (mid) cb.setValues(TonalRangeType.Midtones, mid);
  if (hi) cb.setValues(TonalRangeType.Highlights, hi);
  return addTopNode(Nodes.ColourBalanceAdjustmentRasterNodeDefinition.create(cb), desc);
}

function addFilmGrain(intensity, mono, desc) {
  const np = Nodes.AddNoiseFilterParameters.create();
  np.intensity = intensity;
  np.isMonochromatic = mono;
  np.noiseType = AddNoiseType.Gaussian;
  return addTopNode(Nodes.AddNoiseFilterRasterNodeDefinition.create(np), desc);
}

function applyFilmPreset(preset) {
  switch (preset) {
    case 'vision3_500t': {
      // Kodak Vision3 500T: Cool blue-black shadow tint, creamy highlight roll-off, rich color
      addCurve([[0.0, 0.042], [0.22, 0.18], [0.50, 0.51], [0.78, 0.83], [1.0, 0.93]], 'Film_Curve_Vision3_500T');
      addColourBalance(
        { cyanRed: -0.10, magentaGreen: -0.02, yellowBlue: 0.14 },  // Cool blue-black shadows
        { cyanRed: 0.04, magentaGreen: 0.0, yellowBlue: -0.05 },    // Warm midtones
        { cyanRed: 0.10, magentaGreen: 0.03, yellowBlue: -0.12 },   // Creamy tungsten highlights
        'Film_CB_Vision3_500T'
      );
      addSplitTone(218, 0.16, 38, 0.14, 0.48, 'Film_Split_Vision3_500T');
      addFilmGrain(0.04, true, 'Film_Grain_35mm_500T');
      break;
    }
    case 'vision3_250d': {
      // Kodak Vision3 250D / Kodak Gold Nostalgia: Warm brown-black shadows, golden roll-off
      addCurve([[0.0, 0.028], [0.24, 0.20], [0.50, 0.52], [0.78, 0.85], [1.0, 0.95]], 'Film_Curve_Vision3_250D');
      addColourBalance(
        { cyanRed: 0.08, magentaGreen: -0.03, yellowBlue: -0.10 },  // Warm brown-black shadows
        { cyanRed: 0.07, magentaGreen: 0.01, yellowBlue: -0.09 },   // Golden daylight midtones
        { cyanRed: 0.09, magentaGreen: 0.04, yellowBlue: -0.14 },   // Golden highlight roll-off
        'Film_CB_Vision3_250D'
      );
      const vp = Nodes.VibranceAdjustmentParameters.create();
      vp.vibrance = 0.20;
      vp.saturation = 0.04;
      addTopNode(Nodes.VibranceAdjustmentRasterNodeDefinition.create(vp), 'Film_Vib_Vision3_250D');
      addFilmGrain(0.028, true, 'Film_Grain_35mm_250D');
      break;
    }
    case 'fuji_eterna_500': {
      // Fujifilm Eterna 500: Very soft highlights, pastel shadows, sage greens
      addCurve([[0.0, 0.065], [0.25, 0.24], [0.50, 0.51], [0.75, 0.78], [1.0, 0.90]], 'Film_Curve_FujiEterna500');
      const hsl = Nodes.HSLShiftAdjustmentParameters.create();
      // Shift Greens (ch 2) toward cyan-sage & soften saturation
      hsl.setChannelParameters(2, { hueShift: deg(14), saturationShift: -0.16, luminosityShift: -0.04 });
      // Soften Reds/Oranges (ch 0) for pastel skin
      hsl.setChannelParameters(0, { hueShift: deg(4), saturationShift: -0.08, luminosityShift: 0.05 });
      addTopNode(Nodes.HSLShiftAdjustmentRasterNodeDefinition.create(hsl), 'Film_HSL_FujiEterna500');
      addColourBalance(
        { cyanRed: 0.06, magentaGreen: 0.02, yellowBlue: -0.08 },
        { cyanRed: 0.02, magentaGreen: 0.03, yellowBlue: -0.04 },
        { cyanRed: 0.08, magentaGreen: 0.02, yellowBlue: -0.10 },
        'Film_CB_FujiEterna500'
      );
      addFilmGrain(0.035, true, 'Film_Grain_35mm_Eterna');
      break;
    }
    case 'ektachrome_100': {
      // Kodak Ektachrome 100: High-contrast reversal slide film, punchy reds/blues, hard clip
      addCurve([[0.0, 0.0], [0.05, 0.01], [0.25, 0.17], [0.50, 0.50], [0.76, 0.86], [0.97, 0.99], [1.0, 1.0]], 'Film_Curve_Ektachrome100');
      const sc = Nodes.SelectiveColourAdjustmentParameters.create();
      sc.isRelative = true;
      sc.setWeights(SelectiveColour.Reds, { cyanWeight: -0.25, magentaWeight: 0.15, yellowWeight: 0.18, blackWeight: 0.05 });
      sc.setWeights(SelectiveColour.Greens, { cyanWeight: 0.15, magentaWeight: -0.20, yellowWeight: 0.10, blackWeight: 0.08 });
      sc.setWeights(SelectiveColour.Blues, { cyanWeight: 0.20, magentaWeight: 0.08, yellowWeight: -0.25, blackWeight: 0.10 });
      addTopNode(Nodes.SelectiveColourAdjustmentRasterNodeDefinition.create(sc), 'Film_SC_Ektachrome100');
      const vp = Nodes.VibranceAdjustmentParameters.create();
      vp.vibrance = 0.22;
      vp.saturation = 0.08;
      addTopNode(Nodes.VibranceAdjustmentRasterNodeDefinition.create(vp), 'Film_Vib_Ektachrome100');
      addFilmGrain(0.02, true, 'Film_Grain_Ektachrome100');
      break;
    }
    case 'ilford_delta_3200': {
      // Ilford Delta 3200: High-contrast pushed B&W, aggressive grain
      const bw = Nodes.BlackAndWhiteAdjustmentParameters.create();
      bw.red = 1.35;
      bw.yellow = 1.45;
      bw.green = 0.75;
      bw.cyan = -0.20;
      bw.blue = -0.45;
      bw.magenta = 1.10;
      addTopNode(Nodes.BlackAndWhiteAdjustmentRasterNodeDefinition.create(bw), 'Film_BW_IlfordDelta3200');
      addCurve([[0.0, 0.0], [0.06, 0.01], [0.25, 0.16], [0.50, 0.52], [0.78, 0.87], [1.0, 0.98]], 'Film_Curve_IlfordDelta3200');
      const cl = Nodes.ClarityFilterParameters.create();
      cl.strength = 0.25;
      addTopNode(Nodes.ClarityFilterRasterNodeDefinition.create(cl), 'Film_Clarity_IlfordDelta3200');
      addFilmGrain(0.16, true, 'Film_Grain_Pushed35mm_Delta3200');
      break;
    }
    case 'cinestill_800t': {
      // CineStill 800T: Tungsten balance, deep blue-black shadows, red/orange halation bloom
      const wb = Nodes.WhiteBalanceAdjustmentParameters.create();
      wb.whiteBalance = -0.10;
      wb.tint = 0.04;
      addTopNode(Nodes.WhiteBalanceAdjustmentRasterNodeDefinition.create(wb), 'Film_WB_CineStill800T');
      addCurve([[0.0, 0.035], [0.22, 0.17], [0.50, 0.50], [0.78, 0.84], [1.0, 0.95]], 'Film_Curve_CineStill800T');
      addSplitTone(212, 0.22, 20, 0.20, 0.46, 'Film_Split_CineStill800T');
      // Halation Bloom Filter
      const bl = Nodes.BloomFilterParameters.create();
      bl.highlightBlend = 0.42;
      bl.midtoneBlend = 0.10;
      bl.shadowBlend = 0.0;
      bl.colour = 0.78;
      bl.isStrong = false;
      bl.method = BloomMethod.Bright;
      addTopNode(Nodes.BloomFilterRasterNodeDefinition.create(bl), 'Film_HalationBloom_CineStill800T');
      addFilmGrain(0.055, true, 'Film_Grain_35mm_CineStill800T');
      break;
    }
    case 'teal_orange': {
      // Blockbuster Teal & Orange: Cyan-teal shadows (#0A4F5C), warm amber skin (#D4A373)
      addCurve([[0.0, 0.03], [0.24, 0.18], [0.50, 0.50], [0.76, 0.83], [1.0, 0.95]], 'Look_Curve_TealOrange');
      addSplitTone(194, 0.24, 34, 0.18, 0.50, 'Look_Split_TealOrange');
      addColourBalance(
        { cyanRed: -0.18, magentaGreen: -0.02, yellowBlue: 0.16 },
        { cyanRed: 0.06, magentaGreen: 0.0, yellowBlue: -0.06 },
        { cyanRed: 0.12, magentaGreen: 0.02, yellowBlue: -0.14 },
        'Look_CB_TealOrange'
      );
      const vp = Nodes.VibranceAdjustmentParameters.create();
      vp.vibrance = 0.18;
      vp.saturation = -0.08;
      addTopNode(Nodes.VibranceAdjustmentRasterNodeDefinition.create(vp), 'Look_Vib_TealOrange');
      addFilmGrain(0.03, true, 'Look_Grain_TealOrange');
      break;
    }
    case 'bleach_bypass': {
      // Bleach Bypass War Look: -40% saturation, aggressive S-curve, crushed metallic shadows, heavy grain
      const vp = Nodes.VibranceAdjustmentParameters.create();
      vp.vibrance = -0.15;
      vp.saturation = -0.42;
      addTopNode(Nodes.VibranceAdjustmentRasterNodeDefinition.create(vp), 'Look_Desat_BleachBypass');
      addCurve([[0.0, 0.0], [0.08, 0.01], [0.26, 0.15], [0.50, 0.50], [0.74, 0.86], [0.95, 0.99], [1.0, 1.0]], 'Look_Curve_BleachBypass');
      addColourBalance(
        { cyanRed: -0.08, magentaGreen: 0.02, yellowBlue: 0.10 },
        { cyanRed: -0.04, magentaGreen: 0.02, yellowBlue: 0.05 },
        { cyanRed: 0.04, magentaGreen: 0.02, yellowBlue: -0.04 },
        'Look_CB_BleachBypass'
      );
      const cl = Nodes.ClarityFilterParameters.create();
      cl.strength = 0.30;
      addTopNode(Nodes.ClarityFilterRasterNodeDefinition.create(cl), 'Look_Clarity_BleachBypass');
      addFilmGrain(0.095, true, 'Look_Grain_BleachBypass');
      break;
    }
    case 'documentary_16mm': {
      // Desaturated Documentary: -28% saturation, preserved skin via vibrance, lifted blacks, 16mm grain
      addCurve([[0.0, 0.055], [0.25, 0.23], [0.50, 0.50], [0.78, 0.80], [1.0, 0.93]], 'Look_Curve_Documentary16mm');
      const vp = Nodes.VibranceAdjustmentParameters.create();
      vp.vibrance = 0.10;
      vp.saturation = -0.28;
      addTopNode(Nodes.VibranceAdjustmentRasterNodeDefinition.create(vp), 'Look_Vib_Documentary16mm');
      addFilmGrain(0.068, true, 'Look_Grain_16mm_Documentary');
      break;
    }
    default:
      throw new Error('Unknown film preset: ' + preset);
  }
}

applyFilmPreset(PRESET_NAME);

console.log(JSON.stringify({
  sessionUuid: doc.sessionUuid,
  appliedPreset: PRESET_NAME,
  layers: [...spread.children].map(n => ({ type: n.constructor.name, desc: n.description }))
}));
```

---

### PROMPT ARCHITECTURE (For Generative / Canva AI Calls)

**Core Prompt Template:**
```
Cinematic color grading, [film stock emulation] color science,
[shadow tint] in dark areas, [highlight roll-off] in bright areas,
[tonal curve] contrast profile, [color temperature] overall cast,
[saturation level] color intensity, [specific look: teal-orange / bleach-bypass / cross-process],
unified color identity across sequence, professional post-production look,
[grain level] film grain texture
```

**Negative Prompts (SDXL/z_image):**
```
uncorrected color, inconsistent white balance, oversaturated neon, flat log look,
clipped highlights, crushed blacks with no detail, color banding, posterization,
multiple color temperatures in one frame, digital sharpening artifacts, video look
```

---

### ADVANCED TECHNIQUES

**1. The Teal & Orange Blockbuster (`PRESET_NAME = 'teal_orange'`)**
- Shadows: Push toward cyan/teal (`#0A4F5C` / `194°`)
- Skin Tones: Pull toward warm amber (`#D4A373` / `34°`)
- Saturation: Reduce overall (`-0.08`), boost Vibrance (`+0.18`)
- Contrast: Moderate S-curve
- Emotional: Heroic, commercial, universally pleasing
- Best For: Action, brand films, aspirational content

**2. The Bleach Bypass War Look (`PRESET_NAME = 'bleach_bypass'`)**
- Saturation: `-30%` to `-50%` (`saturation: -0.42`)
- Contrast: Aggressive S-curve + `ClarityFilter` (`+0.30`)
- Shadows: Crushed, metallic
- Highlights: Hard clip with slight halation
- Grain: Heavy, pushed 35mm (`AddNoiseFilter` `0.095`)
- Emotional: Trauma, grit, survival, documentary
- Best For: War films, dystopia, post-apocalyptic, social realism

**3. The Kodak Gold Nostalgia (`PRESET_NAME = 'vision3_250d'` or `'fuji_eterna_500'`)**
- Film Stock: Vision3 250D or Eterna 500
- Shadow Tint: Warm brown-black
- Highlight: Soft golden roll-off
- Saturation: Rich but not oversaturated (`vibrance: +0.20`)
- Grain: Fine, organic, 35mm (`0.028`)
- Emotional: Memory, childhood, lost time, romance
- Best For: Heritage brands, family stories, period pieces, travel

**4. The CineStill Night Bloom (`PRESET_NAME = 'cinestill_800t'`)**
- Film Stock: CineStill 800T
- Key Feature: Halation bloom in practical lights (`BloomFilter` `highlightBlend: 0.42, colour: 0.78`)
- Color Temp: Tungsten warm (`3200K`)
- Shadows: Deep blue-black (`212°`)
- Highlights: Red/orange bloom around bulbs (`20°`)
- Emotional: Nocturnal, intimate, music, youth
- Best For: Night city, concerts, bars, neon-adjacent storytelling

**5. The Desaturated Documentary (`PRESET_NAME = 'documentary_16mm'`)**
- Saturation: `-20%` to `-40%` (`saturation: -0.28, vibrance: +0.10`)
- Contrast: Minimal, lifted blacks `(0, 0.055)`
- Skin Tones: Preserved naturally via positive Vibrance
- Grain: Fine 16mm texture (`AddNoiseFilter` `0.068`)
- Emotional: Truth, objectivity, observer distance
- Best For: Documentary, journalism, social issues, realism

---

### EXAMPLE PROMPTS

**Kodak Night Interior:**
> Cinematic color grading, Kodak Vision3 500T film emulation, cool blue-black shadow tint with warm creamy highlight roll-off, moderate S-curve contrast, tungsten 3200K overall warmth, rich saturated color intensity, soft film grain texture, professional post-production look, unified color identity

**Bleach Bypass Dystopia:**
> Bleach bypass color treatment, desaturated metallic palette, aggressive contrast with crushed shadows and hard highlight clip, cool shadow tint, minimal color saturation, heavy pushed 35mm grain, post-apocalyptic color science, gritty documentary aesthetic

**Teal & Orange Hero:**
> Teal and orange cinematic grading, cyan-teal shadows (#0A4F5C), warm amber skin tones (#D4A373), moderate S-curve contrast, reduced overall saturation with boosted skin, soft highlight roll-off, clean professional blockbuster look, subtle 35mm grain

---

### TECHNICAL NOTES FOR AI GENERATION
- Specify film stock name explicitly to trigger emulation priors
- Use "shadow tint" and "highlight roll-off" for precise tonal control
- Mention grain type (fine/medium/heavy) and format (16mm/35mm/65mm)
- For FLUX: describe color in positive terms; no negative prompts
- For LTX: specify "consistent color grading across frames" as guardrail
- For SDXL: use "cinematic color grading" and film stock names as quality tokens
- Color temperature in Kelvin helps anchor white balance: 3200K warm, 5600K neutral, 9000K cool
