# Storyboard — Acme Pulse · Homing Arrow (the seventh film)

Theme: 110 Homing Arrow · Format: 1080×1080 · Length: 12 s · Sound: none (silent; the haptic ticks are drawn, not heard)

## Message & tone
- **Sentence:** I want to say "Pulse walks you straight to the deploy that broke it, and the last step is yours" in a plain, sure-footed finder tone, so the viewer feels the relief of a search that ends: not another dashboard to read, just a direction and a distance.
- **Tone arc:** mysterious → bold → technical → trustworthy → calm
- accent: coral
- **Motif:** the haptic ticks (`motif:haptic-ticks`). One row of short bars, swept at a steady pace, so the closer they sit the faster they click: one per bar while nobody knows where to look, faster at 3, 2 and 1, a continuous roll just before "Here.", then dead still. They return once in the CTA, open and slow, because Pulse keeps watching.

## Ledger

One file per shot: each row is a sub-composition under `compositions/`. The arrow, the field and the ticks are drawn by `assets/rig.js` as functions of the film's time, so they run straight through every cut.

| # | start | dur | beat | tone | entrance | transition_out | ease | direction | palette | camera | components | new_component | sfx | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:00 | 3 | hook | mysterious | poster-hold+pill-scatter | rack-focus-lock | sine.inOut | radial | slate+offwhite+coral | locked | flat-field, ghost-arrows, waypoint-pills, distance-readout, motif:haptic-ticks | | none | frame 0 is the poster: −18%, "Where from?", three ghosted arrows pointing three ways. Numbered dashboard pills pile up from 12 to 38 while the ghosts waver and never settle; one tick per bar, and the coral alert dot beats with it |
| 2 | 0:03 | 1.5 | reveal | bold | digit-roll+wordmark-wipe | speed-ramp | power3.out | right | steel+offwhite | locked | giant-arrow, acme-lockup, distance-readout, deploy-trail | | none | the three soft ghosts snap into one sharp arrow at 42° and the 38 pills let go. The field warms one step. The readout rolls from a loss to a distance, "3 deploys away", the mark lands and "Acme Pulse" wipes out of it, the three deploys list top-right |
| 3 | 0:04.5 | 1.9 | proof | technical | step-turn | product-shape-mask | power2.out | up | pine+offwhite | step-reframe | giant-arrow, distance-readout, motif:haptic-ticks, deploy-trail, deploy-chip | | none | the arrow turns in steps, never continuously: 42° → 26° → 11° → 0°, each with a ±2° hand-held drift after it. The number rolls 3, 2, 1, the trail scrolls a row per step, the tick spacing closes 45 → 24 → 14 px. On the last turn the trail's last row collapses into one chip at the arrow's tip |
| 4 | 0:06.4 | 2.6 | proof | trustworthy | hard-cut+pendulum-drop | type-carry | expo.out | out | green+offwhite+coral | locked | green-flood, arrival-actions, touch-dot | cause-tag | none | surprise: the ticking stops dead, the number hard-cuts to "Here." and the whole frame floods green out of the chip's own pill, the only colour change in the film. Pulse ties a tag to the deploy: "Checkout conversion · −18% since 09:42". A fingertip presses Roll back; the pill says "Rolled back" and the readout says "You decided." |
| 5 | 0:09 | 3 | cta | calm | swing+line-rise | end | power3.inOut | down-left | green+offwhite+coral | locked | giant-arrow, acme-lockup, start-free, motif:haptic-ticks | | none | still on green, the arrow swings round in one move to point at the button. "You" grows into "You ship."; "Pulse watches." rises under it; Start free lands with a coral dot. The ticks open back up and click three slow times. Nothing moves after 11.1 s |

## The seven questions
1. **What do I want to say, and in what tone?** The sentence above. A finder interface has two outputs, a bearing and a distance, and everyone knows how it ends. The film stays that plain: one arrow, one number, one colour change.
2. **Is anything repeating?** The audit is clean (see README). Four cuts, four families (camera, time, mask, carry), five entrances, five eases. The only deliberate repeat is the tick row, logged as a motif, and it changes pace every time it returns.
3. **What does each transition mean?**
   - hook → reveal, **rack-focus lock** (camera): the three ghosts are one arrow seen out of focus. The lock is a focus pull: "no bearing" becomes one bearing.
   - reveal → countdown, **speed ramp** (T22, time): the ticks never stop across the cut, they just click faster, and faster again at every step. Distance covered in one breath.
   - countdown → here, **product-shape mask** (T13, mask): the green opens through the shape of the deploy chip the arrow has just reached, so the cause is literally where the answer comes from.
   - here → CTA, **type carry** (T06, carry): the "You" of "You decided." stays on screen and becomes the first word of "You ship." It means the same person both times.
4. **What are the colours doing over time?** Cold slate while nobody knows, steel at the lock, pine while the arrow homes in: three quiet steps of one neutral. Then green once, at "Here.", and it never leaves. Coral is three small dots: the alert dot beside "Checkout conversion" in the hook, the same dot on the cause tag (with a coral string), and the dot on Start free.
5. **Which component have I never made before?** The **cause tag** (Frame 3).
6. **Where is the surprise?** 6.4 s. After 6.4 s of ticking that only ever got faster, everything stops on one frame: the ticks, the arrow, the count. The frame changes colour for the first and only time.
7. **Did this repeat my last film?** It avoids the six films next door: none of their transitions (object carry, match cut, beat cut, focal iris, dolly, whip pan, parallax, paper fold, dither, rewind, line-to-horizon) and none of their components.

## Frames

### Frame 1 · Hook (0–3 s) · `compositions/01-hook.html`
- key visual: a cold grey-blue field, "−18%" where the distance will be, three ghosted arrows fanned from one point, a field of numbered dashboard pills
- moves first: the pills (they pop in, 13 to 38, faster and faster), then the ghosts start to waver (`sine.inOut`)
- on-screen words: "Checkout conversion" · "−18%" · "Where from?" · "38 DASHBOARDS OPEN" (six words, plus the numbers)
- beat hook: one tick and one beat of the coral dot every 0.75 s; four of them, and still no bearing

### Frame 2 · Reveal (3–4.5 s) · `compositions/02-reveal.html`
- key visual: one bold off-white arrow at 42°, the Acme mark and "Acme Pulse" top-left, "3 deploys away" bottom-left
- moves first: the arrow (three blurred ghosts converge and sharpen, `power3.out`, 0.35 s), then the number rolls and the wordmark wipes
- on-screen words: "Acme Pulse" · "3 deploys away" · "FINDING THE CAUSE OF −18%" · the trail: #2233 web, #2232 search, #2231 checkout-api

### Frame 3 · Proof moment (4.5–9 s) · `compositions/03-countdown.html`, `compositions/04-here.html`
- key visual: the frame flooded green, the arrow straight up under the chip "#2231 · checkout-api", "Here." bottom-left, the cause tag tied to the chip, and a fingertip on **Roll back**
- new component: **cause tag**. Forge: verb *names the cause* → metaphor *the finder genre's own object, a tag you tie to the thing you don't want to lose* → primitive *a caption card* → twist *it hangs by one coral string from the deploy chip and swings like a pendulum when it lands and when the human presses*. Truth check: it only repeats what Pulse found (which metric, how much, since when) and which deploy it is tied to. Motion signature: a damped pendulum about its eyelet (7° → −6° → −3.7° → −4° in 1.2 s) and a 2.5° sympathetic swing on the press. It is the one thing in the film allowed to swing; the pills and the readout never overshoot.
- moves first: the arrow's first turn and the roll 3 → 2 (`power3.out` / `power2.out`); at 6.4 s the flood (`expo.out`, 0.5 s)
- human decides: the fingertip lands on Roll back at 7.5 s, the pill gives 4.5 %, one ring answers, the label becomes "Rolled back" and the readout "You decided."

### Frame 4 · CTA (9–12 s) · `compositions/05-cta.html`
- key visual: lockup top-left, the arrow pointing down-left at **Start free**, "You ship. *Pulse watches.*" (the emphasis is weight: 500 against 800)
- loop note: not a loop; the last motion ends at 11.1 s and the last 0.9 s is held still
