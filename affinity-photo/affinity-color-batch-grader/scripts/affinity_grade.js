// affinity_grade.js — Native Affinity by Canva 3.3.x JSON-Driven Batch Color Grader
// Maps the LLM-generated Lightroom-style grading_params.json schema (basic, tone_curve,
// hsl [8 channels], color_grading [3-way wheels], detail, effects, raw) directly to
// Affinity's 16-bit RAW DevelopNode + Non-Destructive Live Adjustment & Filter Layers.
//
// Run inside Affinity MCP `execute_script` (synchronous CommonJS, <= 3 heavy RAWs per call).

const { Application } = require('/application.js');
const { Document, FileExportOptions, FileExportArea } = require('/document.js');
const { DocumentCommand, AddChildNodesCommandBuilder, InsertionMode } = require('/commands.js');
const { Selection } = require('/selections.js');
const { NodeChildType, TonalRangeType, AddNoiseType } = require('affinity:dom');
const { ColourSpaceType } = require('affinity:colours');
const Nodes = require('/nodes.js');

const deg = d => (d * Math.PI) / 180.0;
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

function addTopNode(doc, def, desc) {
  def.userDescription = desc;
  const b = AddChildNodesCommandBuilder.create();
  b.setInsertionMode(InsertionMode.Top);
  b.addNode(def);
  doc.executeCommand(b.createCommand(true, NodeChildType.Main));
  return doc.selection.firstNode;
}

// Convert polar (hue_deg [0..360], sat [0..100]) to Affinity ColourBalanceValues {cyanRed, magentaGreen, yellowBlue} in [-1, 1]
function polarToColourBalance(hueDeg, satPct, scale = 0.35) {
  const s = clamp(satPct / 100.0, 0, 1) * scale;
  const rad = deg(hueDeg);
  // 0°=Red (+cyanRed), 60°=Yellow (-yellowBlue), 120°=Green (+magentaGreen),
  // 180°=Cyan (-cyanRed), 240°=Blue (+yellowBlue), 300°=Magenta (-magentaGreen)
  return {
    cyanRed: clamp(Math.cos(rad) * s, -1, 1),
    magentaGreen: clamp((Math.cos(rad - deg(120)) - Math.cos(rad - deg(300))) * 0.5 * s, -1, 1),
    yellowBlue: clamp(Math.cos(rad - deg(240)) * s, -1, 1),
  };
}

// Apply a single Lightroom-style JSON parameter object to an open Affinity Document
function applyLightroomJsonToAffinity(doc, params) {
  const spread = doc.currentSpread || doc.spreads[0];
  let baseLayer = [...spread.children][0];

  const basic = params.basic || {};
  const tc = params.tone_curve || {};
  const hslList = params.hsl || [];
  const cg = params.color_grading || {};
  const detail = params.detail || {};
  const effects = params.effects || {};
  const raw = params.raw || {};

  // 1. If the document opened as a 16-bit RAW DevelopNode, apply base RAW develop settings first
  const isDevelop = baseLayer && baseLayer.constructor.name === 'DevelopNode';
  if (isDevelop) {
    doc.selection.clear();
    doc.selection.addNode(baseLayer);
    const p = baseLayer.parameters;
    p.profileEnabled = true;
    p.lensCorrectionEnabled = true;
    p.chromaticAberrationEnabled = true;

    const expVal = (basic.exposure || 0) + (raw.bright || 0);
    if (Math.abs(expVal) > 0.001 || basic.contrast || basic.clarity || basic.vibrance || basic.saturation) {
      p.exposureEnabled = true;
      p.exposure = clamp(expVal, -5.0, 5.0);
      if (basic.contrast) p.contrast = clamp(1.0 + (basic.contrast / 100.0) * 0.4, 0.5, 2.0);
      if (basic.clarity) p.clarity = clamp(basic.clarity / 100.0, -1.0, 1.0);
      if (basic.vibrance) p.vibrance = clamp(basic.vibrance / 100.0, -1.0, 1.0);
      if (basic.saturation) p.saturation = clamp(basic.saturation / 100.0, -1.0, 1.0);
    }

    if (basic.temperature_kelvin || basic.temp_offset || basic.tint_offset) {
      p.whiteBalanceEnabled = true;
      p.rawWhiteBalance = false;
      const wbOffset = basic.temp_offset
        ? clamp(basic.temp_offset / 100.0, -1.0, 1.0)
        : clamp(((basic.temperature_kelvin || 5500) - 5500) / 4500.0, -1.0, 1.0);
      p.whiteBalance = wbOffset;
      p.tint = clamp((basic.tint_offset || 0) / 100.0, -1.0, 1.0);
    }

    if (basic.shadows || basic.highlights) {
      p.shadowsHighlightsEnabled = true;
      p.shadowsIntensity = clamp((basic.shadows || 0) / 100.0, -1.0, 1.0);
      p.highlightsIntensity = clamp((basic.highlights || 0) / 100.0, -1.0, 1.0);
    }

    doc.executeCommand(DocumentCommand.createSetDevelopParameters(doc.selection, p));
    doc.rasteriseObjects(doc.selection, false, true);
    doc.selectAll();
    baseLayer = [...spread.children][0];
    doc.setLayerDescription('00_Base_RAW_16bit', doc.selection);
  } else {
    // Non-RAW (JPEG/PNG/HEIC/.af): apply Basic panel via live adjustments
    if (basic.temp_offset || basic.tint_offset || basic.temperature_kelvin) {
      const wbP = Nodes.WhiteBalanceAdjustmentParameters.create();
      wbP.whiteBalance = basic.temp_offset
        ? clamp(basic.temp_offset / 100.0, -1.0, 1.0)
        : clamp(((basic.temperature_kelvin || 5500) - 5500) / 4500.0, -1.0, 1.0);
      wbP.tint = clamp((basic.tint_offset || 0) / 100.0, -1.0, 1.0);
      addTopNode(doc, Nodes.WhiteBalanceAdjustmentRasterNodeDefinition.create(wbP), '01_Basic_WhiteBalance');
    }

    const expVal = (basic.exposure || 0) + (raw.bright || 0);
    if (Math.abs(expVal) > 0.001) {
      const exP = Nodes.ExposureAdjustmentParameters.create();
      exP.exposure = clamp(expVal, -10.0, 10.0);
      addTopNode(doc, Nodes.ExposureAdjustmentRasterNodeDefinition.create(exP), '02_Basic_Exposure');
    }

    if (basic.shadows || basic.highlights) {
      const shP = Nodes.ShadowsHighlightsAdjustmentParameters.create();
      shP.shadows = clamp(((basic.shadows || 0) / 100.0) * 1.5, -2.0, 2.0);
      shP.highlights = clamp(((basic.highlights || 0) / 100.0) * 1.5, -2.0, 2.0);
      addTopNode(doc, Nodes.ShadowsHighlightsAdjustmentRasterNodeDefinition.create(shP), '03_Basic_ShadowsHighlights');
    }
  }

  // 2. Whites / Blacks & Contrast via LevelsAdjustment
  if (basic.whites || basic.blacks || (!isDevelop && basic.contrast)) {
    const lvP = Nodes.LevelsAdjustmentParameters.create();
    const bl = basic.blacks || 0;
    const wh = basic.whites || 0;
    if (bl < 0) lvP.masterParameters.blackLevel = clamp(-bl / 400.0, 0, 0.25);
    if (bl > 0) lvP.masterParameters.outputBlackLevel = clamp(bl / 400.0, 0, 0.25);
    if (wh > 0) lvP.masterParameters.whiteLevel = clamp(1.0 - wh / 400.0, 0.75, 1.0);
    if (wh < 0) lvP.masterParameters.outputWhiteLevel = clamp(1.0 + wh / 400.0, 0.75, 1.0);
    if (!isDevelop && basic.contrast) {
      lvP.masterParameters.gamma = clamp(1.0 - (basic.contrast / 100.0) * 0.2, 0.6, 1.6);
    }
    addTopNode(doc, Nodes.LevelsAdjustmentRasterNodeDefinition.create(lvP, ColourSpaceType.RGB), '04_Basic_Levels_WhitesBlacks');
  }

  // 3. Parametric 4-Point Tone Curve (shadows, darks, lights, highlights in [-100, 100])
  const tcSh = tc.shadows || 0, tcDk = tc.darks || 0, tcLt = tc.lights || 0, tcHl = tc.highlights || 0;
  if (Math.abs(tcSh) >= 0.5 || Math.abs(tcDk) >= 0.5 || Math.abs(tcLt) >= 0.5 || Math.abs(tcHl) >= 0.5) {
    const cp = Nodes.CurvesAdjustmentParameters.create();
    const sp = cp.masterSpline.clone();
    const y0 = clamp(tcSh > 0 ? (tcSh / 100.0) * 0.12 : 0.0, 0.0, 0.25);
    const y1 = clamp(0.18 + (tcSh / 100.0) * 0.12 + (tcDk / 100.0) * 0.06, 0.0, 1.0);
    const y2 = clamp(0.35 + (tcDk / 100.0) * 0.14, 0.0, 1.0);
    const y3 = clamp(0.65 + (tcLt / 100.0) * 0.14, 0.0, 1.0);
    const y4 = clamp(0.84 + (tcHl / 100.0) * 0.12 + (tcLt / 100.0) * 0.05, 0.0, 1.0);
    const y5 = clamp(1.0 + (tcHl < 0 ? (tcHl / 100.0) * 0.12 : 0.0), 0.75, 1.0);
    sp.replaceOrInsertPointXY(0.0, y0);
    sp.replaceOrInsertPointXY(0.18, y1);
    sp.replaceOrInsertPointXY(0.35, y2);
    sp.replaceOrInsertPointXY(0.65, y3);
    sp.replaceOrInsertPointXY(0.84, y4);
    sp.replaceOrInsertPointXY(1.0, y5);
    cp.masterSpline = sp;
    addTopNode(doc, Nodes.CurvesAdjustmentRasterNodeDefinition.create(cp, ColourSpaceType.RGB), '05_ToneCurve');
  }

  // 4. 8-Channel Lightroom HSL -> Affinity 6-Channel HSL + Optional Secondary Orange/Purple Layer
  if (Array.isArray(hslList) && hslList.length > 0) {
    const primaryMap = { red: 0, yellow: 1, green: 2, aqua: 3, cyan: 3, blue: 4, magenta: 5 };
    const hslPrimary = Nodes.HSLShiftAdjustmentParameters.create();
    let hasPrimary = false;
    const secondary = [];

    for (const item of hslList) {
      const chName = (item.channel || '').toLowerCase();
      const hShift = deg(clamp(((item.hue || 0) / 100.0) * 45.0, -180, 180));
      const sShift = clamp((item.saturation || 0) / 100.0, -1.0, 1.0);
      const lShift = clamp((item.luminance || 0) / 100.0, -1.0, 1.0);
      if (Math.abs(hShift) < 0.001 && Math.abs(sShift) < 0.001 && Math.abs(lShift) < 0.001) continue;

      if (chName in primaryMap) {
        hslPrimary.setChannelParameters(primaryMap[chName], {
          hueShift: hShift,
          saturationShift: sShift,
          luminosityShift: lShift,
        });
        hasPrimary = true;
      } else if (chName === 'orange' || chName === 'purple') {
        secondary.push({ chName, hShift, sShift, lShift });
      }
    }

    if (hasPrimary) {
      addTopNode(doc, Nodes.HSLShiftAdjustmentRasterNodeDefinition.create(hslPrimary), '06_HSL_Primary');
    }

    if (secondary.length > 0) {
      const hslSec = Nodes.HSLShiftAdjustmentParameters.create();
      for (const s of secondary) {
        if (s.chName === 'orange') {
          // Scope Channel 0 specifically to Oranges / Skin tones (15°–45°)
          hslSec.setChannelColourRange(0, {
            rampUpBegin: deg(8),
            rampUpEnd: deg(18),
            rampDownBegin: deg(42),
            rampDownEnd: deg(55),
          });
          hslSec.setChannelParameters(0, {
            hueShift: s.hShift,
            saturationShift: s.sShift,
            luminosityShift: s.lShift,
          });
        } else if (s.chName === 'purple') {
          // Scope Channel 5 specifically to Purples (255°–295°)
          hslSec.setChannelColourRange(5, {
            rampUpBegin: deg(240),
            rampUpEnd: deg(255),
            rampDownBegin: deg(290),
            rampDownEnd: deg(308),
          });
          hslSec.setChannelParameters(5, {
            hueShift: s.hShift,
            saturationShift: s.sShift,
            luminosityShift: s.lShift,
          });
        }
      }
      addTopNode(doc, Nodes.HSLShiftAdjustmentRasterNodeDefinition.create(hslSec), '07_HSL_OrangePurple');
    }
  }

  // 5. 3-Way Color Grading (Shadows, Midtones, Highlights) -> SplitToning + ColourBalance
  const shSat = cg.shadow_saturation || 0, mhSat = cg.midtone_saturation || 0, hhSat = cg.highlight_saturation || 0;
  if (shSat >= 0.5 || hhSat >= 0.5) {
    const stP = Nodes.SplitToningAdjustmentParameters.create();
    stP.shadowsHue = deg((cg.shadow_hue || 0) % 360);
    stP.shadowsSaturation = clamp(shSat / 100.0, 0, 1);
    stP.highlightsHue = deg((cg.highlight_hue || 0) % 360);
    stP.highlightsSaturation = clamp(hhSat / 100.0, 0, 1);
    stP.balance = 0.5;
    addTopNode(doc, Nodes.SplitToningAdjustmentRasterNodeDefinition.create(stP), '08_ColorGrading_SplitTone');
  }
  if (shSat >= 0.5 || mhSat >= 0.5 || hhSat >= 0.5) {
    const cbP = Nodes.ColourBalanceAdjustmentParameters.create();
    cbP.preserveLuminosity = true;
    if (shSat >= 0.5) cbP.setValues(TonalRangeType.Shadows, polarToColourBalance(cg.shadow_hue || 0, shSat));
    if (mhSat >= 0.5) cbP.setValues(TonalRangeType.Midtones, polarToColourBalance(cg.midtone_hue || 0, mhSat));
    if (hhSat >= 0.5) cbP.setValues(TonalRangeType.Highlights, polarToColourBalance(cg.highlight_hue || 0, hhSat));
    addTopNode(doc, Nodes.ColourBalanceAdjustmentRasterNodeDefinition.create(cbP), '09_ColorGrading_3Way');
  }

  // 6. Vibrance & Saturation (for non-RAW or post-grade polish)
  if (!isDevelop && (basic.vibrance || basic.saturation)) {
    const vp = Nodes.VibranceAdjustmentParameters.create();
    vp.vibrance = clamp((basic.vibrance || 0) / 100.0, -1, 1);
    vp.saturation = clamp((basic.saturation || 0) / 100.0, -1, 1);
    addTopNode(doc, Nodes.VibranceAdjustmentRasterNodeDefinition.create(vp), '10_Basic_Vibrance');
  }

  // 7. Detail: Noise Reduction (ML or Live Filter) & Output Sharpening (Unsharp Mask)
  const nr = detail.noise_reduction || 0;
  if (nr >= 1) {
    const dnP = Nodes.DenoiseFilterParameters.create();
    dnP.luminance = clamp(nr / 100.0, 0, 1);
    dnP.luminanceDetail = clamp((detail.noise_detail || 50) / 100.0, 0, 1);
    dnP.luminanceContribution = 1.0;
    dnP.colours = clamp((nr * 0.6 + 15) / 100.0, 0, 1);
    dnP.coloursContribution = 1.0;
    const dnDef = Nodes.DenoiseFilterRasterNodeDefinition.create(dnP);
    dnDef.userDescription = '11_Detail_Denoise';
    doc.addNode(dnDef, baseLayer, NodeChildType.Main);
  }

  const sharpAmt = detail.sharpen_amount || 0;
  if (sharpAmt >= 1) {
    const usmP = Nodes.UnsharpMaskFilterParameters.create();
    usmP.radius = clamp(detail.sharpen_radius || 1.2, 0.2, 10.0);
    usmP.factor = clamp((sharpAmt / 100.0) * 1.6, 0.0, 4.0);
    usmP.threshold = 0.04;
    const usmDef = Nodes.UnsharpMaskFilterRasterNodeDefinition.create(usmP);
    usmDef.userDescription = '12_Detail_UnsharpMask';
    doc.addNode(usmDef, baseLayer, NodeChildType.Main);
  }

  // 8. Effects: Vignette & Film Grain
  const vig = effects.vignette_amount || 0;
  if (Math.abs(vig) >= 0.5) {
    const vigP = Nodes.VignetteFilterParameters.create();
    vigP.exposure = clamp((vig / 100.0) * 3.0, -4.0, 4.0);
    vigP.hardness = 0.25;
    vigP.scale = 1.0;
    vigP.shape = 0.5;
    addTopNode(doc, Nodes.VignetteFilterRasterNodeDefinition.create(vigP), '13_Effects_Vignette');
  }

  const grain = effects.grain_amount || 0;
  if (grain >= 1) {
    const gnP = Nodes.AddNoiseFilterParameters.create();
    gnP.intensity = clamp((grain / 100.0) * 0.22, 0.0, 1.0);
    gnP.isMonochromatic = true;
    gnP.noiseType = AddNoiseType.Gaussian;
    addTopNode(doc, Nodes.AddNoiseFilterRasterNodeDefinition.create(gnP), '14_Effects_FilmGrain');
  }

  return {
    sessionUuid: doc.sessionUuid,
    title: doc.title,
    style: params.style || 'graded',
    layerCount: [...spread.children].length,
  };
}
