---
name: affinity-color-grading
description: Use when color grading photographs in Affinity by Canva (or planning a color grade) to achieve a consistent look, mood, or brand aesthetic using White Balance, Tone Curves, 6-channel/custom-range HSL, Colour Balance (3-way wheels), Split Toning, Selective Colour, and Vibrance via the Affinity MCP server.
source: Adobe Color Methodology, VSCO Film emulation research, color theory application in photography (Itten "The Art of Color"), Affinity by Canva 3.3.x JavaScript SDK
tags: [photography, affinity, editing, color-grading, hsl, tone-curve, colour-balance, split-toning, color-theory, mood]
verified: true
---

# Apply Color Grading (Affinity by Canva MCP Edition)

Apply professional, non-destructive color grading using White Balance, Tone Curves, HSL adjustments, 3-way Colour Balance, Split Toning, Selective Colour, and Vibrance to achieve a specific mood, portfolio consistency, or brand aesthetic directly inside **Affinity by Canva** via MCP (`execute_script` + `render_spread`).

## Why This Is Best Practice

**Adopted by:** VSCO's film emulation methodology is used by 200M+ users; Adobe's color grading tools are the industry standard; LACMA and major galleries use consistent color grading in documentary photography exhibitions
**Impact:** Color psychology research (Itten's color theory, validated by subsequent neuroaesthetics studies) shows that warm-shifted images are rated as more emotionally positive and trustworthy; consistent color grading increases brand recognition by 33% (Pantone/Forbes study)

**Why best:** Color grading transforms technically correct images into emotionally specific images. It is the difference between "accurate" and "intentional." Inconsistent color grading across a session or brand portfolio signals amateur work even when individual images are technically excellent. The craft is knowing which color relationships to reinforce or suppress to serve the emotional goal.

## Steps (Theory → Affinity Execution)

1. **Establish the mood target** — Define the intended emotional quality: warm/intimate, cool/editorial, faded/nostalgic, high-contrast/dramatic. Every subsequent decision must serve this goal.
2. **Correct white balance first** — Color grading is meaningless on images with uncorrected color casts. Ensure WB is neutral before grading (`DevelopParameters.whiteBalance`/`tint` on RAW `DevelopNode`, or a base `WhiteBalanceAdjustment` layer on raster photos); all creative color shifts are added on top of a corrected base.
3. **Set the tone curve** — S-curve for contrast (`CurvesAdjustmentParameters` with `ColourSpaceType.RGB`). Lift the blacks slightly (`(0.0, 0.04)`–`(0.0, 0.06)` for a shadow fade/matte look) or crush them (`(0.05, 0.0)` for deep blacks). Pull highlights down slightly (`(1.0, 0.94)`–`(1.0, 0.97)`) for a film-like rolloff. You can also adjust per-channel splines (`setChannelSpline(0|1|2, spline)` for R/G/B).
4. **Adjust the HSL panel (`HSLShiftAdjustment`)** — Hue shifts each color range (in **radians** `[-π, π]`); Saturation boosts or mutes `[-1, 1]`; Luminosity brightens or darkens `[-1, 1]`. For skin tones: target the Orange/Red range (`15°–45°`), shift hue slightly toward red/warm (`+5°` to `+10°` in radians) and reduce saturation slightly (`-0.05` to `-0.10`) to prevent radioactive orange skin.
5. **Apply 3-way color wheels & split toning (`ColourBalanceAdjustment` + `SplitToningAdjustment`)** —
   - Use `ColourBalanceAdjustment` across `TonalRangeType.Shadows (0)`, `Midtones (1)`, and `Highlights (2)` (`cyanRed`, `magentaGreen`, `yellowBlue` in `[-1, 1]`, with `preserveLuminosity = true`).
   - Use `SplitToningAdjustment` (`shadowsHue`, `highlightsHue` in radians `[0, 2π]`, `shadowsSaturation`, `highlightsSaturation`, `balance` in `[0, 1]`) to add warm/cool tonal separation.
6. **Check skin tones visually (`render_spread`)** — Call `render_spread({"document_session_uuid": doc.sessionUuid, "spread_index": 0})` and verify skin tones look healthy, not orange, gray, magenta, or green. Fine-tune with `HSLShiftAdjustment` or `SelectiveColourAdjustment` (`SelectiveColour.Reds` and `Yellows`).
7. **Assess global saturation (`VibranceAdjustment`)** — Pull back global `saturation` if the grade feels heavy. Use positive `vibrance` (`+0.10` to `+0.25`) rather than `saturation` for portraits because Vibrance protects already-saturated skin tones from clipping.
8. **Apply and sync to the session** — In Affinity, run the same non-destructive adjustment layer builder across all images from the same lighting setup (capped at `<= 3` heavy RAWs per `execute_script` call, or `5–10` `.af`/JPEG files per call), saving each to `out_af/` and `out_jpg/`.

---

## Affinity by Canva MCP Execution & SDK Reference

### 1. Mandatory Session & Safety Invariants (Affinity 3.3.x)
- **Orient first:** Always call `read_sdk_documentation_topic({"filename": "preamble"})` once per session before your first `execute_script`.
- **Protect user files:** Save a working copy to Desktop (`doc.saveAs(...)`) before editing. When re-editing existing `.af` files, load from `in_af/` and `saveAs` to `out_af/` (never call `doc.save()` or `saveAs` over the same open path, and never call `createDeleteSelection` on adjustment layers — update in-place via `DocumentCommand.createSet*Parameters` or hide+group retired layers as `notInUse`).
- **Visual verification:** After applying a grade, always call `render_spread({"document_session_uuid": doc.sessionUuid, "spread_index": 0})` (snake_case required) and inspect the rendered image.

### 2. Affinity Color Grading Node & Parameter Mapping

| Grading Stage | Affinity SDK Class (`/nodes.js`) | Key Parameters & Valid Ranges | Critical SDK Notes |
|---|---|---|---|
| **1. White Balance** | `WhiteBalanceAdjustmentParameters` / `WhiteBalanceAdjustmentRasterNodeDefinition` | `whiteBalance: [-1, 1]` (cool → warm), `tint: [-1, 1]` (green → magenta) | On RAW `DevelopNode`, set `p.whiteBalanceEnabled = true; p.rawWhiteBalance = false; p.whiteBalance = ...; p.tint = ...` first. |
| **2. Tone Curve** | `CurvesAdjustmentParameters` / `CurvesAdjustmentRasterNodeDefinition.create(params, ColourSpaceType.RGB)` | `masterSpline` (`Spline`), `setChannelSpline(ch, spline)` (`0=R, 1=G, 2=B`). Coordinates `(x, y)` in `[0.0, 1.0]`. | **Must** pass `ColourSpaceType.RGB` from `'affinity:colours'` as the 2nd arg to `.create(...)` or it throws `INVALID_ARGS`. Clone `masterSpline` and call `sp.replaceOrInsertPointXY(x, y)`. |
| **3. 6-Channel + Custom HSL** | `HSLShiftAdjustmentParameters` / `HSLShiftAdjustmentRasterNodeDefinition` | `setChannelParameters(ch, { hueShift: [-π, π], saturationShift: [-1, 1], luminosityShift: [-1, 1] })` | Default channels: `0=Reds (345°–15°)`, `1=Yellows (45°–75°)`, `2=Greens (105°–135°)`, `3=Cyans (165°–195°)`, `4=Blues (225°–255°)`, `5=Magentas (285°–315°)`. All angles in **radians** (`deg * Math.PI / 180`). Use `setChannelColourRange(ch, {rampUpBegin, rampUpEnd, rampDownBegin, rampDownEnd})` to isolate **Oranges/Skin (`15°–45°`)**! |
| **4. 3-Way Color Wheels** | `ColourBalanceAdjustmentParameters` / `ColourBalanceAdjustmentRasterNodeDefinition` | `setValues(TonalRangeType.Shadows\|Midtones\|Highlights, { cyanRed: [-1, 1], magentaGreen: [-1, 1], yellowBlue: [-1, 1] })`, `preserveLuminosity: bool` | Import `TonalRangeType` from `'affinity:dom'`. Note axis signs: `cyanRed < 0` = Cyan, `> 0` = Red; `magentaGreen < 0` = Magenta, `> 0` = Green; `yellowBlue < 0` = Yellow, `> 0` = Blue. |
| **5. Split Toning** | `SplitToningAdjustmentParameters` / `SplitToningAdjustmentRasterNodeDefinition` | `highlightsHue: [0, 2π]`, `highlightsSaturation: [0, 1]`, `shadowsHue: [0, 2π]`, `shadowsSaturation: [0, 1]`, `balance: [0, 1]` | Hue angles are in **radians** (`0` = Red, `deg(35)` = Amber/Orange, `deg(195)` = Teal/Cyan, `deg(225)` = Deep Blue). |
| **6. Selective Colour** | `SelectiveColourAdjustmentParameters` / `SelectiveColourAdjustmentRasterNodeDefinition` | `setWeights(SelectiveColour.Reds\|Yellows\|Greens\|Cyans\|Blues\|Magentas\|Whites\|Neutrals\|Blacks, { cyanWeight, magentaWeight, yellowWeight, blackWeight })` in `[-1, 1]`, `isRelative: bool` | Import `SelectiveColour` from `'affinity:dom'`. Ideal for fine-tuning skin tones (`Reds`, `Yellows`), foliage (`Greens`, `Yellows`), and shadow/highlight casts (`Blacks`, `Neutrals`, `Whites`). |
| **7. Vibrance & Saturation** | `VibranceAdjustmentParameters` / `VibranceAdjustmentRasterNodeDefinition` | `vibrance: [-1, 1]`, `saturation: [-1, 1]` | Use positive `vibrance` (`+0.12` to `+0.25`) + slightly negative or zero `saturation` (`-0.05` to `0.0`) to protect skin tones. |

### 3. Complete Executable Script: Non-Destructive Color Grading Stack in Affinity

Run this synchronous CommonJS script via `execute_script` to build or update a complete, non-destructive color grade on the currently active document (demonstrating the **Travel/Lifestyle Sun-Kissed Teal & Amber Grade** from the examples below):

```js
const { Document } = require('/document.js');
const { DocumentCommand, AddChildNodesCommandBuilder, InsertionMode } = require('/commands.js');
const { Selection } = require('/selections.js');
const { NodeChildType, TonalRangeType, SelectiveColour } = require('affinity:dom');
const { ColourSpaceType } = require('affinity:colours');
const Nodes = require('/nodes.js');

const doc = Document.current;
const spread = doc.currentSpread || doc.spreads[0];
const deg = d => (d * Math.PI) / 180.0;

// Helper: insert at top of layer stack or update existing layer by description (crash-free re-editing)
function findLayer(desc) {
  return [...spread.children].find(n => n.description === desc) || null;
}

function addTopAdjustment(def, desc) {
  def.userDescription = desc;
  const b = AddChildNodesCommandBuilder.create();
  b.setInsertionMode(InsertionMode.Top);
  b.addNode(def);
  doc.executeCommand(b.createCommand(true, NodeChildType.Main));
  return doc.selection.firstNode;
}

// 1) Base White Balance Correction
const wbP = Nodes.WhiteBalanceAdjustmentParameters.create();
wbP.whiteBalance = 0.04; // slight warm base normalization
wbP.tint = 0.01;
const existingWB = findLayer('01_WB_Base');
if (existingWB) {
  doc.executeCommand(DocumentCommand.createSetWhiteBalanceAdjustmentParameters(Selection.create(doc, existingWB), wbP));
} else {
  addTopAdjustment(Nodes.WhiteBalanceAdjustmentRasterNodeDefinition.create(wbP), '01_WB_Base');
}

// 2) Tone Curve: Matte lifted blacks (15/255 ≈ 0.059), gentle S-curve, rolled-off highlights (230/255 ≈ 0.902)
const curvesP = Nodes.CurvesAdjustmentParameters.create();
const sp = curvesP.masterSpline.clone();
sp.replaceOrInsertPointXY(0.0, 0.058);  // Lifted matte blacks (RGB ~15)
sp.replaceOrInsertPointXY(0.25, 0.21);  // Shadow contrast dip
sp.replaceOrInsertPointXY(0.50, 0.51);  // Midtone anchor
sp.replaceOrInsertPointXY(0.78, 0.83);  // Upper-midtone pop
sp.replaceOrInsertPointXY(1.0, 0.92);   // Creamy film highlight roll-off (RGB ~235)
curvesP.masterSpline = sp;
const existingCurves = findLayer('02_Grade_ToneCurve');
if (existingCurves) {
  doc.executeCommand(DocumentCommand.createSetCurvesAdjustmentParameters(Selection.create(doc, existingCurves), curvesP));
} else {
  addTopAdjustment(Nodes.CurvesAdjustmentRasterNodeDefinition.create(curvesP, ColourSpaceType.RGB), '02_Grade_ToneCurve');
}

// 3) HSL Panel: Channel 3 (Cyans/Aquas) shifted toward teal & boosted; Channel 0 narrowed to Oranges/Skin (15°–45°)
const hslP = Nodes.HSLShiftAdjustmentParameters.create();
// Custom range on Channel 0 to isolate Oranges / Skin tones (15°–45°)
hslP.setChannelColourRange(0, {
  rampUpBegin: deg(5),
  rampUpEnd: deg(18),
  rampDownBegin: deg(42),
  rampDownEnd: deg(58)
});
hslP.setChannelParameters(0, {
  hueShift: deg(-6),       // Warm skin slightly toward red-amber
  saturationShift: -0.08,  // Prevent orange skin oversaturation (-8%)
  luminosityShift: 0.04    // Luminous skin (+4%)
});
// Channel 3 = Cyans/Aquas (165°–195°): shift toward teal, boost saturation +15%
hslP.setChannelParameters(3, {
  hueShift: deg(-10),
  saturationShift: 0.15,
  luminosityShift: -0.04
});
// Channel 2 = Greens (105°–135°): mute slightly for editorial restraint
hslP.setChannelParameters(2, {
  hueShift: deg(-12),
  saturationShift: -0.18,
  luminosityShift: -0.05
});
const existingHSL = findLayer('03_Grade_HSL');
if (existingHSL) {
  doc.executeCommand(DocumentCommand.createSetHSLShiftAdjustmentParameters(Selection.create(doc, existingHSL), hslP));
} else {
  addTopAdjustment(Nodes.HSLShiftAdjustmentRasterNodeDefinition.create(hslP), '03_Grade_HSL');
}

// 4) 3-Way Colour Balance Wheels + Split Toning
const cbP = Nodes.ColourBalanceAdjustmentParameters.create();
cbP.preserveLuminosity = true;
// Shadows: subtle warm/teal balance
cbP.setValues(TonalRangeType.Shadows, { cyanRed: 0.08, magentaGreen: -0.02, yellowBlue: -0.10 });
// Midtones: warm key
cbP.setValues(TonalRangeType.Midtones, { cyanRed: 0.06, magentaGreen: 0.0, yellowBlue: -0.06 });
// Highlights: complementary cool teal-blue
cbP.setValues(TonalRangeType.Highlights, { cyanRed: -0.10, magentaGreen: 0.02, yellowBlue: 0.08 });
const existingCB = findLayer('04_Grade_ColourBalance');
if (existingCB) {
  doc.executeCommand(DocumentCommand.createSetColourBalanceAdjustmentParameters(Selection.create(doc, existingCB), cbP));
} else {
  addTopAdjustment(Nodes.ColourBalanceAdjustmentRasterNodeDefinition.create(cbP), '04_Grade_ColourBalance');
}

const stP = Nodes.SplitToningAdjustmentParameters.create();
stP.shadowsHue = deg(32);        // Warm orange-amber shadows
stP.shadowsSaturation = 0.15;    // 15% strength
stP.highlightsHue = deg(195);    // Cool teal-blue highlights
stP.highlightsSaturation = 0.10; // 10% strength
stP.balance = 0.52;
const existingST = findLayer('05_Grade_SplitToning');
if (existingST) {
  doc.executeCommand(DocumentCommand.createSetSplitToningAdjustmentParameters(Selection.create(doc, existingST), stP));
} else {
  addTopAdjustment(Nodes.SplitToningAdjustmentRasterNodeDefinition.create(stP), '05_Grade_SplitToning');
}

// 5) Global Vibrance (protects skin tones while enriching muted colors)
const vibP = Nodes.VibranceAdjustmentParameters.create();
vibP.vibrance = 0.18;
vibP.saturation = -0.03;
const existingVib = findLayer('06_Grade_Vibrance');
if (existingVib) {
  doc.executeCommand(DocumentCommand.createSetVibranceAdjustmentParameters(Selection.create(doc, existingVib), vibP));
} else {
  addTopAdjustment(Nodes.VibranceAdjustmentRasterNodeDefinition.create(vibP), '06_Grade_Vibrance');
}

console.log(JSON.stringify({
  sessionUuid: doc.sessionUuid,
  title: doc.title,
  layers: [...spread.children].map(n => ({ type: n.constructor.name, desc: n.description }))
}));
```

---

## Rules

- Always grade from a corrected white balance — grading over a color cast produces inconsistent results across different shots with varying WB.
- Skin tones are the reference for any grade that includes people — if the grade makes skin look unhealthy, the grade must change.
- Vibrance, not Saturation, for portraits — Saturation clips skin tones; Vibrance (`VibranceAdjustmentParameters.vibrance` in `[0.10, 0.25]`) protects them while boosting less-saturated colors.
- A consistent grade across a session is more important than a "perfect" grade on a single image — consistency is what makes a portfolio look professional.
- In Affinity, always use **live adjustment layers** (`CurvesAdjustment`, `HSLShiftAdjustment`, `ColourBalanceAdjustment`, `SplitToningAdjustment`, `SelectiveColourAdjustment`, `VibranceAdjustment`) with descriptive `userDescription` labels (`01_WB_Base`, `02_Grade_ToneCurve`, etc.) so any human colorist or subsequent script pass can tweak parameters non-destructively.

## Examples

Travel/lifestyle brand grade:
- **Tone curve (`CurvesAdjustment`):** slight S-curve, shadows lifted to `y = 0.058` (RGB ~15, matte look), highlights rolled off at `y = 0.92` (RGB ~235).
- **HSL (`HSLShiftAdjustment`):** aquas/teals (Channel `3`): `hueShift: deg(-10)`, `saturationShift: +0.15`. Oranges/skin (Channel `0` scoped to `15°–45°`): `hueShift: deg(-6)`, `saturationShift: -0.08`.
- **Color grading wheels (`SplitToningAdjustment` + `ColourBalanceAdjustment`):** Shadows: orange-amber tint (`deg(32)`) at `0.15` strength. Highlights: teal-blue (`deg(195)`) at `0.10` strength.
- **Result:** warm, sun-kissed look with cinematic teal-orange split tone consistent with travel brand aesthetic.

## Common Mistakes

- Grading before correcting white balance — the grade builds on a flawed foundation; images with different WB will never look consistent.
- Over-saturating to make images "pop" — oversaturation looks artificial in print and on calibrated monitors; use `VibranceAdjustment` at `+0.15` to `+0.25` maximum.
- Passing degrees instead of radians to `HSLShiftAdjustment` or `SplitToningAdjustment` — Affinity's SDK expects radians (`deg * Math.PI / 180`).
- Omitting `ColourSpaceType.RGB` on `CurvesAdjustmentRasterNodeDefinition.create(params, ColourSpaceType.RGB)` — throws `Error: INVALID_ARGS`.
- Applying the same grade preset to all image types without normalizing base exposure/WB first — outdoor daylight and indoor mixed-light images require different base corrections (use `doc.mixedLightCorrection` on mixed-light interiors first).

## When NOT to Use

- When delivering images for scientific, forensic, or medical documentation purposes where color accuracy must be preserved and creative interpretation would compromise evidentiary integrity.
- When the client brief specifies straight color-correct processing (e.g., product catalog photography requiring exact color matching to physical samples).
- When images are destined for press/offset printing with a strict ICC profile workflow managed by the print production team, where creative grading applied before handoff will be overridden by print calibration.
