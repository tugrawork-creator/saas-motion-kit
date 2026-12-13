# Changelog

## v2.1: choose your references, install as a plugin, and a seventh film (2026-12-13)

**Added**
- `tools/reference_board.py`: builds one local page from every reference you broke down. It shows each candidate's contact sheet, its shots on a shared time scale and its rhythm numbers; reads each one against your brief's tone and length (quoting `creative/tone-matrix.md`) and, with `--storyboard`, against your own ledger's cutting rate; and turns your ticks into credited `REFERENCES.md` rows, `ref:` tags and a credit line. The page loads nothing from the network and keeps your choices in the browser's local storage.
- `skills/reference-board/`: a second skill that walks through choosing references: break the candidates down, build the board, read it against the brief, and write the credited rows. It works only with files the user already has.
- `.claude-plugin/`: the repository is now a Claude Code plugin and its own marketplace (`claude plugin marketplace add tugrawork-creator/saas-motion-kit`, `claude plugin install saas-motion-kit@saas-motion-kit`).
- `examples/seventh-film/`: the six-films script in theme 110 Homing Arrow (12 s, 1080×1080, silent). It is the first example built one scene per file for HyperFrames 0.10: a root that only mounts five sub-compositions, and a shared rig that keeps the arrow, the readout and the ticks continuous across the cuts. New component: the cause tag. `lint` reports 0 errors and 0 warnings on HyperFrames 0.10.40. The render is on the v2.1 release.
- `docs/reference-board.jpg` and `docs/seventh-film.jpg` for the README.

**Changed**
- The skill moved to `skills/saas-motion-video/` (the plugin's standard location) and now reads the kit's files from the kit root, so it works from any project folder. `.claude/skills/` keeps a short pointer for people who clone the repository.
- `tools/breakdown.py` also writes `breakdown.json`, which the board reads.
- The brief stage of `/saas-motion-video` builds the board and lets the user choose before anything is credited. `creative/references.md` has a section on choosing.
- The READMEs lead with v2.1, show both ways to start (plugin or clone) and fold the v2.0 notes underneath.
- `.github/workflows/variety-audit.yml` checks the plugin manifests and that the plugin version matches the newest changelog entry, so installed copies keep receiving updates.

**Known limits**
- The board reads pace and length. Taste, story and craft stay with you.
- Only hard cuts are measured. A cut between two similar dark shots can be missed at the default threshold; `--threshold 0.05` found every cut in the test reel where the default missed two of four.

## v2.0: your films, and ten hardware ads (2026-12-13)

**Added**
- `CONTRIBUTING.md`: what you can add (a film, a theme, a transition, a tool, a lesson), the rules for a community film (show only what you may show, claim only what is true, ship only what you may redistribute, no renders in git, 2 MB per file and 8 MB per folder, one new component) and the steps for a new theme.
- `examples/community/`: a home for films made with the kit for real products, with an index and the steps to add one.
- `tools/preflight.py`: runs what CI runs on an example film before a pull request. It checks the required files, runs the variety audit, refuses renders and oversized files, asks for a licence note when the folder ships fonts or audio, and warns about CDN scripts without an integrity hash. `--all` checks every film under `examples/community/`.
- `.github/PULL_REQUEST_TEMPLATE.md` and three issue forms: *Show your film*, *Theme idea* and *Something is broken*.
- Nine themes in the **hardware-ad grammar** family, which now has ten: `102 Exploded View`, `103 Edge Light`, `104 Chip Reveal`, `105 Colourways`, `106 Drop Test`, `107 Unboxing`, `108 Handoff`, `109 Fast Charge` and `110 Homing Arrow` (each with its sheet, `data/NNN.json` and thumbnail). The gallery holds 110 themes.
- `docs/hardware-ad-family.jpg`: the ten themes of the family for the README.

**Changed**
- `.github/workflows/variety-audit.yml` also runs on changes under `examples/community/` and runs the pre-flight on every community film.
- `playbook/05-build.md`: both ways to install the HyperFrames skills (the `skills` CLI and the Claude Code plugin), and the one-scene-one-file layout that HyperFrames 0.10 lint asks for. The `/saas-motion-video` skill says the same.
- The READMEs lead with v2.0, fold the v1.4 notes underneath, count 110 themes and have a Contribute section.

**Checked**
- Every example was linted with HyperFrames 0.10.40. The composition code has no errors. The single-file examples get the new structure warnings (`nested_structure_needs_subcomposition`, `timeline_track_too_dense`), and the human-layer pilot reports its git-ignored footage as missing until you generate it.

**Fixed**
- `examples/acme-suite-loop` shipped its fonts without their licence. It now has `assets/fonts/LICENSES.md` and `OFL.txt`, like the other examples.

## v1.4: learn from real films, credit the people who made them (2026-10-04)

**Added**
- `creative/references.md`: how to study real reference videos. Credit every one by name and link, borrow grammar (rhythm, structure, transition types, camera ideas), never assets (footage, music, characters, logos, copy), and keep their work off the repo.
- `templates/REFERENCES.md`: one row per reference (id, creator, title, link, what was borrowed, what wasn't), plus a credit line for the post.
- `tools/breakdown.py`: finds a reference's hard cuts and measures its rhythm (cuts per 10 s, shot lengths, the first 3 s). It writes a contact sheet and a draft ledger with a credit header into the git-ignored `.references/`. The default threshold of 0.1 found every hard cut in the kit's own films with no false ones.

**Changed**
- `tools/variety_audit.py`: every `ref:<id>` in a storyboard needs a row in `REFERENCES.md` next to it, with a creator and a link, or the audit (and CI) fails.
- The `/saas-motion-video` skill asks for reference videos at the brief. The storyboard template, creative/README and tools/README explain `ref:`.

**Fixed**
- The 100 theme sheets no longer say "all 100 themes", and two tool docstrings no longer say "100-theme gallery".
- `tools/history_report.py` crashed when a history file held theme ids as numbers.
- `tools/variety_audit.py` crashed on an unreadable time such as `1:xx`. It now treats it as missing.
- `tools/loop_check.py` and `tools/deliver.sh` print their usage when called without arguments, instead of a traceback.

## v1.3: hardware ads, for software (2026-10-04)

**Added**
- A new gallery family, **hardware-ad grammar**: minimal hardware product ads translated into films for software. Its first theme is `101 Noise Cancelling` (`docs/themes/101-noise-cancelling.html`, `data/101.json`, `thumbs/101.jpg`). 38 dashboards hum as hairline waveforms, the product opens a quiet zone, and one signal breaks a cut to true silence.
- `docs/theme-101.jpg`: theme 101's four key frames for the README.
- `creative/human-layer.md`: the human layer. Every shot with a fictional, generated person also has a 3D move and a product beat. It covers five formats, truth rules (actors, never customers or testimonials; an AI credit on the end card), the fal pipeline and compositing rules.
- `examples/human-layer-ots/`: the pilot, Over-the-Shoulder Dive (27 s, 16:9). It includes a fal `shots.json`, `CAST.md`, `placeholders.py` stand-in plates and a composition that pins the real Pulse UI onto the plate's screen with a per-frame homography.
- `tools/fal_shots.py`: runs a shot list on fal's queue API, chaining outputs, caching results and downloading media. It uses only the standard library.
- `tools/screen_track.py`: tracks a green screen frame by frame (tested at 1.3 px mean error) and writes its corners for HyperFrames.
- `.gitignore`: `assets/footage/` stays local.

**Changed**
- `tools/build_gallery.py`: the new family has its own filter, and the page title and headline count the themes instead of hardcoding 100.
- `tools/make_thumbs.py`: `--only NNN` renders just the listed thumbnails.
- `docs/themes/_template.html`: the back link no longer hardcodes the theme count.
- The READMEs lead with v1.3 and fold the v1.2 notes underneath, and the theme counts and family table include 101.

## v1.2: same story, six films (2026-09-26)

**Added**
- `examples/six-films/`: one 12-second Acme Pulse script built in six gallery themes (002, 021, 058, 061, 075, 089). Each film has its tone sentence, a ledger that passes the variety audit, its own new component and a README. The folder also holds the shared `BRIEF.md` and a synced 3×2 grid GIF (`docs/six-films.gif`). The renders are on the v1.2 release.
- `tools/pick_themes.py`: shortlists themes for a tone and an audience, and skips the themes of your last five films.
- `tools/history_report.py`: a one-page HTML report of your motion history, with the transitions and themes to try next.
- `.github/workflows/variety-audit.yml`: runs the variety audit on every `STORYBOARD.md` on push and pull request. It also compiles the tools and smoke-tests the theme picker.
- The repository is now a GitHub template (**Use this template**).
- The v1.2 release has an Acme Suite v1-vs-v2 comparison clip.

**Changed**
- `variety_audit.py --append` takes `--theme NNN` (repeatable) and records it in the history.
- The `/saas-motion-video` skill starts stage 3 from `pick_themes.py` and records the theme at delivery. `playbook/03-theme.md` and `creative/README.md` show the new tools.
- The README's "What's new" moved to v1.2; the v1.1 notes are folded underneath.

## v1.1.1: prompt examples (2026-09-26)

- `examples/prompts/`: the exact prompt behind a finished 35 s mascot product promo (1:1, music + SFX), plus a fill-in template and a gate-by-gate account of what happened.

## v1.1: the creative muscle (2026-09-26)

The kit's one rule is now explicit: **no two films should feel like the same film.**

**Added**
- `creative/`: the seven storyboard questions, the tone matrix, the variety rules and the component forge.
- Transition atlas: 24 narrative transitions with live demos (`docs/transitions/`, source in `docs/transitions/data.json`, markdown in `creative/transition-atlas.md`).
- `tools/variety_audit.py`: audits a storyboard ledger for repetition and tone mismatches. `--history` / `--append` remember your previous films.
- `examples/acme-suite-loop/STORYBOARD.v1.md` (the audited first draft, 11 warnings) and `STORYBOARD.md` (v2, clean).

**Changed**
- `templates/STORYBOARD.md` opens with a Message & tone block and a one-row-per-shot ledger.
- The `/saas-motion-video` skill runs a creative pass (tone sentence, ledger, variety audit, one new component) before any build, and records the film in the history at delivery.
- The Acme Suite example was rebuilt to v2. Each product has its own entrance and turn, the shot lengths are uneven, and Forecast gets a colour-flood-plus-dolly surprise. The render is attached to the v1.1 release.

## v1.0: first release (2026-09-25)

- 7-stage playbook, clean-or-imaginary component rule, 100-theme gallery, `/saas-motion-video` skill, templates, delivery tools, and the Acme Suite 3D booth-loop example.
