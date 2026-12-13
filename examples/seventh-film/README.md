# The seventh film · 110 Homing Arrow

[`../six-films/`](../six-films) tells one 12-second Acme Pulse script in six themes, and its [brief](../six-films/BRIEF.md) ends with an invitation: give it to your agent with a seventh theme. This is that film. Same script, same brand, theme **[110 Homing Arrow](../../docs/themes/110-homing-arrow.html)** from the hardware-ad family, and nothing borrowed from the other six: no transition, no component, no motif.

It is also the kit's first example built the way HyperFrames 0.10 asks for: **one scene per file**, mounted as sub-compositions.

1080×1080 · 30 fps · 12.0 s · silent. Acme and Acme Pulse are fictional, and so are the numbers.

## Tone

> I want to say "Pulse walks you straight to the deploy that broke it, and the last step is yours" in a plain, sure-footed finder tone, so the viewer feels the relief of a search that ends: not another dashboard to read, just a direction and a distance.

Tone arc: **mysterious → bold → technical → trustworthy → calm.** The accent is coral, and it never leads a shot: it is three small dots (the alert, the tag, the button) and one string.

## Beats

| time | beat | file | what happens |
|---|---|---|---|
| 0–3 s | hook | `01-hook.html` | Frame 0 is the poster: a cold grey-blue field, **−18%**, "Where from?", three ghosted arrows pointing three ways. Numbered dashboard pills pile up to 38 while the ghosts waver and never settle. One tick per bar. |
| 3–4.5 s | reveal | `02-reveal.html` | The three ghosts snap into one sharp arrow and the pills let go. The readout rolls from a loss to a distance, **3 deploys away**. The Acme mark lands and "Acme Pulse" wipes out of it. |
| 4.5–6.4 s | proof | `03-countdown.html` | The arrow turns in steps across #2233 web and #2232 search. The number rolls 3, 2, 1, the ticks close up into a roll, and the trail collapses into one chip at the arrow's tip. |
| 6.4–9 s | proof | `04-here.html` | The ticks stop, the number hard-cuts to **Here.** and the frame floods green out of the chip. Pulse ties a tag to deploy #2231: "Checkout conversion · −18% since 09:42". A fingertip presses **Roll back**; the readout answers "You decided." |
| 9–12 s | CTA | `05-cta.html` | Still on green, the arrow swings round to point at **Start free**. "You ship. *Pulse watches.*" The ticks open back up and click three slow times. Everything is still from 11.1 s. |

## New component: the cause tag

The finder genre this theme comes from is about tagging the thing you don't want to lose. So when the arrow arrives, Pulse does the same to the deploy: an off-white **hang-tag with one round end and an eyelet, tied to the deploy chip by a single coral string**. The tag carries the finding ("cause of Checkout conversion, −18% since 09:42"), and the string says which deploy it belongs to. The claim "this deploy caused that drop" becomes an object with two ends.

- **Motion signature:** a damped pendulum about its eyelet. It lands at 7°, swings to −6°, back to −3.7° and rests at −4° in 1.2 s. When the human presses Roll back it swings 2.5° in sympathy.
- **Truth check:** it only repeats what Pulse found and where. It shows no recovery number, because the brief has none.
- It is the one thing in the film allowed to swing. The pills, the readout and the buttons never overshoot.

Also made for this film: the **waypoint pills** (38 numbered dashboards, the hook's pain), and the **tick sweep** (the theme's haptic ticks, driven by one steady sweep so that closing the spacing is what speeds the clicks up).

## Transitions

Four cuts, four families, none of them used by the six films next door.

| cut | transition | family | why |
|---|---|---|---|
| hook → reveal | **rack-focus lock** | camera | The three ghosts are one arrow seen out of focus. The lock is a focus pull: no bearing becomes one bearing. |
| reveal → countdown | **T22 speed ramp** | time | The ticks never stop across the cut, they click faster, and faster again at every step. |
| countdown → here | **T13 product-shape mask** | mask | Green opens through the pill of the deploy chip the arrow has just reached, so the answer comes out of the cause. |
| here → CTA | **T06 type carry** | carry | The "You" of "You decided." stays and becomes the first word of "You ship." Same person both times. |

Motif: the haptic ticks (`motif:haptic-ticks`). **The surprise** is at 6.4 s: after six seconds of ticking that only ever got faster, the ticks, the arrow and the count all stop on one frame, and the frame changes colour for the first and only time.

## Theme fidelity

From the sheet, unchanged: one flat field with no gradient or texture (slate #586277 → steel #4A6A78 → pine #3E7468, then one flood of ok green #1F9D55), the 92 px round-capped arrow that only turns in steps (`power3.out`, 0.35 s, then a ±2° hand-held drift), the 300 px Manrope readout anchored bottom-left ("3 deploys away" → "Here."), the tick row above it, the mono deploy trail that collapses into a chip, and the two off-white pills on green. No sweep, no rings, no crosshair.

Changed on purpose:
- The flood is the chip's own pill growing, not a circle from the arrow's tip, so it does not repeat the focal iris two of the six films already use.
- Captions are 28 px instead of the sheet's 21 px, because `hyperframes check` holds reading text to a 28 px floor at this size.
- The CTA line is the shared script's "You ship. Pulse watches.", not the sheet's "Straight to the cause."

## One scene, one file

```
index.html                  the root: loads GSAP, film.css and rig.js, mounts five scenes, animates nothing
compositions/
  01-hook.html              0.0–3.0 s
  02-reveal.html            3.0–4.5 s
  03-countdown.html         4.5–6.4 s
  04-here.html              6.4–9.0 s
  05-cta.html               9.0–12.0 s
assets/
  film.css                  every shared style: fonts, field colours, lockup, readout, pills
  rig.js                    the carried rig: field, arrow, ticks, waypoint pills
  brand/acme-mark.svg       copied from docs/assets/brand
  fonts/                    Manrope, JetBrains Mono, OFL.txt, LICENSES.md
```

Each scene is a `<template>` with its own paused GSAP timeline, registered under the same id as its slot in `index.html`. Splitting a film into files makes every cut a place where something can pop, so the film is built around two rules:

1. **What moves through a cut is defined once.** `assets/rig.js` describes the field, the arrow, the ticks and the pills as plain functions of the film's global time. A scene asks for its window, `HomingRig.mount(host, sceneStart, sceneDuration).addTo(timeline)`, and gets its own copy driven by those functions. Two scenes can't disagree about where the arrow is at 9.0 s, even though it is in mid-swing there, because both evaluate the same function.
2. **What a scene owns is at rest on its boundaries.** Words only change inside a file. Where a word has to cross (the "You" of "You decided."), both files use the same element with the same class and the same starting transform, so it is the same pixels on both sides.

Three things worth knowing if you build a film this way:

- A track is applied with one tween per property that runs from `v0` to `v0 + 1`, with an ease function that returns `track(t) − v0`. The rendered value is then the track itself at every seek, and because the ease is 0 at the start, GSAP shows the same first frame whether it gets there by playing or by seeking.
- GSAP does not interpolate strings written like `12.00px`. Format numbers plainly (`12px`, `12.5px`) in any `clip-path` or `filter` you tween.
- Numerals that roll inside a clipped window overlap by design. Mark them with `data-layout-allow-overlap` so `hyperframes check` keeps auditing everything else.

The root carries no timed element with children and no scene file has more than a handful of lines of markup, so `hyperframes lint` reports none of the structure warnings (`nested_structure_needs_subcomposition`, `timeline_track_too_dense`, `composition_file_too_large`).

## Preview and render

```bash
npm run dev          # Studio preview (npx hyperframes@0.10.40 preview)
npm run check        # lint + runtime + layout + contrast

# stills, including the frame before and after every cut
npx --yes hyperframes@0.10.40 snapshot --at 0,1.5,2.9667,3,3.8,4.4667,4.5,5.2,6.3667,6.4,7.55,8.9667,9,10.2,11.9667 --no-end

# the kit's delivery recipe: render 4K, downscale with Lanczos
npm run render:4k    # → renders/film-2160.mp4 (2160×2160)
bash ../../tools/deliver.sh renders/film-2160.mp4 1080x1080 renders/film-1080.mp4
```

`renders/` is git-ignored: the video does not live in the repository.

## Checks

```
$ python tools/variety_audit.py examples/seventh-film/STORYBOARD.md
variety audit · examples/seventh-film/STORYBOARD.md · 5 shots
  [info] transitions: 4 cuts · families {'camera': 1, 'time': 1, 'mask': 1, 'carry': 1}
  => no repetition found. Now go check it with your eyes.

$ python tools/preflight.py examples/seventh-film
  => ready for a pull request

$ npx --yes hyperframes@0.10.40 lint
◇  0 errors, 0 warnings
```

`npx --yes hyperframes@0.10.40 check` passes: lint, runtime, layout, motion and craft each report 0 errors and 0 warnings, and contrast reports 30/30 text checks at WCAG AA. The layout pass also prints six info-level notes: four for the rolling numerals (they sit outside their clipped window while they roll) and two for the single frame where the trail's last row sinks into the chip. Those are transients, not findings.

The film was rendered at 2160×2160 with `--quality delivery` (22 s on the build machine, 3.5 MB) and downscaled to 1080×1080 with `tools/deliver.sh` (1.0 MB). `ffprobe` reads 1080×1080, 30 fps, 360 frames, 12.000 s, video only. The last 30 frames differ only by encoder noise.

## Credits and licenses

- **Fonts:** Manrope (variable) and JetBrains Mono 600, both under the SIL Open Font License 1.1, copied from `docs/assets/fonts/`. Copyright lines are in [`assets/fonts/LICENSES.md`](assets/fonts/LICENSES.md) and the full text in [`assets/fonts/OFL.txt`](assets/fonts/OFL.txt).
- **Logo:** the Acme mark, `assets/brand/acme-mark.svg`, copied unchanged from `docs/assets/brand/`. Acme is this kit's fictional demo brand.
- **Script:** GSAP 3.14.2 from jsDelivr, loaded with its `integrity` hash and `crossorigin`. It is the only external request.
- **Theme:** [110 Homing Arrow](../../docs/themes/110-homing-arrow.html) from this kit's gallery. The sheet credits the finder interfaces it learned from; no real product, device or brand is shown here.
- Everything else in this folder (storyboard, compositions, `rig.js`, `film.css`) is under the repository's MIT licence.
