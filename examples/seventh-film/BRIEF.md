---
workflow: general-video
format: 1080x1080
duration: 12s
audio: none
loop: false
theme: "110 Homing Arrow"
---

# Acme Pulse — the seventh film

This film was built from the shared brief of the six films next door, [`../six-films/BRIEF.md`](../six-films/BRIEF.md), with a seventh theme. That brief is the binding one: the story beats, the hard rules and the process all come from it. Two things differ here: the folder is `examples/seventh-film/`, and the composition is one scene per file instead of a single `index.html`.

**One message:** Pulse walks you straight to the deploy that broke it, and the last step is yours.

**Audience & channel:** engineers and product people scrolling a square feed with the sound off. Twelve seconds, readable without audio.

**Truth source:** fictional. Acme and Acme Pulse are invented for this kit, and so are the numbers. The only figures on screen are the ones in the shared brief and the theme sheet: 38 dashboards, −18%, 09:42, and the deploys #2233, #2232 and #2231.

**Proof moment:** Pulse counts down the distance to the cause in deploys (3, 2, 1), the frame floods green at "Here.", and a human presses Roll back.

**Theme:** [110 Homing Arrow](../../docs/themes/110-homing-arrow.html), from the hardware-ad family: one flat colour edge to edge, one giant rounded arrow, one heavy readout bottom-left, haptic ticks, deploy chips.

**Components**
| Component | Real or imaginary | Notes |
|---|---|---|
| Flat field, giant arrow, distance readout, haptic ticks, deploy trail, arrival actions | imaginary | the six components of the theme sheet |
| Waypoint pills | imaginary | 38 numbered dashboards, the hook's pain |
| Cause tag | imaginary | new in this film: a hang-tag tied to the deploy chip with one coral string |

**Brand:** `assets/brand/acme-mark.svg` (copied, never redrawn) · off-white #F4F3EE on slate #586277 → steel #4A6A78 → pine #3E7468 → ok green #1F9D55 · coral #FF5A4E for the anomaly and the CTA only · Manrope and JetBrains Mono

**Do / Don't:** few words; no pure black or white; no gradient text; no progress bars; no bounce or elastic easing on UI; no sweep, rings or crosshair (this is a finder, not a radar); only one colour change in the whole film.

**Deliverables:** `renders/film-1080.mp4` (1080×1080, 30 fps, 12.0 s, silent), rendered at 4K and downscaled. Renders stay out of git.
