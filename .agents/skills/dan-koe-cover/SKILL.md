---
name: dan-koe-cover
description: >-
  Generates Dan Koe-style 5:2 panoramic monochrome article covers using a full
  Editorial-to-Visual metaphor engine, visual DNA prompt architecture, image
  generation, and automated pixel QA. Use when the user asks for a Dan Koe
  style cover, X Article cover, 5:2 cover art, black-and-white manga metaphor
  cover, Dan Koe 风格封面图, 文章封面, 5:2 封面图, 黑白漫画隐喻封面, or wants
  to turn an article, paragraph, or title into a scroll-stopping monochrome
  editorial cover.
---

# Dan Koe Article Cover Skill

## Core Philosophy

Do **not** merely imitate a monochrome ink filter ("模仿形"). Encode the full **Editorial-to-Visual engine** behind Dan Koe's high-reach X Article covers:
1. **Contrarian Metaphor Extraction** — Never illustrate surface keywords; extract the essay's contrarian core, binary polarity, or internal physical parable.
2. **Split-Channel Curiosity Circuit (`Image ↔ Headline`)** — The cover and headline never say the same thing twice. Visual arrest + semantic friction compels the click.
3. **Monumental 5:2 Void Architecture** — Default aspect ratio is **exact `5:2` (`2.5:1`)** panoramic cinema strip (honor explicit user overrides such as `2.35:1` WeChat cover or `16:9` only when explicitly requested), anchored in 45–75% pure `#000000` pitch-black negative space, 0% color, and 0 text.
4. **Zero-Cliché & Reader-Avatar Discipline** — Quarantine stock tropes before brainstorming; enforce solitary anonymity (0 or 1 human, never a smiling frontal portrait) so the viewer steps directly into the frame.

## Reference & Script Map (Progressive Disclosure)

Load these modular references as you enter each phase:
- **Conceptual Engine** (6 archetypes, input-adaptive MRI, 3-order ladder, 25-pt rubric): [metaphor-engine.md](./references/metaphor-engine.md)
- **Visual DNA** (6 mathematical invariants, 3 rendering families A/B/C, 4 spatial architectures, 10 anti-patterns): [visual-dna.md](./references/visual-dna.md)
- **Prompt Architecture** (6-slot model-agnostic skeleton, 3 family examples, aspect-ratio adaptation, retry fixes): [prompt-templates.md](./references/prompt-templates.md)
- **Automated Pixel QA** (5-gate monochrome/void/ratio audit, `--crop-5-2`, `--crop-anchor`, `--make-thumbnail`): [qa_check_cover.py](./scripts/qa_check_cover.py)

## Execution Mode Selection

Determine the user's preferred workflow from their request:
- **Direct Generation Mode (default)** — User provides a title, excerpt, or full article and wants a finished cover. Run Phases 1–3 transparently, auto-select the highest-scoring concept (≥ 20/25), and immediately generate + QA the cover in Phases 4–5.
- **Brainstorm / Selection Mode** — User explicitly asks to *"brainstorm concepts first"*, *"give me options before generating"*, or *"only write prompts"*. Run Phases 1–3, present the 3 scored Concept Cards (and winning prompt if requested), and wait for selection before Phase 4.

---

## End-to-End 5-Phase Workflow

### Phase 1: Editorial MRI (Content Deconstruction)

Read [metaphor-engine.md](./references/metaphor-engine.md) for input-adaptive rules (Single Title / Short Paragraph / Full Article). Before thinking about visuals, extract **5 structured invariants**:
1. **Surface Topic** — What a lazy skimmer *thinks* the piece is about (e.g., *"AI business"*, *"reading notes"*).
2. **Contrarian Core** — The counterintuitive or philosophical thesis underneath (e.g., *"taste and curation beat synthetic volume"*).
3. **Binary Polarity (`Force A ↔ Force B`)** — Name the opposing clash explicitly (e.g., *Tiny Solitary Self ↔ Infinite Overwhelm*, *Timeless Analog Craft ↔ Algorithmic Acceleration*).
4. **Dominant Emotional Vector** — Pick ONE: `Sublime Awe / Defiance` | `Existential Recognition` | `Contrarian Intrigue` | `Primal Focus` | `Monastic Relief`.
5. **Anchor Scan**:
   - *Full Article*: Mine Section I–II (first ~40%) for concrete physical forces, parables, or historical figures explaining the essay's mechanism.
   - *Short Paragraph / Quote*: Isolate the strongest action verb or noun clash and elevate it into physical/spatial tension.
   - *Single Title*: Unpack parenthetical twists (`(stop trying)`, `(not AI)`), binary contrasts (`X is dead / Y is here`), and extreme modifiers (`disgustingly`, `delusional`).

### Phase 2: Anti-Cliché Quarantine & 3-Lane Concept Generation

Never jump straight from input to image prompt. Execute all three gates in order:
1. **Write a 5–8 Item `DO NOT DRAW` Blacklist** — Explicitly ban all 1st-order literal tropes triggered by the surface topic (robots, glowing circuit brains, laptops on beaches, lightbulbs, dollar signs, alarm clocks, gym weights, smiling creators, puppet strings).
2. **Generate 3 Structurally Distinct Concept Cards** across **3 different archetypes** (using the strict 4-Line Concept Card format in [metaphor-engine.md](./references/metaphor-engine.md)):
   - **Lane A** — Contrarian / Anachronistic / Sanctuary (*Archetype 2 or 6*)
   - **Lane B** — Scale / Abyss / Physical Anchor (*Archetype 1 or 3* — highest viral ceiling)
   - **Lane C** — Anatomical / Psychological Literalization (*Archetype 4 or 5*; prefer existential architectural scale over claustrophobic body horror)
3. **Score All 3 on the 25-Point Rubric** (5 axes × 1–5: Visual Tension & Scale, Conceptual Depth, Feed Stopping Power, Anti-Cliché Originality, Headline Synergy):
   - **Ship Threshold**: Winner must score **≥ 20/25** with **no single axis < 3** and pass all 5 conceptual ship gates (standalone fine-art test, ≤1 solitary non-smiling human, anti-gore calibration, 5:2 horizontal logic).
   - If no candidate hits 20/25, re-ideate using the 3 Forcing Questions in [metaphor-engine.md](./references/metaphor-engine.md).

### Phase 3: Visual DNA & 5:2 Spatial Prompt Assembly

Read [visual-dna.md](./references/visual-dna.md) and [prompt-templates.md](./references/prompt-templates.md). Use this routing matrix to pair the winning concept with exact visual execution:

| Editorial Register / Winning Archetype | Rendering Family (Pick ONE) | Best 5:2 Spatial Architecture |
| :--- | :--- | :--- |
| Vast journeys, megastructures, traps, machines, study rooms (*Arch 1, 2, 3, 5*) | **Family A** — Seinen Manga Pen-and-Ink + 1–2 Flat Cel Grays | **I. Portal Funnel** or **II. Triptych Centerpiece** or **III. Two-Pole** |
| Existential abysses, philosophers, cosmic solitude, quiet craft (*Arch 1, 2, 6*) | **Family B** — 1-Bit Binary Stipple / Scratchboard (`B1` / `B2` / `B3`) | **III. Two-Pole Counterbalance** or **I. Proscenium Clearing** |
| Strategy, power dynamics, ancient relics, battlefield stakes (*Arch 3*) | **Family C** — Weathered Stone / Distressed Graphic-Noir Lithograph | **II. Triptych / Western Standoff Wide** |
| Cognitive mastery, focus, human nature, mystery-box clues (*Arch 4*) | **Family A** — Anatomical Seinen Ink + Flat Light-Gray Cel | **IV. Sculptural Macro in Void** or **II. Symmetrical Centerpiece** |

Assemble the **6-Slot English Image Prompt** using [prompt-templates.md](./references/prompt-templates.md):
1. Copy the chosen Rendering Family's exact art-direction descriptor block (never blend families ambiguously).
2. Lock **5:2 (`2.5:1`)** panoramic framing (or explicit user override) and choreograph **Left Third**, **Center Third**, and **Right Third** explicitly.
3. Enforce **Sky-Replacement Rule** (45–75% solid `#000000` pitch-black void anchoring sky/background) + **single directional light source** carving a **5–15% `#FFFFFF` focal magnet**.
4. Lock **0% color**, **0 readable text/logos/watermarks**, **0 photorealism/3D CGI/gray fog**, and inject the Phase 2 `DO NOT DRAW` items as explicit negative constraints.

### Phase 4: Image Generation (Model-Agnostic — User's Choice)

This skill focuses strictly on **editorial metaphor extraction, visual DNA prompt engineering, and 5:2 quality verification** — it never dictates or locks in a specific image model or vendor:
- **User specifies a tool/model** — Invoke the exact tool, model, or workflow the user chose, passing the complete 6-slot English prompt and requesting `5:2` (or that model's widest panoramic ratio).
- **User asks to generate directly without specifying a model** — Use whichever image-generation tool/skill the user already has configured in their environment (or ask the user which generator they want to use if ambiguous).
- **Prompt-only / external generation** — Deliver the winning Concept Card and copy-ready 6-slot English prompt so the user can run it in any model they prefer.
- **Aspect-Ratio Adaptation**: If the user's chosen model does not natively support `5:2` (e.g., caps at `21:9` or `16:9`), keep key vertical subjects inside the **middle-65% horizontal safe band** with generous `#000000` upper sky headroom, then cleanly trim to exact `5:2` in Phase 5 via `qa_check_cover.py --crop-5-2 --crop-anchor center|top|bottom`.

### Phase 5: Dual Verification (Pixel QA + Visual Ship Gates)

Whenever an image file is generated, verify it rigorously before delivery:
1. **Run Automated Pixel QA** (add `--crop-5-2` first if raw aspect ratio is outside `2.35–2.65`, unless the user explicitly requested a different aspect ratio):
   ```bash
   python3 .agents/skills/dan-koe-cover/scripts/qa_check_cover.py "<image_path>" --make-thumbnail
   ```
2. **Inspect Both Full Image & 300px Mobile Thumbnail** against all **7 Ship Gates**:
   - [ ] **Gate 1 — Exact 5:2 (`2.5:1`)** panoramic borderless framing (or explicit user override).
   - [ ] **Gate 2 — Zero Text / Watermarks** (books/papers contain only abstract illegible ink lines).
   - [ ] **Gate 3 — Zero Color Leak** (`0.0%` colored pixels; zero sepia, blue, or amber cast).
   - [ ] **Gate 4 — True `#000000` Void Anchor** (`35–82%` pure black overall; strong upper-half void).
   - [ ] **Gate 5 — Authentic Graphic Medium** (crisp ink + flat cel gray, binary stipple, or distressed stone — zero photorealism, 3D CGI, or muddy airbrushed fog).
   - [ ] **Gate 6 — Solitude & Anonymity** (0 or 1 human, back-view / 90° profile / silhouette / macro; never a smiling frontal face).
   - [ ] **Gate 7 — 2-Second 300px Mobile Squint Test** (silhouette, white focal magnet, and headline tension read instantaneously at 300px wide).
3. **Single Targeted Retry Rule**: If **any** gate fails, diagnose the exact root cause, append the matching corrective snippet from [prompt-templates.md](./references/prompt-templates.md), regenerate **once**, and re-run `qa_check_cover.py`.

---

## Output Delivery Template

Present the final deliverable concisely using this structure:
1. **Editorial MRI & Anti-Cliché Quarantine**: Contrarian Core, Binary Polarity, and 5–8 blacklisted clichés.
2. **3-Lane Scored Concepts**: Concise 4-line cards + 25-point score table highlighting the winner and its `Image ↔ Headline` curiosity circuit.
3. **Art Direction Lock**: Selected Rendering Family (`A`/`B`/`C`) + 5:2 Spatial Architecture (`I`–`IV`).
4. **Final Image Prompt**: Complete 6-slot English prompt inside a copyable code block.
5. **Generated Cover & QA Scorecard** *(when generated)*: Clickable `file://` links to the final 5:2 cover and 300px thumbnail, plus the `qa_check_cover.py` verdict and metrics.
