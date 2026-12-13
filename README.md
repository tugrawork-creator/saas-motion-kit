# saas-motion-kit

**Promo and motion videos for software products, made with [HyperFrames](https://github.com/heygen-com/hyperframes) and Claude Code.**

> **The one rule: no two films should feel like the same film.** Don't repeat effects, transitions or components. Invent a new component for every film. Decide the message and the tone before you pick a single effect.

This kit trains that creative muscle. It combines a staged process, a component strategy, **110 visual themes**, a **24-transition atlas** and a **variety audit** that catches repetition in your storyboard before you build it.

[Türkçe README →](README.tr.md) · [Theme gallery →](https://tugrawork-creator.github.io/saas-motion-kit/) · [Transition atlas →](https://tugrawork-creator.github.io/saas-motion-kit/transitions/) · [Creative muscle →](creative) · [Six films →](examples/six-films) · [Seventh film →](examples/seventh-film) · [Example →](examples/acme-suite-loop) · [Contribute →](CONTRIBUTING.md)

**New: [start from a real prompt](examples/prompts).** The exact prompt behind a finished 35 s mascot promo, plus a fill-in template and what happened at each gate.

## What's new in v2.1: choose your references, install as a plugin, and a seventh film

![The reference board: three candidates on one time scale, read against a calm 12-second brief](docs/reference-board.jpg)

- **[The reference board](creative/references.md#choosing-the-reference-board).** A film is only as good as what it learned from, and a film you love is not always the one to learn from for this brief. `tools/reference_board.py` puts every candidate you broke down on one local page: contact sheets, shots drawn on a shared time scale, and a reading against your brief's tone and length that quotes the tone matrix ("too fast for a calm film", "its timings transfer to your length"). Tick what you borrow from each, and the page writes the credited `REFERENCES.md` rows, the `ref:` tags and the credit line. Nothing leaves your machine.
  ```bash
  python tools/breakdown.py launch.mp4 --id 01 --creator "@handle" --url https://…
  python tools/reference_board.py --tone calm --duration 45 --storyboard STORYBOARD.md
  ```
- **Install the kit as a Claude Code plugin.** No clone: `claude plugin marketplace add tugrawork-creator/saas-motion-kit`, then `claude plugin install saas-motion-kit@saas-motion-kit`, and use `/saas-motion-kit:saas-motion-video` and `/saas-motion-kit:reference-board` from inside your own project. The playbook, guides, templates, tools and theme data come with it. See [Quick start](#quick-start).
- **[The seventh film](examples/seventh-film).** The six-films brief ends by inviting you to hand it to your agent with a seventh theme. This is that film, in [110 Homing Arrow](https://tugrawork-creator.github.io/saas-motion-kit/themes/110-homing-arrow.html), and it is the kit's first example built the way HyperFrames 0.10 asks for: one scene per file, with the arrow and the readout carried across the cuts. Its new component is the cause tag. Watch it on the [v2.1 release](https://github.com/tugrawork-creator/saas-motion-kit/releases/tag/v2.1).

  ![The seventh film: hook, countdown, proof and CTA](docs/seventh-film.jpg)

<details>
<summary><b>What was new in v2.0: your films, and ten hardware ads</b></summary>

![The hardware-ad family: ten product-ad ideas, translated for software](docs/hardware-ad-family.jpg)

- **The kit is open to your films.** [`examples/community/`](examples/community) is a home for films people made with the kit, for real products. Each one keeps its brief, its storyboard with the ledger and its composition, so the next person can see how it was made. [CONTRIBUTING.md](CONTRIBUTING.md) lists what you can add (a film, a theme, a transition, a tool, a lesson) and the rules that keep it honest: show only what you may show, claim only what is true, credit what you borrowed. Would you rather just share the video? Open a [Show your film](../../issues/new?template=show-your-film.yml) issue.
- **`tools/preflight.py`** runs on your machine what CI runs on a pull request: the required files, the variety audit, no renders or oversized files in git, and a licence for every font and sound. GitHub holds a first-time contributor's checks until a maintainer approves them, so this is how you find out in seconds.
  ```bash
  python tools/preflight.py examples/community/my-film
  ```
- **Hardware-ad grammar is a full family now: ten themes.** [101 Noise Cancelling](https://tugrawork-creator.github.io/saas-motion-kit/themes/101-noise-cancelling.html) is joined by nine more product-ad ideas, each translated into a film for software: [102 Exploded View](https://tugrawork-creator.github.io/saas-motion-kit/themes/102-exploded-view.html), [103 Edge Light](https://tugrawork-creator.github.io/saas-motion-kit/themes/103-edge-light.html), [104 Chip Reveal](https://tugrawork-creator.github.io/saas-motion-kit/themes/104-chip-reveal.html), [105 Colourways](https://tugrawork-creator.github.io/saas-motion-kit/themes/105-colourways.html), [106 Drop Test](https://tugrawork-creator.github.io/saas-motion-kit/themes/106-drop-test.html), [107 Unboxing](https://tugrawork-creator.github.io/saas-motion-kit/themes/107-unboxing.html), [108 Handoff](https://tugrawork-creator.github.io/saas-motion-kit/themes/108-handoff.html), [109 Fast Charge](https://tugrawork-creator.github.io/saas-motion-kit/themes/109-fast-charge.html), [110 Homing Arrow](https://tugrawork-creator.github.io/saas-motion-kit/themes/110-homing-arrow.html). The gallery holds **110 themes**.
- **Checked against HyperFrames 0.10.** The examples were linted with HyperFrames 0.10.40, and the [build stage](playbook/05-build.md) now explains the one-scene-one-file layout its lint asks for and the plugin install.
- **Fixes:** the Acme Suite loop ships the licence of its fonts.

</details>

<details>
<summary><b>What was new in v1.4: learn from real films, credit the people who made them</b></summary>

- **[References](creative/references.md).** Bring real videos you love as references: the launch film everyone shared, the ad you watched three times. Learn from them in the open. **The rule: credit every reference by name and link, and borrow only grammar** (rhythm, structure, transition types, camera ideas). Never take assets: their footage, music, characters, logos or copy.
- **`tools/breakdown.py`** breaks a reference into shots. It finds the hard cuts, measures the rhythm (cuts per 10 s, shot lengths, how fast the first 3 s go), writes a contact sheet with one frame per shot, and drafts a ledger in the storyboard format. Every breakdown opens with a credit header. Its output goes to the git-ignored `.references/`, so other people's work never lands in your repo.
  ```bash
  python tools/breakdown.py launch.mp4 --id 01 --creator "@handle" --title "v2 launch" --url https://x.com/handle/status/…
  ```
- **Credit you can't forget.** Write `ref:01` in the notes of a shot that borrows from a reference, and add the reference to [`REFERENCES.md`](templates/REFERENCES.md) next to the storyboard. `variety_audit.py`, and the GitHub Action with it, now fails when a `ref:` has no credited row with a creator and a link. The `/saas-motion-video` skill asks for reference videos at the brief.
- **Fixes:** theme sheets no longer say "all 100 themes". `history_report.py` accepts theme ids written as numbers, `variety_audit.py` reports an unreadable time instead of crashing, and `loop_check.py` and `deliver.sh` print their usage instead of a traceback.

</details>

<details>
<summary><b>What was new in v1.3: hardware ads, for software</b></summary>

![Theme 101 Noise Cancelling: hook, reveal, proof and CTA](docs/theme-101.jpg)

- **A new theme family: hardware-ad grammar.** It takes the minimal hardware ad (the kind Apple made famous) and translates it into films for software. The first theme is **[101 Noise Cancelling](https://tugrawork-creator.github.io/saas-motion-kit/themes/101-noise-cancelling.html)**: 38 dashboards hum as hairline waveforms, the product opens a quiet zone, and exactly one signal breaks the silence. The film hangs on one sound-design hit, a cut to true silence on the drop.
- **[The human layer](creative/human-layer.md): people in the film, without leaving the triangle.** Generated, fictional people now appear in films, but every shot with a person still has a 3D move and a product beat. The kit has five formats (over-the-shoulder dive, portal cards, hand to interface, diorama presenter, metric on the face), truth rules (generated people are actors, never customers or testimonials), and a fal pipeline: a Nano Banana 2 cast card, Seedance 2.0 and Kling O3 clips, and Bria mattes. The pilot is **[Over-the-Shoulder Dive](examples/human-layer-ots)**: the real Pulse UI is pinned onto a generated plate's green screen frame by frame, the camera dives into a 3D three-step tutorial, a real finger taps Roll back, and we pull back to the face. Two new tools: `tools/fal_shots.py` runs a film's `shots.json` on fal, and `tools/screen_track.py` tracks a green screen for UI replacement. Footage stays out of git, and `placeholders.py` lets the cut preview without it.
- **Smaller fixes:** the gallery counts its own themes instead of hardcoding 100, and `tools/make_thumbs.py --only 101` renders just the thumbnails you changed.

</details>

<details>
<summary><b>What was new in v1.2: same story, six films</b></summary>

![The same 12-second script told in six themes, all six playing in sync](docs/six-films.gif)

- **[Same story, six films](examples/six-films).** One 12-second Acme Pulse script, six themes from the gallery, and six films that share the story and nothing else. Every storyboard passed the variety audit, and every film invented its own component: a metric stave (⌘K Keyboard Symphony), a rollback rolling pin (Clay Studio), a fineliner seismograph (Hand-Drawn Marker), a spot cue (Dark Keynote), a P1 gamepad (8-Bit Sidekick) and a halftone chart (Pop-Art Ben-Day). The shared [brief](examples/six-films/BRIEF.md) is included, so you can give it to your agent with a seventh theme. Watch the films on the [v1.2 release](https://github.com/tugrawork-creator/saas-motion-kit/releases/tag/v1.2).
- **`tools/pick_themes.py`** shortlists gallery themes for a tone and an audience, and skips the ones you used in your last five films:
  ```bash
  python tools/pick_themes.py --tone playful --audience "developers" --history ~/.motion-ledger.json
  ```
- **`tools/history_report.py`** turns your motion history into a one-page report: the transitions, entrances and eases you keep reaching for, and the atlas transitions and themes you have never tried. `variety_audit.py --append` now also takes `--theme NNN`, so the history knows which theme each film used.
- **A GitHub Action** ([`variety-audit.yml`](.github/workflows/variety-audit.yml)) audits every `STORYBOARD.md` on each push and pull request. A storyboard that repeats itself fails the check.
- **Template repository.** Click **Use this template** to start your own film repo with the tools, the creative rules and the audit Action already in place.
- **Before and after, side by side:** the Acme Suite loop's v1 and v2 play next to each other on the [v1.2 release](https://github.com/tugrawork-creator/saas-motion-kit/releases/tag/v1.2).

</details>

<details>
<summary><b>What was new in v1.1: the creative muscle</b></summary>

- **[`creative/`](creative)** is the new heart of the kit: seven questions to ask at every storyboard, a [tone matrix](creative/tone-matrix.md) ("I want to say ___ in a ___ tone") that maps tone to speed, eases, camera, colour, type, transitions and sound, the [variety rules](creative/variety-rules.md), and a [component forge](creative/component-forge.md) for inventing a new component in 15 minutes.
- **[Transition atlas](https://tugrawork-creator.github.io/saas-motion-kit/transitions/):** 24 *narrative* transitions (match cuts, carries, camera moves, masks, materials, time), each with a live demo, the tone it fits and what not to pair it with.
- **`tools/variety_audit.py`** reads the storyboard ledger and flags repeated transitions, entrances, eases, directions, uniform shot lengths, missing surprises, accent overuse, tone mismatches and missing new components. With `--history` it remembers your previous films, so you don't repeat your last three.
- **The Acme example, rebuilt as a lesson.** We ran the audit on our own first draft. It caught **11 repetitions**: the same turntable turn five times, the same title entrance, one ease everywhere, equal shot lengths and no surprise. v2 gives every product its own entrance (letters out of blur, mask wipe, a word carried between shots, drop from above), varies the turns (whip with motion blur, slow sine), uneven shot lengths, and one surprise where Forecast floods teal while the camera dollies in. Before and after are in [`examples/acme-suite-loop`](examples/acme-suite-loop), and the new render is on the [v1.1 release](https://github.com/tugrawork-creator/saas-motion-kit/releases/tag/v1.1).
- The storyboard template now opens with a **Message & tone** sentence and a one-row-per-shot **ledger**, and the `/saas-motion-video` skill runs a **creative pass** gate before any build.

</details>

![Six of the gallery themes](docs/assets/readme-hero.jpg)

> Every example in this repo uses **Acme**, a fictional company, and its fictional products. All numbers are invented.

---

## What's inside

| Path | What it is |
|---|---|
| [`creative/`](creative) | **The creative muscle:** the seven questions, tone matrix, variety rules, component forge, transition atlas, the [human layer](creative/human-layer.md) and [references](creative/references.md) |
| [`playbook/`](playbook) | A 7-stage production playbook with a review gate at each stage |
| [`components/`](components) | The **clean-or-imaginary** component rule: use the product's real UI when it is clean, otherwise design imaginary UI |
| [`docs/`](docs) | GitHub Pages: the **110-theme gallery** (4 key frames, component kit, motion notes and references per theme) and the **live transition atlas** |
| [`examples/community/`](examples/community) | **Community films:** films made with the kit for real products, each with its brief, storyboard and composition. [Add yours](CONTRIBUTING.md#add-your-film) |
| [`examples/six-films/`](examples/six-films) | **Same story, six films:** one 12 s script built in six themes, each with its storyboard, ledger and new component, plus the shared brief |
| [`examples/seventh-film/`](examples/seventh-film) | **The seventh film:** the same script in theme 110 Homing Arrow, built one scene per file for HyperFrames 0.10 |
| [`examples/human-layer-ots/`](examples/human-layer-ots) | **Human layer pilot:** a fictional on-call engineer, the real UI tracked onto their laptop, a dive into a 3D tutorial; the fal shot list and stand-in plates |
| [`examples/acme-suite-loop/`](examples/acme-suite-loop) | A complete HyperFrames project: a silent, seamless 40 s 3D booth loop, with its v1 → v2 variety-audit lesson |
| [`skills/`](skills) | Two Claude Code skills: `saas-motion-video` runs the whole process with you, and `reference-board` helps you choose references. Install them as a plugin, or clone the repo and they are already there |
| [`templates/`](templates) | `BRIEF.md`, `STORYBOARD.md` and the theme-sheet template |
| [`examples/prompts/`](examples/prompts) | Real prompts that produced finished films, each with a fill-in template |
| [`tools/`](tools) | **Variety audit**, **reference board**, pull-request pre-flight, theme picker, history report, delivery (4K → 1080p/2K), loop-seam check, warm UI SFX synth, gallery builders |
| [`.github/workflows/`](.github/workflows) | The variety audit as a GitHub Action: every storyboard is checked on push and pull request, and community films get the pre-flight |

## The process in one picture

```
1 Brief ──▶ 2 Components ──▶ 3 Theme ──▶ 4 Storyboard ──▶ 5 Build ──▶ 6 Sound ──▶ 7 Deliver
   ▲ gate      ▲ gate          ▲ gate      ▲ gate           ▲ gate      ▲ gate      ▲ gate
```

Each stage ends with a **human decision**. The agent does the production work; you bring taste at the gates. That split is what makes the result feel made by a person. See [`playbook/`](playbook).

At stage 4 the **creative pass** is mandatory: write the message-and-tone sentence, fill the ledger, run `python tools/variety_audit.py STORYBOARD.md`, then fix the repeats or mark them as deliberate `motif:`s.

## Clean components, or imaginary ones

Promo videos for software live or die on the UI you show. The rule:

1. **The product has clean UI** (consistent, uncluttered, current): capture it and animate the real components. Cards, tables, charts and toasts are rebuilt in HTML from your design tokens, not pasted in as screenshots.
2. **It doesn't** (legacy screens, dense admin panels, nothing designed yet): **design imaginary components**. These are simplified, idealised pieces of UI that tell the truth about what the product does, drawn in the brand's tokens.
3. **Never** fake capabilities, numbers or customers. An imaginary component may simplify the product but must not claim anything it doesn't do.

Details, a decision checklist and examples: [`components/`](components).

## 110 themes, one story

The same 45-second story about the fictional **Acme Pulse**, an AI that watches product metrics and flags anomalies, is drawn in 110 different visual languages across 11 families:

| Family | Themes |
|---|---|
| Product UI as the stage | 001–010 |
| Typography & graphic systems | 011–020 |
| Material & 3D | 021–030 |
| Light, optics & texture | 031–040 |
| Metaphor concepts | 041–050 |
| Signature directions | 051–062 |
| Data storytelling | 063–072 |
| Characters & mascots | 073–082 |
| Art movements & eras | 083–092 |
| Camera & edit grammar | 093–100 |
| Hardware-ad grammar | 101–110 |

Each sheet shows **Hook → Reveal → Proof moment → CTA**. It also lists six components, three motion techniques with timings, the risk to watch for, how to adapt the theme to your own product, and references. Open the [gallery](https://tugrawork-creator.github.io/saas-motion-kit/), pick two or three themes, and put them in your brief.

## Quick start

**Requirements:** Node.js 22+, Python 3, ffmpeg, Claude Code. HyperFrames downloads its own headless Chrome.

### Install it as a plugin (no clone)

Use the kit from inside your own project folder:

```bash
claude plugin marketplace add tugrawork-creator/saas-motion-kit
claude plugin install saas-motion-kit@saas-motion-kit

# the HyperFrames skills, which do the building (not vendored here)
claude plugin marketplace add heygen-com/hyperframes
claude plugin install hyperframes@hyperframes
```

Then, in Claude Code, in your project:

```
/saas-motion-kit:saas-motion-video  Make a 45 s LinkedIn promo for https://your-product.com — theme 055 (Bento Grid), music-driven, no voiceover.
```

The plugin brings the playbook, the creative guides, the templates, the tools and the theme data with it; your brief, storyboard and composition are written in your project. Update with `claude plugin update saas-motion-kit@saas-motion-kit`.

### Or clone it

Click **Use this template** on GitHub to start your own film repo with the audit Action already wired in, or clone the kit to read it, run the examples and contribute:

```bash
# 1. get the kit
git clone https://github.com/tugrawork-creator/saas-motion-kit && cd saas-motion-kit

# 2. install the HyperFrames skills for Claude Code (not vendored here)
npx skills add heygen-com/hyperframes
#    or as a plugin: claude plugin marketplace add heygen-com/hyperframes && claude plugin install hyperframes@hyperframes

# 3. try the example
cd examples/acme-suite-loop
npx hyperframes preview          # live preview in the Studio
npx hyperframes render --quality delivery --resolution landscape-4k --output renders/loop-2160.mp4
```

Then open Claude Code in the repo root and start a video:

```
/saas-motion-video  Make a 45 s LinkedIn promo for https://your-product.com — theme 055 (Bento Grid), music-driven, no voiceover.
```

The skill walks you through the seven stages and stops at each gate.

## Rendered examples

Rendered MP4s are attached to the [Releases](../../releases) page, so the repository stays small. The [v1.2 release](https://github.com/tugrawork-creator/saas-motion-kit/releases/tag/v1.2) has the six films, their synced grid and the Acme v1/v2 comparison, and the [v2.1 release](https://github.com/tugrawork-creator/saas-motion-kit/releases/tag/v2.1) has the seventh film.

## Contribute

Made a film with the kit? Add it to [`examples/community/`](examples/community), or just [show it](../../issues/new?template=show-your-film.yml). New themes, transitions, tools and hard-won lessons are welcome too. [CONTRIBUTING.md](CONTRIBUTING.md) has the rules and a pre-flight you can run before your first pull request.

## Lessons that save hours

- **Render at 4K, deliver smaller.** Render `landscape-4k` or `square-4k`, then downscale with Lanczos (`tools/deliver.sh`). Edges, text and 3D come out visibly cleaner than a native 1080p render.
- **Seek-safe or it breaks.** Every frame must be a pure function of time: one paused GSAP timeline, Three.js driven from `hf-seek`, no `Date.now()`, no unseeded random.
- **Loops:** give every ambient motion a whole number of cycles per loop (`sin(2π·n·t/LOOP)`), and verify the seam with `tools/loop_check.py`.
- **Fonts with non-Latin characters:** ship `latin-ext` subsets locally. Built-in fallbacks silently lose glyphs such as ş, ğ and İ.
- **Uppercase text:** in some languages (for example Turkish) CSS `text-transform: uppercase` changes "i" into "İ". Type display text in uppercase yourself and set `lang` per word.
- **Sound:** pure sine blips sound thin and eerie. Warm tuned timbres (marimba or wood block in one key, short room reverb) feel friendly (`tools/warm_sfx.py`).
- **Less text.** If a viewer needs to read to follow the story, the visuals aren't doing their job. Keep on-screen words to labels and one line per beat.
- **No progress bars.** A timeline bar at the bottom makes a brand film look like a screen recording.

## Credits and licenses

- Code and docs: [MIT](LICENSE).
- Fonts in `docs/assets/fonts` and `examples/*/assets/fonts` (Manrope, Instrument Serif, JetBrains Mono): SIL Open Font License 1.1, see [LICENSES](docs/assets/fonts/LICENSES.md).
- [HyperFrames](https://github.com/heygen-com/hyperframes) is by HeyGen. Install its skills with `npx skills add heygen-com/hyperframes`.
- If you generate music locally with Meta's MusicGen, note that its weights are **CC-BY-NC 4.0 (non-commercial)**. Use licensed music for commercial work.
- Acme, Acme Pulse and Acme Suite are fictional. Any resemblance to real products is coincidental.
