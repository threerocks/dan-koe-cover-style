<div align="center">

# Dan Koe Cover Style (`dan-koe-cover`)

**An Editorial-to-Visual Agent Skill for Creating Scroll-Stopping 5:2 Monochrome Article Covers**

[![License: MIT](https://img.shields.io/badge/License-MIT-111111.svg?style=flat-square)](./LICENSE)
[![Aspect Ratio: 5:2](https://img.shields.io/badge/Default_Ratio-5%3A2_Panoramic-111111.svg?style=flat-square)](#visual-dna-empirical-invariants)
[![Model Agnostic](https://img.shields.io/badge/Image_Models-100%25_Model--Agnostic-111111.svg?style=flat-square)](#model-agnostic-by-design)
[![Pixel QA](https://img.shields.io/badge/QA_Script-Automated_5--Gate_Audit-111111.svg?style=flat-square)](#automated-pixel-qa-cli)

*Turn any article, rough paragraph, or single headline into a high-tension, zero-cliché, 5:2 monochrome editorial cover — backed by empirical forensics of 37.5M+ views of Dan Koe's X Articles.*

</div>

---

![Dan Koe Cover Skill Blind-Generated Showcase Gallery](./assets/hero_showcase_grid.jpg)

## Why This Skill Exists

Most prompts trying to imitate Dan Koe's article covers fail for one reason: they only copy the **surface filter** ("black and white illustration") while missing the **cognitive engine** behind why his covers stop the scroll and pull millions of views.

Based on a pixel-level and editorial forensic audit of **12 original Dan Koe X Articles** (totaling **37,530,993 views**, median **1.72M**, peak **13.78M** — see full monographs in [visual_dna.md](./research/analysis/visual_dna.md) and [metaphor_engine.md](./research/analysis/metaphor_engine.md)), this Skill encodes the complete system:

- **Non-Literal Contrarian Translation** — Explicitly quarantines 1st-order stock clichés (robots, glowing circuit brains, coffee mugs, laptops on beaches, dollar signs, smiling portraits) before ideation begins.
- **Split-Channel Curiosity Circuit (`Image ↔ Headline`)** — The cover never repeats the title; it creates a 0.3-second visual arrest + semantic friction gap that compels the reader to click.
- **Monumental 5:2 Void Architecture** — Choreographs Left, Center, and Right thirds explicitly for the `2.50:1` panoramic strip (honoring user-specified overrides like `2.35:1` or `16:9`), anchored in 45–75% true `#000000` pitch-black negative space, 0% color, and 0 text.
- **Model-Agnostic by Design** — Decouples creative direction from image-model lock-in. Use **any** image generator you prefer (Seedream, Midjourney, Imagen, Flux, GPT Image, local models, etc.) and verify every output with the bundled Python QA tool.

---

## End-to-End 5-Phase Pipeline

```mermaid
flowchart LR
    A["Input<br/>(Title / Paragraph / Article)"] --> B["Phase 1<br/>Editorial MRI"]
    B --> C["Phase 2<br/>Anti-Cliché Quarantine &<br/>3-Lane 25-pt Scoring"]
    C --> D["Phase 3<br/>Visual DNA & 6-Slot<br/>5:2 Prompt Assembly"]
    D --> E["Phase 4<br/>Generate via User's<br/>Chosen Image Model"]
    E --> F["Phase 5<br/>qa_check_cover.py +<br/>7 Visual Ship Gates"]
    F -- "Any Gate Fails" --> D
    F -- "PASS" --> G["Final 5:2 Cover +<br/>300px Mobile Preview"]
```

| Phase | Core Responsibility | Key Artifact / Gate |
| :--- | :--- | :--- |
| **1. Editorial MRI** | Extracts Surface Topic, Contrarian Core, Binary Polarity (`Force A ↔ Force B`), Emotional Vector, and Input-Adaptive Anchors (works on a single headline, short paragraph, or full long-form essay). | 5 structured editorial invariants |
| **2. Anti-Cliché Quarantine & Ideation** | Writes a mandatory 5–8 item `DO NOT DRAW` blacklist, generates 3 divergent Concept Cards across different archetypes, and scores them on a 5-axis rubric. | Winner **≥ 20/25** (no axis `< 3`) + 5 Conceptual Ship Gates |
| **3. Visual DNA & Prompt Assembly** | Selects 1 of 3 exact rendering families (`A`/`B`/`C`) + 1 of 4 panoramic `5:2` spatial architectures (`I`–`IV`), choreographing Left / Center / Right thirds and single-source lighting. | Universal 6-slot English prompt |
| **4. Generation (User's Choice)** | Runs on whichever image generator/model the user specifies or has configured — or outputs the copy-ready prompt for external use. Includes `5:2` / `21:9` / `16:9` safe-band adaptation. | Raw generated cover |
| **5. Dual Verification** | Runs automated pixel forensics (`qa_check_cover.py`) + visual inspection of both full `5:2` artwork and `300px` mobile squint-test thumbnail. Single targeted retry if any gate fails. | **5/5 Pixel QA + 7/7 Ship Gates PASS** |

---

## Visual DNA: Empirical Invariants

Measured directly across all 12 original high-resolution Dan Koe X Article covers:

| Invariant | Empirical Baseline (12/12 Originals) | Enforcement in Skill |
| :--- | :--- | :--- |
| **Aspect Ratio** | Exact `5:2` (`2.50:1`, e.g., `2912×1165`, `1920×768`) | Default `5:2` + `--crop-5-2` & `--crop-anchor` utility |
| **Color Saturation** | **0.0%** colored pixels (`12/12` strictly achromatic) | Zero accent hues, zero sepia/blue/warm tint |
| **Pure Black Void (`#000000`)** | **40.1%–79.6%** (Mean: **52.3%**, Upper-half mean: **61.2%**) | Sky-Replacement Rule replacing skies/walls with `#000000` abyss |
| **Stark White Magnet (`#FFFFFF`)** | **2.4%–22.6%** (Typical: **5%–15%**, Mean: **8.6%**) | Single directional light source creating an instant focal magnet |
| **Text / Watermarks** | **0 / 12** covers contain readable text or logos | 100% pure borderless illustration (native platform title carries copy) |
| **Human Presence** | **0 or 1** solitary human (`0/12` smiling frontal faces) | Back-views, 90° profiles, silhouettes, or visceral macro anatomy |

### 3 Exact Rendering Families
- **Family A — Seinen Manga Pen-and-Ink + 1–2 Flat Cel Grays** *(8/12 corpus)*: Archival G-pen linework, parallel contour hatching, solid `#000000` spot blacks, flat unblended cel grays, zero soft gradients (*Tsutomu Nihei / Katsuhiro Otomo / Kentaro Miura* lineage).
- **Family B — 1-Bit Binary Stipple / Scratchboard Engraving Noir** *(3/12 corpus)*: Zero smooth grays — tonal depth sculpted purely from stochastic stipple dots (`B1`), white-on-black scratchboard engraving (`B2`), or luminous pointillist halos behind solid `#000000` silhouettes (`B3`).
- **Family C — Weathered Stone / Distressed Graphic-Noir Lithograph** *(1/12 corpus)*: Chunky ink contours, cracked marble textures, harsh low raking light against a 100% `#000000` sky (*Sin City* meets distressed stone relief).

### 6 Reusable Cover Archetypes
1. **The Abyssal Threshold** *(Scale-Dwarfed Solitude — #1 viral ceiling, 6.81M avg views)*
2. **The Anachronistic Collision** *(Contrarian Era / World Fusion)*
3. **The Kinetic Anchor Metaphor** *(Physical Law / Core Parable Literalized)*
4. **Macro Anatomical Synecdoche** *(Internal Faculty as Monument)*
5. **The Anti-Vision Nightmare** *(Existential/Systemic Threat Literalization)*
6. **The Monastic Sanctuary** *(Luminous Solitude / Anti-Hustle Oasis)*

---

## Blind Benchmark Verification (4 Real Tests)

To verify that the Skill captures Dan Koe's underlying logic — rather than merely memorizing examples — we stripped all cover URLs and visual hints from real articles and ran **4 strictly blind end-to-end tests** across two completely different image models (including a **100% out-of-sample 16-word short input**). Every single run passed **5/5 automated pixel QA** and **7/7 visual ship gates**:

### 1. Full Article — *How to become disgustingly self-disciplined*
> **Blind Concept (24/25 · Kinetic Anchor)**: Mined Section I's rocket launch fuel metaphor (`85–90%` fuel burned escaping gravity) and independently converged on the same asymmetric left-smoke / right-rocket `5:2` geometry as Dan Koe's original cover.  
> **Pixel QA**: `5/5 PASS` · `2.502:1` · `0.00%` color · `70.6%` `#000000` void (`82.5%` upper half) · `4.4%` `#FFFFFF` magnet

![Test 1: Self-Discipline](./assets/showcase_01_self_discipline.jpg)

### 2. Full Article — *The most lucrative AI business to start in 2027*
> **Blind Concept (24/25 · Abyssal Threshold)**: Quarantined all robot/HUD/AI clichés; dramatized *"singular human creative direction vs. infinite automated AI slop"* as a lone back-turned figure confronting one blazing white doorway between colossal canyon walls of identical blank monoliths.  
> **Pixel QA**: `5/5 PASS` · `2.499:1` (`3024×1210`) · `0.00%` color · `53.0%` `#000000` void (`67.9%` upper half) · `3.2%` `#FFFFFF` magnet

![Test 2: AI Business 2027](./assets/showcase_02_ai_business_2027.jpg)

### 3. Full Article — *How to remember everything you read (stop trying)*
> **Blind Concept (24/25 · Kinetic Anchor — Cybernetic Helmsman)**: Mined the essay's Greek root `kybernētēs` (helmsman steering by goal/error signal rather than passive note hoarding) into a solitary back-turned navigator gripping a wheel through black storm waves toward one distant white beacon.  
> **Pixel QA**: `5/5 PASS` · `2.502:1` · `0.00%` color · `66.5%` `#000000` void (`85.6%` upper half) · `3.9%` `#FFFFFF` magnet

![Test 3: Remember Everything You Read](./assets/showcase_03_remember_reading.jpg)

### 4. 100% Out-of-Sample Short Input (16 Words Only) — *The One-Human Business: How To Earn In The Age of AI*
> **Input**: Title + 1-line subtitle ONLY (*"Your interests + social media + AI = modern business"*), completely excluded from all research references.  
> **Blind Concept (24/25 · The Sovereign Lever)**: Elevated the equation into Archimedes' asymmetric leverage — one tiny calm back-turned human resting a single palm on a long iron lever beam across silent `#000000` space to effortlessly hoist a colossal fractured monolith off the ground.  
> **Pixel QA**: `5/5 PASS` · `2.499:1` (`3024×1210`) · `0.00%` color · `78.7%` `#000000` void (`89.5%` upper half) · `3.8%` `#FFFFFF` magnet

![Test 4: The One-Human Business](./assets/showcase_04_one_human_business.jpg)

---

## Installation

This repository follows the standard `.agents/skills/<skill-name>/` layout compatible with **Antigravity**, **Claude Code**, **Cursor**, **Codex**, and the `skills` CLI.

### Option 1: Install via `skills` CLI (Recommended)
```bash
npx skills add threerocks/dan-koe-cover-style
```

### Option 2: Install Globally for Antigravity / Claude Code
```bash
git clone https://github.com/threerocks/dan-koe-cover-style.git

# Antigravity global skills
cp -r dan-koe-cover-style/.agents/skills/dan-koe-cover ~/.gemini/config/skills/dan-koe-cover

# Claude Code / universal ~/.agents global skills
cp -r dan-koe-cover-style/.agents/skills/dan-koe-cover ~/.agents/skills/dan-koe-cover
```

### Option 3: Project-Local Installation
Copy `.agents/skills/dan-koe-cover/` into your project's `.agents/skills/` directory.

---

## Usage

Simply provide a **title**, **short paragraph/quote**, or **full article** (in Chinese or English) and tell your Agent which mode you want:

- **Direct Generation Mode (default)**:
  > *"Use `dan-koe-cover` to design and generate a 5:2 cover for this article: [paste article / title]."*
  > *"用 Dan Koe 风格帮我为这篇文章生成一张 5:2 封面图：[粘贴标题或正文]"*

- **Brainstorm / Prompt-Only Mode** (review 3 scored concepts before generating, or paste the prompt into your own model):
  > *"Use `dan-koe-cover` in brainstorm mode: give me 3 scored cover concepts and the winning English prompt for《为什么越努力学 AI 工具的人，越容易被时代淘汰？》"*

- **Custom Aspect Ratio Override**:
  > *"Use `dan-koe-cover` with a `2.35:1` WeChat Official Account banner ratio for this essay..."*

---

## Model-Agnostic by Design

`dan-koe-cover` intentionally does **not** dictate or bundle any specific image-generation vendor or paid API. You choose the model (Midjourney, Seedream, Imagen, Flux, GPT Image, local diffusion, etc.), and the Skill provides:
1. A universal, model-agnostic **6-slot English prompt** engineered for crisp graphic contrast;
2. Clear **aspect-ratio adaptation rules** for models natively supporting `5:2` vs. models capped at `21:9` or `16:9` (middle-65% vertical safe-band framing);
3. A standalone Python QA & crop tool to verify and finalize any generated image.

---

## Automated Pixel QA CLI

The bundled [`qa_check_cover.py`](./.agents/skills/dan-koe-cover/scripts/qa_check_cover.py) (requires `Python 3` + `Pillow`) validates **12/12 real Dan Koe originals with zero false positives** and audits any generated cover against all 5 pixel gates:

```bash
# Audit an existing 5:2 cover and generate a 300px mobile squint-test thumbnail
python3 .agents/skills/dan-koe-cover/scripts/qa_check_cover.py path/to/cover.png --make-thumbnail

# Crop a 21:9 or 16:9 output cleanly to exact 5:2 with configurable vertical anchor, then audit
python3 .agents/skills/dan-koe-cover/scripts/qa_check_cover.py raw_16x9.png \
  --crop-5-2 final_5x2.png \
  --crop-anchor top \
  --make-thumbnail

# Machine-readable JSON output for automated agent loops
python3 .agents/skills/dan-koe-cover/scripts/qa_check_cover.py cover.png --json-only
```

- `--crop-anchor`: accepts `top`, `center` (default), `bottom`, or any float `0.0`–`1.0` so tall spires/monoliths never get clipped when trimming `16:9` → `5:2`.
- Exit codes: `0` = `PASS` / `WARN`, `1` = `FAIL`, `2` = input/dependency error.

---

## Repository Structure

```text
dan-koe-cover-style/
├── .agents/skills/dan-koe-cover/          # Installable Agent Skill package
│   ├── SKILL.md                           # Main 5-phase operational runbook
│   ├── references/
│   │   ├── metaphor-engine.md             # 3 laws, 6 archetypes, 3-order ladder, 25-pt rubric
│   │   ├── visual-dna.md                  # 6 pixel invariants, 3 families (A/B/C), 4 5:2 architectures
│   │   └── prompt-templates.md            # 6-slot prompt skeleton, 3 examples, aspect-ratio guide, retry fixes
│   └── scripts/
│       └── qa_check_cover.py              # 5-gate monochrome/void/ratio auditor & 5:2 crop utility
├── assets/                                # Blind-generated showcase gallery images
├── research/analysis/                     # Empirical forensic research monographs
│   ├── visual_dna.md                      # Quantitative pixel & composition audit of 12 X covers
│   └── metaphor_engine.md                 # Full article-to-cover metaphor translation study
├── LICENSE                                # MIT License
└── README.md
```

---

## Credits & Disclaimer

- Inspired by the editorial visual language of [Dan Koe (@thedankoe)](https://x.com/thedankoe/articles). This is an independent educational & creative-direction analysis project and is not affiliated with or endorsed by Dan Koe.
- All showcase images in `assets/` are original AI-generated test renders produced by this Skill's blind benchmark.

## License

Released under the [MIT License](./LICENSE).
