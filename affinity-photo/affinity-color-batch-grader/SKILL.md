---
name: affinity-color-batch-grader
version: 2.0.0
description: |
  Apply professional-grade batch color grading to camera RAW/JPG/HEIC/.af photos.
  Primary Engine: Affinity by Canva MCP (`execute_script` via `scripts/affinity_grade.js`), producing non-destructive layered `.af` files + 5K JPEGs.
  Fallback CLI Engine: RawTherapee CLI (`scripts/grade.py`) when Affinity is closed.
  Driven by LLM-generated Lightroom-style JSON parameters (`basic`, `tone_curve`, `hsl`, `color_grading`, `detail`, `effects`, `raw`).

  Use when the user wants to:
  - Apply color grading / post-processing to camera RAW/JPG/HEIC/.af files in Affinity by Canva
  - Batch apply Lightroom-style adjustments (exposure, contrast, 8-channel HSL, 4-point tone curve, 3-way color wheels, clarity, grain, vignette)
  - Process a set of photo files with AI-recommended color parameters
  - Export layered `.af` masters and color-graded JPGs from RAW/JPG/HEIC files
  - Apply uniform grading to all files in a directory (timelapse / batch mode)

  Triggers: User mentions color grading RAW files, applying Lightroom parameters,
  post-processing camera RAW photos in Affinity, grading photos based on AI recommendations,
  or uniform grading for photo batches.
metadata:
  openclaw:
    homepage: https://github.com/konanok/photo-skills
    emoji: "🎨"
---

# Photo Batch Grader (Affinity by Canva MCP + Lightroom JSON Engine)

Apply professional-grade color grading to camera RAW, `.af`, JPEG, PNG, and HEIC photos driven by structured Lightroom-style JSON parameters.

## Dual Engine Architecture (Affinity MCP Primary)

| Feature | **Affinity by Canva MCP (`scripts/affinity_grade.js`) — PRIMARY** | RawTherapee CLI (`scripts/grade.py`) — Fallback |
|---|---|---|
| **Output Format** | **Editable 16-bit layered `.af` + High-res JPEG/TIFF** | Flattened JPEG/TIFF + `.pp3` sidecar |
| **RAW Develop (`DevelopNode`)** | Native 16-bit SerifLabs RAW engine + Lens/CA correction | AMAZE / IGT demosaicing + lensfun |
| **Noise Reduction** | **Apple Silicon CoreML (`doc.rasterMLDenoise`)** + Live `DenoiseFilter` | Directional Pyramid Denoising |
| **8-Channel HSL** | 6-Channel Primary `HSLShift` + Scoped Orange (`15°–45°`) & Purple (`255°–295°`) Live Layer | CubicSpline HSV Equalizer |
| **3-Way Color Wheels** | Live `SplitToningAdjustment` + 3-Range `ColourBalanceAdjustment` | Color Toning (`Splitlr`) |
| **Film Grain & Vignette** | **Native Live `AddNoiseFilter` (Gaussian Monochrome) + `VignetteFilter`** | Vignette only (no native grain module in RT) |
| **AI Upscale & Mixed Light** | **`doc.generativeUpscale(2.0)` + `doc.mixedLightCorrection`** | Not available |

---

## Lightroom JSON Parameter Schema (`grading_params.json`)

Generate or accept a JSON object (or array of objects for batch processing) with this structure:

```json
{
  "file": "photo_001.CR2",
  "style": "Warm Editorial Portra",
  "basic": {
    "temperature_kelvin": 5800,
    "temp_offset": 12,
    "tint_offset": 4,
    "exposure": 0.35,
    "contrast": 14,
    "highlights": -25,
    "shadows": 32,
    "whites": 10,
    "blacks": -8,
    "clarity": 12,
    "vibrance": 18,
    "saturation": -4
  },
  "tone_curve": {
    "shadows": 15,
    "darks": -10,
    "lights": 12,
    "highlights": -15
  },
  "hsl": [
    { "channel": "red", "hue": 4, "saturation": -5, "luminance": 2 },
    { "channel": "orange", "hue": -6, "saturation": -8, "luminance": 6 },
    { "channel": "yellow", "hue": -10, "saturation": -12, "luminance": 0 },
    { "channel": "green", "hue": 15, "saturation": -22, "luminance": -8 },
    { "channel": "aqua", "hue": -12, "saturation": 15, "luminance": -4 },
    { "channel": "blue", "hue": -8, "saturation": 10, "luminance": -10 },
    { "channel": "purple", "hue": 0, "saturation": -15, "luminance": 0 },
    { "channel": "magenta", "hue": 0, "saturation": -10, "luminance": 0 }
  ],
  "color_grading": {
    "shadow_hue": 210,
    "shadow_saturation": 16,
    "midtone_hue": 38,
    "midtone_saturation": 10,
    "highlight_hue": 42,
    "highlight_saturation": 18
  },
  "detail": {
    "sharpen_amount": 45,
    "sharpen_radius": 1.2,
    "noise_reduction": 25,
    "noise_detail": 60
  },
  "effects": {
    "vignette_amount": -18,
    "grain_amount": 18
  },
  "raw": {
    "auto_bright": false,
    "bright": 0.0
  }
}
```

---

## Primary Workflow: Batch Execution in Affinity by Canva MCP (`execute_script`)

### 1. Mandatory Affinity MCP Invariants
1. Call `read_sdk_documentation_topic({"filename": "preamble"})` once per session before calling `execute_script`.
2. **Batch Cap:** Process **at most 3 heavy RAW+ML photos per `execute_script` call** (or up to 6 standard JPEGs/`.af` files per call) and call `doc.close()` on each batch item after saving to `out_af/` and exporting to `out_jpg/`.
3. **Desktop Sandbox:** Stage batch folders under `~/Desktop/<batch_folder>/in/` with output directories `out_af/` and `out_jpg/`.
4. **Visual Verification:** For single-photo interactive grading, leave the document open and call `render_spread({"document_session_uuid": doc.sessionUuid, "spread_index": 0})`.

### 2. Executable Script: Apply `grading_params.json` to Active Document or Desktop Batch

Use the mapping engine in `scripts/affinity_grade.js` directly inside `execute_script`:

```js
const { Application } = require('/application.js');
const { Document, FileExportOptions, FileExportArea } = require('/document.js');
const { DocumentCommand, AddChildNodesCommandBuilder, InsertionMode } = require('/commands.js');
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

function polarToColourBalance(hueDeg, satPct, scale = 0.35) {
  const s = clamp(satPct / 100.0, 0, 1) * scale;
  const rad = deg(hueDeg);
  return {
    cyanRed: clamp(Math.cos(rad) * s, -1, 1),
    magentaGreen: clamp((Math.cos(rad - deg(120)) - Math.cos(rad - deg(300))) * 0.5 * s, -1, 1),
    yellowBlue: clamp(Math.cos(rad - deg(240)) * s, -1, 1),
  };
}

// Paste applyLightroomJsonToAffinity(doc, params) from scripts/affinity_grade.js
// To grade the currently open document interactively:
const doc = Document.current;
const PARAMS = {
  style: 'Warm Editorial Portra',
  basic: { temp_offset: 10, tint_offset: 3, exposure: 0.25, contrast: 12, highlights: -20, shadows: 28, whites: 8, blacks: -6, vibrance: 18, saturation: -4 },
  tone_curve: { shadows: 14, darks: -8, lights: 10, highlights: -14 },
  hsl: [
    { channel: 'orange', hue: -5, saturation: -8, luminance: 6 },
    { channel: 'green', hue: 14, saturation: -20, luminance: -6 },
    { channel: 'aqua', hue: -10, saturation: 15, luminance: -4 }
  ],
  color_grading: { shadow_hue: 210, shadow_saturation: 15, midtone_hue: 36, midtone_saturation: 8, highlight_hue: 40, highlight_saturation: 16 },
  detail: { sharpen_amount: 40, sharpen_radius: 1.2, noise_reduction: 15, noise_detail: 60 },
  effects: { vignette_amount: -15, grain_amount: 14 }
};

// See scripts/affinity_grade.js for the complete applyLightroomJsonToAffinity implementation
```

---

## Fallback Engine: RawTherapee CLI (`scripts/grade.py`)

When Affinity by Canva is not installed or the user explicitly requests headless CLI processing via RawTherapee:

| Feature          | RawTherapee                          |
| ---------------- | ------------------------------------ |
| Demosaicing      | Multi-algorithm (AMAZE, IGT, etc.)   |
| Sharpening       | RL Deconvolution (Richardson-Lucy)   |
| Noise Reduction  | IWT / astronomy denoise              |
| Lens Correction  | **lensfun auto**                     |
| Color Management | ProPhoto internal pipeline           |
| Camera Matching  | **Auto-Matched Curve (~50 cameras)** |
| Output Quality   | **Professional**                     |

## Supported Formats

All RAW formats: NEF, CR2, CR3, ARW, RAF, ORF, RW2, DNG, PEF, SRW, 3FR, IIQ, X3F, etc.
Plus: Affinity `.af`/`.afphoto`, JPEG (`.jpg`/`.jpeg`), PNG, TIFF, and Apple HEIC/HEIF (`.heic`/`.heif`).

> **Note**: RAW files provide full 16-bit editing latitude (`RasterFormat.RGBA16` in Affinity) for maximum quality. JPG/HEIC are 8-bit — grading range is more limited, exposure adjustments should be more conservative.

## Dependencies

**Declaration file:** `requirements.txt`

**Prefer venv**: Before running scripts, activate the project-root virtual environment (e.g. `.venv/`). If it doesn't exist, create one first:

```bash
# Create venv and install dependencies (recommended)
python3 -m venv .venv
source .venv/bin/activate
pip install -r photo-grader/requirements.txt

# Or use the skill's setup script (checks + installs)
bash photo-grader/scripts/setup_deps.sh

# Before each session, activate venv
source .venv/bin/activate
```

### RawTherapee CLI (Required)

```bash
# macOS
# Install RawTherapee from the official package, then copy the standalone
# rawtherapee-cli into a directory in PATH (for example ~/.local/bin).
rawtherapee-cli -h  # verify it prints "RawTherapee, version ..., command line"

# Debian / Ubuntu
sudo apt install rawtherapee-cli

# Fedora / RHEL
sudo dnf install RawTherapee
```

> macOS note: always verify with `rawtherapee-cli -h`. If it exits with `133` / `SIGTRAP`, macOS likely blocked it before startup. This is common when an agent installs RawTherapee via Homebrew and the user has not explicitly opened/authorized the app or CLI yet. A user-installed and authorized Homebrew CLI can work; otherwise use the official standalone `rawtherapee-cli` from the RawTherapee package.

## Configuration

Copy `config.example.toml` to `config.toml` and edit to set your directories. See `config.example.toml` for all available options.

## Usage

```bash
# With absolute paths in grading_params.json (--raw-dir not needed)
python3 scripts/grade.py grading_params.json --output ~/Photos/graded

# With relative filenames in params (needs --raw-dir)
python3 scripts/grade.py grading_params.json \
    --raw-dir ~/Photos/RAW --output ~/Photos/graded

# Full resolution
python3 scripts/grade.py grading_params.json --no-resize

# Uniform mode: apply one parameter set to ALL files in a directory
# (useful for timelapse or batch-processing with identical settings)
python3 scripts/grade.py grading_params.json \
    --uniform-dir ~/data/timelapse --output ~/data/output/graded

# Preview
python3 scripts/grade.py grading_params.json --dry-run

# Export PP3 only (for manual inspection or external use)
python3 scripts/grade.py grading_params.json --pp3-only --pp3-output ./pp3_files/

# Fast export mode (skip heavy modules for speed)
python3 scripts/grade.py grading_params.json --fast-export

# Control lens correction and camera matching
python3 scripts/grade.py grading_params.json --lens-corr
python3 scripts/grade.py grading_params.json --no-lens-corr
python3 scripts/grade.py grading_params.json --auto-match
python3 scripts/grade.py grading_params.json --no-auto-match
```

| Option          | Description                                          | Default      |
| --------------- | ---------------------------------------------------- | ------------ |
| `params_json`   | Grading parameters JSON                              | required     |
| `--raw-dir`     | RAW files directory (only needed for relative paths) | from config  |
| `--uniform-dir` | Apply first param set to ALL files in directory      | —            |
| `--output`      | Output directory                                     | from config  |
| `--quality`     | JPEG quality (1-100)                                 | 95           |
| `--workers`     | Parallel workers                                     | auto (max 8) |
| `--overwrite`   | Overwrite existing files                             | off          |
| `--dry-run`     | Preview only                                         | off          |
| `--pp3-only`    | Only generate PP3 files, don't render                | off          |
| `--pp3-output`  | Directory for PP3-only output                        | `./pp3/`     |
| `--fast-export` | Use RT fast export mode (skip heavy modules)         | off          |
| `--lens-corr`   | Enable/disable lens correction                       | from config  |
| `--auto-match`  | Enable/disable Auto-Matched Camera Curve             | from config  |

> **Note**: `--uniform-dir` ignores the `file` field in the JSON and applies the first parameter set to every supported photo in the directory. Useful for timelapse sequences where all frames share one grading preset.

## Color Grading Features

All standard Lightroom parameters are supported with intelligent mapping:

### Fully Supported

- ✅ Exposure (stop-based)
- ✅ Contrast
- ✅ Highlights / Shadows / Whites / Blacks
- ✅ White Balance (temperature/tint)
- ✅ Vibrance & Saturation
- ✅ Parametric Tone Curve
- ✅ HSL Per-channel Adjustments (8 channels)
- ✅ Three-Way Color Grading
- ✅ Sharpening (RL Deconvolution)
- ✅ Noise Reduction (IWT/astronomy)
- ✅ Vignette
- ✅ Film Grain

### RawTherapee-Specific Features

- **Auto-Matched Tone Curve** (RT `[Exposure] HistogramMatching`): Matches in-camera JPEG tone for ~50 camera models
- **Lens Correction**: Automatic via lensfun database
- **Fast Export Mode**: Skip heavy modules for speed
- **16-bit Output**: TIFF/PNG at 16-bit depth

## Cross-Format Support

The `find_raw_file()` function intelligently matches filenames across camera brands and formats:

- **Absolute path mode**: If `grading_params.json` has `"file": "/path/to/DSC_0001.NEF"` and the file exists, it's used directly
- **Absolute path fallback**: If the absolute path doesn't exist, tries different extensions in the same directory
- **Relative path mode**: If `"file": "DSC_0001.NEF"`, searches under `--raw-dir` by stem name
- **Subdirectory prefix**: If a RAW file is in a subdirectory under `--raw-dir`, the output filename gets a prefix: `001_DSC_0001_暖春丝滑.jpg`

Stem-based matching works across formats:

- If `grading_params.json` says `DSC_0001.NEF` but the actual file is `DSC_0001.CR2`, it will still be found
- Also matches JPG and HEIC files: `IMG_0001.HEIC` or `DSC_0001.JPG`

## Agent Integration

1. **Check dependencies**: `bash scripts/setup_deps.sh`
2. **Ensure thumbnails**: use `photo-toolkit` first
3. **Get grading params**: use `photo_curator_prompt.md` prompt with multimodal LLM
4. **Run grading**: `python3 scripts/grade.py grading_params.json --raw-dir ... --output ...`
