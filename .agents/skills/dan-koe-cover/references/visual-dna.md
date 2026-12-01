# Dan Koe Visual DNA & Art-Direction Reference

Pixel-forensic visual grammar extracted from Dan Koe's 12 original 5:2 X Article covers (37.5M combined views). Treat these rules as hard art-direction constraints.

---

## 1. The 6 Non-Negotiable Mathematical Invariants

| Invariant | Empirical Baseline (12/12 Originals) | Art-Direction Rule |
| :--- | :--- | :--- |
| **Aspect Ratio** | Exact **5:2 (`2.50:1`)** (`2912×1165`, `2047×819`, `1920×768`) | Panoramic cinema strip. Choreograph Left, Center, and Right thirds intentionally. |
| **Color Saturation** | **0.0% colored pixels** on 12/12 covers | Strictly achromatic monochrome (`#000000`–`#FFFFFF`). Zero accent hues, zero sepia/cyan tint. |
| **Pure Black (`#000000`, L≤18)** | **40% – 80%** (mean ~52%) | Pitch-black void is the primary architectural material, creating "visual silence" and Dark-Mode screen bleed. |
| **Upper-Half Void Bias** | Mean **61% pure black** in top half (up to 87%) | Strip skies, ceilings, and upper walls of haze/clouds; replace with solid `#000000` abyss. |
| **Stark White (`#FFFFFF`, L≥238)** | **2.4% – 22.6%** (typical **5% – 15%**) | Ration pure white strictly as a focal light magnet, rim highlight, or threshold path. |
| **Text / Watermarks** | **0 / 12 covers** contain readable text | Pure borderless fine-art illustration. Any book/paper text must be abstract illegible ink lines. |

---

## 2. The 3 Exact Rendering Families

Never blend families ambiguously. Choose the ONE family matching the article's emotional register and copy its descriptor block into Slot 1 of the prompt.

### Family A — Seinen Manga Pen-and-Ink + Flat Cel Gray *(8/12 originals — Default Workhorse)*
- **Best For**: Solitary journeys, vast megastructures, nocturnal study desks, kinetic machines, visceral macro anatomy, architectural traps.
- **Technical Specs**: Crisp variable-weight G-pen/archival black ink contours + fine parallel contour hatching; heavy solid `#000000` spot-black ink fills (*beta*); **1–2 flat unblended cel-shaded midtone grays** (`#484848`–`#969696`) with hard edges; **zero soft airbrushed gradients**.
- **Lineage**: Tsutomu Nihei (*Blame!*), Katsuhiro Otomo (*Akira*), Kentaro Miura (*Berserk*), Junji Ito (visceral macro), Franco-Belgian *ligne claire* meets dark seinen manga.
- **Copy-Ready Descriptor Block**:
  ```text
  high-contrast monochrome Japanese seinen manga pen-and-ink illustration, crisp black archival ink linework with fine parallel hatching, heavy solid pitch-black #000000 spot-black shadows, strictly 1-2 flat unblended cel-shaded midtone grays, stark pure white #FFFFFF directional highlights, absolute pitch-black #000000 negative-space void background, zero soft gradients, zero airbrushing, zero color, ultra-wide 5:2 cinematic graphic novel panel
  ```

### Family B — Binary Stipple / Pointillist Halftone Dither Noir *(3/12 originals)*
- **Best For**: Existential abysses, classical philosophers, timeless wisdom vs. tech, quiet meditative habits, cosmic solitude.
- **Choose ONE Micro-Variant**:
  - **B1 — Coarse Stochastic Dither / Mezzotint**: Gritty 1-bit bitmap stipple dots sculpting massive elemental forms (vortices, oceans, storms); zero pen outlines, pure dot-density luminance.
  - **B2 — Micro-Stipple White-on-Black Scratchboard Engraving**: Ultra-fine luminous white stipple dots and flowing white woodcut strokes carved out of an 75–85% solid `#000000` void (ideal for side-profile thinkers & single glowing objects).
  - **B3 — Pointillist Stipple Halo + Solid Ink Silhouette**: Dense organic B&W stipple foliage/atmosphere glowing behind 100% solid `#000000` foreground silhouettes outlined with delicate 1–2px white rim edges (ideal for serene sanctuaries).
- **Copy-Ready Descriptor Block**:
  ```text
  1-bit monochrome stipple and pointillist ink illustration, pure black #000000 and pure white #FFFFFF stochastic stipple dots and fine scratchboard engraving texture, zero smooth gray gradients, tonal depth created strictly by dot density and negative space, stark dramatic chiaroscuro lighting emerging from an absolute pitch-black #000000 void, vintage woodcut mezzotint meets risograph halftone noir, strictly achromatic black and white, ultra-wide 5:2 panoramic composition
  ```

### Family C — Weathered Stone / Distressed Graphic-Noir Lithograph *(1/12 originals)*
- **Best For**: Strategy, game theory, power dynamics, ancient monuments, battlefield metaphors, stoic authority.
- **Technical Specs**: Chunky bold black comic/woodcut outlines, heavily fractured/cracked marble or stone-vein lithograph texture, posterized high-contrast shadow planes, razor-sharp cutout against an unbroken `#000000` void sky.
- **Lineage**: Frank Miller (*Sin City*) chiaroscuro meets distressed classical marble relief print.
- **Copy-Ready Descriptor Block**:
  ```text
  high-contrast monochrome distressed ink and weathered stone graphic novel illustration, bold chunky black ink outlines, heavily cracked and eroded marble lithograph surface texture, harsh raking low-angle directional light carving stark pure white #FFFFFF rim highlights and solid black shadows, isolated against a completely empty pitch-black #000000 sky void, Frank Miller Sin City chiaroscuro aesthetic, strictly black and white, zero color, ultra-wide 5:2 worm's-eye cinematic frame
  ```

---

## 3. Lighting, Void & Solitude Grammar

### Lighting & Sky-Replacement Rules
1. **The Sky-Replacement Rule**: Replace any sky, ceiling, or distant back wall with solid `#000000` abyss (exception: Family B3 backlit clearing). Never allow milky gray haze or cloudy daylight skies.
2. **Single Unmistakable Light Source** — Specify exactly ONE:
   - *Overhead Zenith / Pool Spotlight* (carves bright top rims and glowing ground path; drops lower areas to `#000000`).
   - *Diegetic Self-Luminous Object* (glowing monitor, blinding rocket thrust, stark desk lamp).
   - *Raking Low-Angle Side Light* (scours ground tiles/textures horizontally, throwing long pitch-black shadows).
   - *Diffuse Backlit Stipple Halo* (Family B3 only: radiant stippled clearing framing a pure black silhouette).
3. **The 5–15% White Focal Magnet**: Hoard pure `#FFFFFF` so tightly that the viewer's eye locks onto the key focal point in <100ms.

### Scale, Solitude & Anonymity Rules
1. **The 1-or-0 Human Rule**: Maximum **ONE** human figure per cover (or 0 humans with monumental symbolic objects). Zero crowds, teams, meetings, or conversations.
2. **Zero Friendly Frontal Faces**: Keep the protagonist anonymous so the reader steps into their shoes:
   - **Strict Back-View** (rear tracking / over-the-shoulder) — #1 strongest projective viewer avatar.
   - **Strict 90° Contemplative Side Profile** — absorbed in craft/gaze, indifferent to viewer.
   - **Distant Solid Black Silhouette** — dwarfed by vast architecture or nature.
   - **Disembodied Macro Anatomy** — eye, hand, or brain isolated in void.
3. **Scale Beats Claustrophobia**: Monumental existential scale ("tiny lone figure vs. infinite library/whirlpool/sky") outperforms cramped close-up scenes by 5×–20× on social feeds.

---

## 4. The 4 Proven 5:2 Spatial Architectures

Every 5:2 prompt MUST explicitly choreograph **Left Third**, **Center Third**, and **Right Third** using one of these 4 blueprints:

| Architecture | Left Third | Center Third | Right Third | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **I. Portal / Amphitheater Funnel** | Dense framing wing (ferns, tree trunks, curved library galleries) angling inward | Pitch-black void or radiant crater opening framing the tiny lone back-turned figure on a lit threshold | Mirroring enclosing wing wrapping the panoramic bowl back inward | Thresholds, journeys, crushing megastructures, sanctuaries |
| **II. Triptych / Symmetrical Centerpiece** | Storytelling counterweight (desk lamp + hourglass, opposing chess flank, CRT stack) | Monumental central anchor (writer's back, giant eye, towering chess King) isolated with strong contrast | Opposing storytelling counterweight (typewriter + paper, fallen chess piece, dark abyss edge) | Analog workspaces, strategy standoffs, obsessive focus |
| **III. Asymmetric Two-Pole Counterbalance** | Pole A mass or glowing source (colossal smoke plume, glowing monitor, tiny boat on foam rim) | Charged stretch of `#000000` negative space or sweeping motion bridging the two poles | Pole B counterweight (vertical launching rocket, bearded sage in profile, cavernous black vortex core) | Era collisions, escape velocity, gravity/vortex physics |
| **IV. Sculptural Macro in Void** | Rising anatomical/object edge entering cleanly from lower-left or left frame | High-contrast glowing focal sculpture commanding center mass | Sweeping diagonal stem/sleeve anchoring lower-right, leaving a huge clean `#000000` triangle upper-right | Human nature, mind mastery, singular symbolic icons |

---

## 5. The 10 Hard Anti-Patterns (Instant Disqualifiers)

1. **Any Text, Titles, Logos, or Watermarks** — Collides with platform headlines; breaks fine-art mystique.
2. **Any Color Accent, Tint, Sepia, or Neon Glow** — Even one blue eye or warm amber highlight screams generic AI slop.
3. **Soft Airbrushed Gradients & Muddy Gray Fog** — Destroys razor ink contrast and X Dark-Mode screen bleed.
4. **Photorealism / B&W Photography** — Feels mundane/literal instead of timeless mythic illustration.
5. **Glossy 3D CGI / Unreal Engine / Plastic Bevels** — Looks like generic crypto/SaaS promo graphics.
6. **Smiling, Posing, or Friendly Frontal Portraits** — Triggers YouTube clickbait rejection instead of self-projection.
7. **Literal Tech & Business Clichés** — Holographic HUDs, circuit brains, laptops on beaches, floating charts, dollar signs, robots.
8. **Overcrowded Multi-Character or Full-Bleed Clutter** — Kills visual silence and turns 300px mobile thumbnails into gray static.
9. **Square Composition Padded into 5:2** — Wastes the cinema strip with dead filler instead of purposeful 3-third choreography.
10. **Washed-Out Light-Gray Backgrounds** — Breaks nocturnal gravity and loses the floating dark-mode frame effect.
