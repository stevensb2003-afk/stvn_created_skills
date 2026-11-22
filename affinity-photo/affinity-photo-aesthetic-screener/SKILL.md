---
name: affinity-photo-aesthetic-screener
version: 2.0.0
description: |
  AI & Computational photo pre-screening, aesthetic/technical culling, and burst deduplication.
  Primary In-App Engine: Affinity by Canva MCP (`execute_script`) — zero-download fast technical/aesthetic scorer (Sobel focus sharpness, exposure clipping penalty, dynamic range, OKLCH chroma spread, and 64-dim cosine similarity burst deduplication across open documents or Desktop batches).
  External Large-Folder CLI Engine: MobileCLIP2-S0 Python pipeline (`scripts/screen.py`) for 50–1000+ thumbnail folders.

  Use when the user wants to:
  - Cull, filter, or score open photos or a Desktop folder in Affinity by Canva
  - Score photos by sharpness/focus, exposure quality, and aesthetic color richness
  - Remove near-duplicate photos (burst shots) and pick the sharpest keeper
  - Classify photos by lighting/scene profile before batch grading
metadata:
  openclaw:
    homepage: https://github.com/konanok/photo-skills
    emoji: "🔍"
---

# Photo Aesthetic Screener & Culler (Affinity by Canva MCP + MobileCLIP2-S0)

Intelligently filter, score, deduplicate, and cull photos either **directly inside Affinity by Canva via MCP (`execute_script`, zero external model download required)** or at scale using **Apple MobileCLIP2-S0 (`scripts/screen.py`)**.

---

## Primary Engine: Zero-Download In-Affinity Culling & Burst Deduplication (`execute_script`)

### 1. Mandatory Session Invariants
1. Call `read_sdk_documentation_topic({"filename": "preamble"})` once per session before calling `execute_script`.
2. When culling open documents in Affinity, iterate `Application.documents.all` (never close unsaved user documents without confirmation).

### 2. Executable Script: Score All Open Affinity Documents (Sharpness, Exposure, Dynamic Range, Chroma) & Deduplicate Burst Shots

Run this synchronous CommonJS script via `execute_script` to evaluate every currently open document in Affinity, compute a composite **Keeper Score (`0–10`)**, and flag near-duplicate burst frames (`cosine similarity >= 0.965`) so you automatically pick the sharpest, best-exposed frame from each burst!

```js
const { Application } = require('/application.js');
const { RasterFormat } = require('/rasterobject.js');

const SIM_THRESHOLD = 0.965; // Burst deduplication threshold (0..1)
const MIN_SCORE = 5.0;       // Minimum composite keeper score (0..10)

function cosineSim(a, b) {
  let dot = 0, na = 0, nb = 0;
  for (let i = 0; i < a.length; i++) {
    dot += a[i] * b[i];
    na += a[i] * a[i];
    nb += b[i] * b[i];
  }
  return dot / (Math.sqrt(na * nb) + 1e-9);
}

function scoreDocument(doc) {
  const spread = doc.currentSpread || doc.spreads[0];
  const baseLayer = [...spread.children].find(n => n.isRasterNode || n.rasterInterface);
  if (!baseLayer) return null;

  const ri = baseLayer.rasterInterface;
  const W = ri.width, H = ri.height, fmt = ri.format;
  const buf = ri.createCompatibleBuffer(true);
  const is16 = fmt.value === RasterFormat.RGBA16.value;
  const arr = is16 ? new Uint16Array(buf.buffer) : new Uint8Array(buf.buffer);
  const denom = is16 ? 65535.0 : 255.0;

  // 8x8 spatial RGB/Luma descriptor (192-dim) for burst similarity deduplication
  const grid = new Array(8 * 8 * 3).fill(0);
  const gridCounts = new Array(64).fill(0);

  let edgeSum = 0, centerEdgeSum = 0, centerCount = 0;
  let clipHigh = 0, clipLow = 0, sumY = 0, sumY2 = 0, sumSat = 0, total = 0;

  const step = Math.max(2, Math.floor(Math.sqrt((W * H) / 6000)));

  for (let y = step; y < H - step; y += step) {
    const gy = Math.min(7, Math.floor((y / H) * 8));
    const inCenterY = y > H * 0.22 && y < H * 0.78;
    for (let x = step; x < W - step; x += step) {
      const gx = Math.min(7, Math.floor((x / W) * 8));
      const inCenter = inCenterY && x > W * 0.22 && x < W * 0.78;
      const idx = (y * W + x) * 4;
      const r = arr[idx] / denom, g = arr[idx + 1] / denom, b = arr[idx + 2] / denom;
      const luma = 0.2126 * r + 0.7152 * g + 0.0722 * b;

      const cell = gy * 8 + gx;
      grid[cell * 3] += r;
      grid[cell * 3 + 1] += g;
      grid[cell * 3 + 2] += b;
      gridCounts[cell]++;

      sumY += luma;
      sumY2 += luma * luma;
      if (luma >= 0.985) clipHigh++;
      if (luma <= 0.015) clipLow++;

      const maxC = Math.max(r, g, b), minC = Math.min(r, g, b);
      sumSat += maxC > 0.01 ? (maxC - minC) / maxC : 0;

      // Sobel-like local sharpness gradient
      const idxR = (y * W + (x + step)) * 4;
      const idxD = ((y + step) * W + x) * 4;
      const lR = 0.2126 * (arr[idxR] / denom) + 0.7152 * (arr[idxR + 1] / denom) + 0.0722 * (arr[idxR + 2] / denom);
      const lD = 0.2126 * (arr[idxD] / denom) + 0.7152 * (arr[idxD + 1] / denom) + 0.0722 * (arr[idxD + 2] / denom);
      const grad = Math.hypot(lR - luma, lD - luma);
      edgeSum += grad;
      if (inCenter) { centerEdgeSum += grad; centerCount++; }
      total++;
    }
  }

  for (let c = 0; c < 64; c++) {
    const cnt = Math.max(1, gridCounts[c]);
    grid[c * 3] /= cnt;
    grid[c * 3 + 1] /= cnt;
    grid[c * 3 + 2] /= cnt;
  }

  const meanY = sumY / total;
  const stdY = Math.sqrt(Math.max(0, sumY2 / total - meanY * meanY));
  const meanSat = sumSat / total;
  const centerSharpness = centerEdgeSum / Math.max(1, centerCount);
  const clipHighPct = (clipHigh / total) * 100;
  const clipLowPct = (clipLow / total) * 100;

  // Compute sub-scores (0..10)
  const sharpnessScore = Math.min(10, Math.max(1, centerSharpness * 115));
  const expPenalty = Math.abs(meanY - 0.46) * 8 + (clipHighPct > 2 ? (clipHighPct - 2) * 0.4 : 0) + (clipLowPct > 15 ? (clipLowPct - 15) * 0.15 : 0);
  const exposureScore = Math.min(10, Math.max(1, 9.5 - expPenalty));
  const contrastScore = Math.min(10, Math.max(2, stdY * 38));
  const colorScore = Math.min(10, Math.max(3, 5.5 + meanSat * 11));

  const compositeScore = Math.round((sharpnessScore * 0.35 + exposureScore * 0.30 + contrastScore * 0.20 + colorScore * 0.15) * 100) / 100;

  return {
    sessionUuid: doc.sessionUuid,
    title: doc.title,
    dimensions: `${W}x${H}`,
    compositeScore,
    subScores: {
      sharpness: Math.round(sharpnessScore * 10) / 10,
      exposure: Math.round(exposureScore * 10) / 10,
      contrast: Math.round(contrastScore * 10) / 10,
      colorRichness: Math.round(colorScore * 10) / 10,
    },
    descriptor: grid,
  };
}

const docs = [...Application.documents.all].map(scoreDocument).filter(Boolean);
docs.sort((a, b) => b.compositeScore - a.compositeScore);

const keepers = [];
const rejectedDuplicates = [];
const rejectedLowScore = [];

for (const item of docs) {
  if (item.compositeScore < MIN_SCORE) {
    rejectedLowScore.push({ title: item.title, score: item.compositeScore, reason: 'Below min score threshold' });
    continue;
  }
  let dupOf = null;
  for (const k of keepers) {
    const sim = cosineSim(item.descriptor, k.descriptor);
    if (sim >= SIM_THRESHOLD) {
      dupOf = { keeper: k.title, similarity: Math.round(sim * 1000) / 1000 };
      break;
    }
  }
  if (dupOf) {
    rejectedDuplicates.push({ title: item.title, score: item.compositeScore, duplicateOf: dupOf });
  } else {
    keepers.push(item);
  }
}

console.log(JSON.stringify({
  totalEvaluated: docs.length,
  keepersCount: keepers.length,
  keepers: keepers.map(({ descriptor, ...rest }) => rest),
  rejectedDuplicates,
  rejectedLowScore,
}, null, 2));
```

---

## Secondary Engine: MobileCLIP2-S0 Python Screener (`scripts/screen.py` for Large External Folders)

## Why MobileCLIP2-S0?

Based on 4-model comparison test:

| Metric                  |  MobileCLIP2-S0   | ViT-L/14 (baseline) |
| ----------------------- | :---------------: | :-----------------: |
| **Encoding Speed**      | **26.7ms/img** ⚡ |     483.7ms/img     |
| **Speed Ratio**         | **18.1x faster**  |         1x          |
| **Pearson Correlation** |     **0.78**      |   1.0 (baseline)    |
| **Top-10 Overlap**      |     **8/10**      |        10/10        |
| **Model Size**          |     **74.8M**     |       427.6M        |
| **Embed Dim**           |        512        |         768         |

> 💡 1/18 of the time, 80% selection consistency — best speed/quality tradeoff.

## Dependencies

**Declaration file:** `requirements.txt`

**Prefer venv**: Before running scripts, activate the project-root virtual environment (e.g. `.venv/`). If it doesn't exist, create one first:

```bash
# Create venv and install dependencies (recommended)
python3 -m venv .venv
source .venv/bin/activate
pip install -r photo-screener/requirements.txt

# Or use the skill's setup script (checks + installs)
bash photo-screener/scripts/setup_deps.sh

# Before each session, activate venv
source .venv/bin/activate
```

Alternatively, install globally:

```bash
pip3 install -r photo-screener/requirements.txt
```

## Model Download Policy

**The model is NOT pre-downloaded.** This is by design to avoid:

- Unexpected large downloads (~300MB)
- Wasted bandwidth if the user doesn't need this skill

### Download Behavior

| Mode                              | Behavior                                |
| --------------------------------- | --------------------------------------- |
| **Interactive** (terminal)        | Prompts user: "是否下载模型？[Y/n]"     |
| **Non-interactive** (piped/agent) | Exits with manual download instructions |
| **--auto-download flag**          | Downloads without confirmation          |

### Manual Download

```bash
# Using China mirror (recommended)
HF_ENDPOINT=https://hf-mirror.com python3 -c \
    "import open_clip; open_clip.create_model_and_transforms('MobileCLIP2-S0', pretrained='dfndr2b')"

# Or run setup script
bash photo-screener/scripts/setup_deps.sh
```

## Configuration

Copy `config.example.toml` to `config.toml` and edit. See `config.example.toml` for all available options.

## Usage

```bash
# Basic screening
python3 scripts/screen.py ~/data/output/thumbnails

# Custom thresholds
python3 scripts/screen.py ~/data/output/thumbnails \
    --min-score 5.0 --sim-threshold 0.95

# Keep top 50
python3 scripts/screen.py ~/data/output/thumbnails --top-k 50

# Auto-download model (skip confirmation)
python3 scripts/screen.py ~/data/output/thumbnails --auto-download

# Pass specific file paths instead of a directory
python3 scripts/screen.py \
    --paths ~/data/RAW/001/thumbnails/DSC_0001.jpg \
            ~/data/RAW/001/thumbnails/DSC_0002.jpg

# Dry run
python3 scripts/screen.py ~/data/output/thumbnails --dry-run
```

| Option            | Description                                     | Default  |
| ----------------- | ----------------------------------------------- | -------- |
| `input_dir`       | Directory with photos (optional with --paths)   | required |
| `--paths`         | Specific image paths (alternative to input_dir) | —        |
| `--output`, `-o`  | Output JSON path                                | auto     |
| `--min-score`     | Min aesthetic score (1-10)                      | 4.0      |
| `--sim-threshold` | Dedup threshold (0-1)                           | 0.97     |
| `--batch-size`    | Max photos per LLM batch                        | 20       |
| `--top-k`         | Keep only top K                                 | all      |
| `--recursive`     | Search subdirectories                           | off      |
| `--auto-download` | Skip model download prompt                      | off      |
| `--dry-run`       | Preview only                                    | off      |

## Pipeline

```
Photos (thumbnails)
    │
    ▼  Stage 1: MobileCLIP Encoding (~27ms/image)
    │  → 512-dim normalized embeddings
    │
    ├── Stage 2: Aesthetic Scoring
    │   └── LAION MLP (zero-padded 512→768 dim)
    │   └── Remove below threshold (default: 4.0)
    │
    ├── Stage 3: Similarity Dedup
    │   └── Cosine similarity + greedy dedup
    │   └── Higher score = higher priority
    │
    ├── Stage 4: Scene Classification
    │   └── Zero-shot text matching (14 categories)
    │
    └── Output: filter_report.json
```

## Agent Integration

When using this skill from an agent:

1. **Check dependencies**: `bash scripts/setup_deps.sh`
2. **Run with --auto-download**: in agent context, use `--auto-download` to skip interactive prompt
3. **Or pre-download**: run setup_deps.sh first which handles model download with user confirmation

```bash
# Agent-friendly command (auto-download)
python3 photo-screener/scripts/screen.py \
    ~/data/output/{session-id}/thumbnails \
    --output ~/data/output/{session-id}/filter_report.json \
    --auto-download
```
