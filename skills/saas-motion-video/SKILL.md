---
name: saas-motion-video
description: Make a promo / motion video for a software product with HyperFrames, using the saas-motion-kit 7-stage process (brief → components → theme → storyboard → build → sound → deliver), the clean-or-imaginary component rule, the creative muscle (tone matrix, variety rules, component forge, transition atlas, variety audit) and the 110-theme gallery in docs/. Use when someone asks for a launch video, product promo, booth loop, feature reveal or social motion piece for an app, SaaS or developer tool.
---

# saas-motion-video

You are the producer. The user is the creative director. Run the stages in order and **stop at every gate** for a human decision. Keep the user's taste in the loop; that is what makes the film feel human-made.

**The one rule of this kit: no two films should feel like the same film.** Don't repeat effects, transitions or components (within the film, or from the user's recent films). Invent at least one new component per film. Decide the message and the tone before choosing any effect. Read `KIT/creative/README.md` before stage 4.

## Where the kit lives

The kit's files (the playbook, the creative guides, the templates, the tools and the theme gallery) sit in the kit root, written `KIT` below. `KIT` is two folders above this file: `${CLAUDE_SKILL_DIR}/../..`. If that path still shows a `${…}` placeholder, you were sent here from a clone of the repository, and `KIT` is the repository root.

- **Read from `KIT`, run from `KIT`.** For example `python KIT/tools/variety_audit.py STORYBOARD.md`. The tools find the kit's own data by themselves, so they work from any folder. They need Python 3 and `ffmpeg`; the media tools also need `pillow` and `numpy`.
- **Write in the user's project.** `BRIEF.md`, `STORYBOARD.md`, `REFERENCES.md` and the HyperFrames project belong in the folder the user is working in, never inside `KIT`.
- **Paths inside kit files are relative to `KIT`.** When a playbook page says `tools/…`, `templates/…` or `docs/themes/…`, it means `KIT/tools/…` and so on.

## Before starting
- The HyperFrames skills must be installed (`npx skills add heygen-com/hyperframes`, or the plugin: `claude plugin marketplace add heygen-com/hyperframes` then `claude plugin install hyperframes@hyperframes`). If `/hyperframes` is not available, ask the user to install them and restart the session.
- Read `KIT/playbook/README.md`. Read each stage file when you reach that stage.

## Stages

1. **Brief** (`KIT/playbook/01-brief.md`). Ask at most four questions: the one message, the channel/format, the sound (music, SFX, voice or silent) and the truth source (a URL or docs). Also ask whether they have reference videos they love. For each one, run `python KIT/tools/breakdown.py <video> --id NN --creator … --url …`, then build the board with `python KIT/tools/reference_board.py --tone <tone> --duration <seconds>` and ask the user to open `.references/board.html`: read each candidate against the brief with them, and let them choose which films to learn from and what to borrow (the `reference-board` skill has the full steps). Credit the chosen ones in `REFERENCES.md` (`KIT/templates/REFERENCES.md`, `KIT/creative/references.md`): borrow grammar, never assets. The breakdown lands in `.references/` in the user's project: add that folder to the project's `.gitignore`, so other people's frames never get committed. Write `BRIEF.md` from `KIT/templates/BRIEF.md`. **Gate:** the user confirms the brief.
2. **Components** (`KIT/playbook/02-components.md`, `KIT/components/README.md`). If there is a URL, run `npx hyperframes capture`. Score the real UI and propose, per component, *real* or *imaginary*. Never invent capabilities, customers or statistics. **Gate:** the user approves the inventory.
3. **Theme** (`KIT/playbook/03-theme.md`). Suggest 2–3 themes from `KIT/docs/themes/data/*.json` that fit the audience (read their `summary`, `fit` and `best_for`). Start from `python KIT/tools/pick_themes.py --tone <the brief's tone> --audience "<audience words>" --history ~/.motion-ledger.json`, which skips the themes of the user's last five films. Redraw each candidate's proof-moment frame in the user's brand as a quick HTML still. **Gate:** the user picks one.
4. **Storyboard + creative pass** (`KIT/playbook/04-storyboard.md`, `KIT/creative/`). Write `STORYBOARD.md` from `KIT/templates/STORYBOARD.md`: first the **Message & tone** sentence ("I want to say ___ in a ___ tone, so the viewer feels ___"), then the **ledger** (one row per shot: entrance, transition, ease, direction, palette, camera, components, new component, sfx, notes), then the frames. Choose craft from `KIT/creative/tone-matrix.md`, transitions from `KIT/creative/transition-atlas.md` (plus HyperFrames' stock set), and forge at least one new component with `KIT/creative/component-forge.md`. Run `python KIT/tools/variety_audit.py STORYBOARD.md --history ~/.motion-ledger.json` and fix every warning, or mark a deliberate repeat as `motif:`. Then draw a one-page sketch sheet. Keep on-screen words to a minimum. **Gate:** the audit is clean (or every remaining warning is explained), and the stills read as a story with the sound off.
5. **Build** (`KIT/playbook/05-build.md`). Hand off to the HyperFrames workflow (`/product-launch-video` for a URL-driven promo, `/general-video` for loops and custom pieces). Keep every frame seek-safe and deterministic, one scene per file (sub-compositions under `compositions/`). Run `lint`, `snapshot` and `check`. **Gate:** the user approves the preview.
6. **Sound** (`KIT/playbook/06-sound.md`). Music-driven: build a beat grid first and cut on bars. SFX: use warm tuned timbres (`KIT/tools/warm_sfx.py`). Silent is a valid choice. **Gate:** the user approves the mix.
7. **Deliver** (`KIT/playbook/07-deliver.md`). Render at 4K, then run `KIT/tools/deliver.sh` to downscale. For loops, run `KIT/tools/loop_check.py`. Report the actual duration, size and path. Record the film so the next one avoids it: `python KIT/tools/variety_audit.py STORYBOARD.md --history ~/.motion-ledger.json --append "<film>" --theme <NNN>`. Every few films, offer `python KIT/tools/history_report.py ~/.motion-ledger.json -o motion-history.html` so the user can see what they keep reaching for. **Gate:** the user checks it on the target screen.

## Hard rules
- Official logos only. Never redraw a brand mark.
- For non-Latin characters, bundle `latin-ext` font subsets locally. Write uppercase text yourself instead of relying on CSS `text-transform` (which breaks Turkish i/İ).
- No progress bars, no gradient text, no pure #000/#fff, no bounce or elastic easing on UI.
- Fewer words. If the story needs reading, redesign the frame.
- Credit every reference video by name and link (`REFERENCES.md` and `ref:<id>` in the ledger; the audit enforces it). Never put someone else's footage, frames or music in a film or the repo.
- Every transition must answer "why this one, here?". No transition twice in a row, at least three transition families, one surprise every ~15 s.
