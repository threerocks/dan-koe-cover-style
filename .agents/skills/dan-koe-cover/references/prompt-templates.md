# Dan Koe 5:2 Prompt Architecture, Examples & Aspect-Ratio Guide

---

## 1. The 6-Slot Master Prompt Skeleton

Assemble every final **English** image prompt in this exact sequence so models lock style, framing, void ratio, and exclusions cleanly:

```text
[SLOT 1: Medium & Exact Rendering Family (A, B1/B2/B3, or C descriptor block)]
+ [SLOT 2: Camera Angle, Lens Focal Length & 5:2 Spatial Architecture (I–IV)]
+ [SLOT 3: Solitary Subject (0–1 human, back-view/90° profile/silhouette/macro) & Quiet or Defiant Action]
+ [SLOT 4: Explicit 5:2 Horizontal Choreography — Left Third | Center Third | Right Third]
+ [SLOT 5: Single Directional Light Source + Sky-Replacement #000000 Void (45–75%) + 5–15% #FFFFFF Focal Magnet]
+ [SLOT 6: Strict Negative Constraints (zero color, zero text/watermarks, zero photorealism/3D/fog + Stage-2 Blacklist exclusions)]
```

### Slot-Writing Discipline
- **Be concrete, not abstract**: Never write *"representing discipline"* or *"symbolizing AI"*. Describe physical ink forms, scale ratios, posture, light direction, and `#000000` vs. `#FFFFFF` placement.
- **Name the Left, Center, and Right thirds explicitly**: Image models default to square-centered subjects unless you tell them what occupies the left third, center third, and right third of the `5:2` strip.
- **Enforce the Sky-Replacement Rule explicitly**: Write *"completely empty solid pitch-black #000000 void sky/background"* — never *"dark night sky"* alone (which models render as hazy navy/gray clouds).
- **Keep books/papers illegible**: If manuscripts or bookshelves appear, write *"illegible abstract ink squiggles with zero readable letters or words."*

---

## 2. Three Complete Reference Prompt Examples (One Per Family)

### Example A — Family A (Seinen Manga Pen-and-Ink + Flat Cel Gray) | Architecture I (Portal Funnel)
- **Editorial Input**: *"Everyone is obsessed with prompting AI faster, but speed without taste just multiplies mediocrity. The future belongs to editors, not factories. Throw away 90% of what you generate."*
- **Winning Concept**: *Abyssal Threshold* — A lone back-turned figure standing on a dark rocky ledge before an enormous roaring waterfall of blank white paper sheets cascading into a pitch-black abyss, reaching out calmly to catch ONE single luminous sheet.
- **Assembled Prompt**:
  ```text
  High-contrast monochrome Japanese seinen manga pen-and-ink illustration in the style of Tsutomu Nihei and Katsuhiro Otomo, crisp black archival G-pen linework with intricate parallel contour hatching, heavy solid pitch-black #000000 spot-black ink fills, strictly 1-2 flat unblended cel-shaded midtone grays, zero soft gradients, zero airbrushing. Ultra-wide 5:2 panoramic establishing shot (2.5:1 cinema strip), 24mm wide-angle eye-level perspective, Portal Funnel composition. On a jagged dark rocky cliff ledge on the right, a tiny solitary figure wearing a simple coat stands strictly seen from behind, calm and motionless, extending one hand to catch a single floating blank sheet of paper. Left third and left-center third: a colossal, towering waterfall made entirely of thousands of blank fluttering paper sheets plunging vertically downward from top frame into a bottomless pitch-black canyon, rendered in sharp black ink outlines and stark white highlights. Center third: dramatic turbulent gulf of #000000 abyss separating the cascading paper cataract from the rocky outcrop, with one lone blazing-white sheet drifting horizontally across the void toward the figure's hand. Right third: dark hatched rock cliff framing the tiny silhouetted back-turned figure and receding into deep black negative space. Single harsh overhead zenith spotlight illuminating the crest of the falling paper sheets, the single chosen page, and a razor-thin pure #FFFFFF rim light along the figure's shoulders and head, while over 55% of the canvas—including the entire upper sky and lower chasm—is absolute solid pitch-black #000000 void. Strictly achromatic black and white, 0% color, zero blue or sepia tint, borderless full-bleed graphic novel panel. Strictly no text, no readable words or letters on any paper, no watermark, no logos, no laptops, no robots, no glowing holographic screens, no photorealism, no 3D CGI, no muddy gray fog, no crowds, no visible face.
  ```

### Example B — Family B2 (Micro-Stipple White-on-Black Scratchboard Engraving) | Architecture III (Two-Pole Counterbalance)
- **Editorial Input**: *"Why reading 100-year-old books is the ultimate competitive advantage in the age of AI"*
- **Winning Concept**: *Anachronistic Collision* — A stoic classical scholar in strict 90° profile studying a single luminous antique open codex on the left across a vast pitch-black chasm, while on the far right a cold minimalist monolithic server-rack silhouette fades into sparse dark stipple.
- **Assembled Prompt**:
  ```text
  1-bit monochrome micro-stipple and white-on-black scratchboard engraving illustration, built exclusively from fine luminous pure #FFFFFF white stipple dots and flowing white woodcut-etched strokes carved out of an absolute solid #000000 pitch-black void, zero smooth gray gradients, tonal form created strictly by dot density and stark negative space, vintage mezzotint meets austere editorial noir. Ultra-wide 5:2 panoramic composition (2.5:1 aspect ratio), tight eye-level 85mm telephoto compression, Asymmetric Two-Pole Counterbalance architecture. Left third: an aged bearded classical scholar wearing simple round spectacles seen in strict 90-degree right-facing side profile, leaning quietly forward in deep absorption, his brow, cheekbones, beard strands, and resting hands sculpted from fine white stipple light. Center third: a vast, silent chasm of 80% pure #000000 pitch-black negative space charged by the scholar's calm gaze, anchored at lower center-left by an open thick antique leather book emitting a stark pure #FFFFFF upward light plane with zero readable letters. Right third: far across the dark abyss near the right edge, the austere geometric outline of a tall modern server monolith rendered in faint sparse white dot-matrix stippling, receding back into absolute black void. Single diegetic light source radiating strictly upward from the open glowing pages of the antique book, creating sharp white rim highlights on the scholar's face and minimal reflections on the distant monolith edge, with over 70% of the total image pure #000000 black void. Strictly achromatic monochrome black and white, 0% color, zero warm or cool tint, borderless full-bleed engraving. Strictly no text, no readable letters, no watermarks, no logos, no glowing blue neon, no circuits, no photorealism, no airbrushed fog, no smiling or frontal faces.
  ```

### Example C — Family C (Weathered Stone / Distressed Graphic-Noir Lithograph) | Architecture II (Triptych Centerpiece)
- **Editorial Input**: *"Stop optimizing tactics. Build an asymmetric moat nobody can copy."*
- **Winning Concept**: *Kinetic / Monumental Anchor* — Extreme worm's-eye wide view across a scarred ancient stone plain where a single colossal cracked stone watchtower stands unbroken dead-center against a pitch-black sky, flanked by shattered broken columns lying fallen across the left and right foreground.
- **Assembled Prompt**:
  ```text
  High-contrast monochrome distressed ink and weathered stone graphic-noir lithograph illustration, Frank Miller Sin City chiaroscuro meets cracked ancient marble relief print, chunky bold black ink outer contours, heavily fractured stone-vein and eroded masonry textures, stark posterized two-tone shadow planes, zero smooth gradients, zero airbrushing. Ultra-wide 5:2 panoramic frame (2.5:1 cinema strip), extreme worm's-eye low-angle 24mm wide perspective flush with the cracked stone ground, Triptych Symmetrical Centerpiece architecture. Left third: a massive toppled and shattered fluted stone column angled diagonally across the dark foreground, receding into broken rubble silhouettes. Center third: a single towering, ancient, battle-scarred monolithic stone watchtower rising dead-center in monumental isolation, flanked by clean empty horizontal breathing space against an unbroken pitch-black sky. Right third: another fractured fallen marble pillar and jagged ruined fragments anchoring the lower-right foreground and bleeding off-frame. Single harsh raking low-angle directional light striking from front-left, scorching the cracked stone ground slabs and carving razor-sharp pure #FFFFFF white highlights along the left vertical edge of the central tower and toppled column ridges while throwing solid pitch-black shadows rightward. Upper 80% of the sky is completely empty solid #000000 pitch-black void (zero clouds, zero stars, zero gray haze). Strictly achromatic black and white, 0% color, zero sepia or warm tint, borderless full-bleed graphic print. Strictly no text, no symbols, no watermarks, no humans, no modern buildings, no castle cartoons, no charts, no photorealism, no 3D CGI, no muddy gray fog.
  ```

---

## 3. Model-Agnostic Aspect-Ratio Adaptation Guide

This skill produces a universal 6-slot English prompt compatible with **any** image model chosen by the user. Adapt only the framing/crop step based on the aspect ratio supported by the user's chosen model:

| Chosen Model's Widest Supported Ratio | Framing & Post-Crop Strategy |
| :--- | :--- |
| **Native `5:2` (`2.50:1`)** | Pass the 6-slot prompt directly with `5:2` aspect ratio (for CLI/flag-based models, e.g. `--ar 5:2`). No post-crop needed. |
| **Widest Panoramic `21:9` (`2.33:1`)** | Pass the 6-slot prompt at `21:9` with normal upper `#000000` headroom; run `qa_check_cover.py --crop-5-2` (trims only ~6.7% vertically to exact `2.50:1`). |
| **Widescreen `16:9` (`1.78:1`)** | Append **Middle-65% Vertical Safe-Band Framing** (keep all subject tops/spires/feet inside the central 65% band with extra `#000000` sky headroom above and dark margin below), then run `qa_check_cover.py --crop-5-2 --crop-anchor center|top|bottom` (trims ~29% vertically with zero subject clipping). |

---

## 4. Phase 5 Failure-to-Fix Corrective Constraints (Single Retry)

If Phase 5 QA fails any gate, append **only** the matching targeted fix to the prompt and regenerate once:

- **Color Leak (`chroma fail`)**: Add at start AND end: `STRICTLY 100% ACHROMATIC GRAYSCALE BLACK AND WHITE ONLY — zero warm tint, zero sepia, zero cyan/blue cast, pure #000000 black and #FFFFFF white ink on neutral monochrome.`
- **Accidental Text / Watermark (`text fail`)**: Add: `ZERO TEXT ANYWHERE IN FRAME — remove all letters, captions, signatures, book titles, watermarks, and panel borders; replace any written surfaces with pure blank white or abstract tiny ink scratches.`
- **Washed-Out Gray / Foggy Photo (`contrast/void fail`)**: Add: `HARD-EDGED 2D INK ILLUSTRATION ONLY — replace all gray sky, mist, and soft photographic shading with solid unbroken #000000 pitch-black void occupying at least 55% of the canvas; strictly flat cel-gray or crisp 1-bit stipple dots, zero airbrush gradients.`
- **Wrong Aspect Ratio (`ratio fail`)**: Re-run `qa_check_cover.py "<path>" --crop-5-2` first if framing survives cropping; only regenerate if subject gets sliced by a 5:2 crop (explicitly instructing wider horizontal pullback and lower-center placement).
- **Frontal Smiling Face / Cluttered Crowd (`solitude fail`)**: Replace subject line with: `ONE single solitary human figure seen strictly from behind (full rear view, face completely hidden), isolated in vast #000000 negative space; zero other people.`
