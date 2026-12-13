# Contributing

Thank you for wanting to add to the kit. The kit has one rule, and it applies to contributions too: **no two films should feel like the same film.** A contribution is welcome when it gives the next person a new way to say something, or stops them repeating themselves.

## What you can add

| You have | It goes in | Start from |
|---|---|---|
| **A film you made with the kit** | `examples/community/<your-film>/` | [Add your film](#add-your-film) |
| **A new theme** (a visual language nobody has drawn yet) | `docs/themes/` | [Add a theme](#add-a-theme) |
| **A new transition** for the atlas | `docs/transitions/data.json` | [`creative/transition-atlas.md`](creative/transition-atlas.md) |
| **A fix or a new tool** | `tools/` | [`tools/README.md`](tools/README.md) |
| **A lesson that cost you hours** | the playbook stage it belongs to | [`playbook/`](playbook) |
| **Just the finished video** | an issue, no pull request needed | [Show your film](../../issues/new?template=show-your-film.yml) |

Not sure where something fits? Open an issue first and ask.

## Before your first pull request

GitHub holds the checks of a first-time contributor until a maintainer approves them, so your pull request can sit with no result for a while. That is the queue, not a verdict. You can run the same checks yourself in a few seconds:

```bash
python tools/preflight.py examples/community/<your-film>   # a film
python -m py_compile tools/*.py                            # a tool change
```

If pre-flight says `ready for a pull request`, CI will agree.

## Add your film

A community example is a real film for a real product, with everything a reader needs to see how it was made: the brief, the storyboard with its ledger, and the composition. The product can be yours, your employer's or a client's.

**The folder** — `examples/community/<product>-<format>/`, for example `examples/community/acme-pulse-tiktok/`:

| File | Why |
|---|---|
| `README.md` | What the film is, the one message, the theme you started from and how you changed it, the new component you invented, a link to the rendered video, and a **Credits and licenses** section |
| `BRIEF.md` | Stage 1, from [`templates/BRIEF.md`](templates/BRIEF.md). It names the truth source for every claim on screen |
| `STORYBOARD.md` | Stage 4, from [`templates/STORYBOARD.md`](templates/STORYBOARD.md): the message-and-tone sentence and the one-row-per-shot ledger. It must pass the variety audit |
| `index.html` and its assets | The HyperFrames composition, so the film can be previewed and re-rendered |
| `REFERENCES.md` | Only if a shot borrows from a reference video (`ref:<id>` in the ledger). See [`creative/references.md`](creative/references.md) |

**The rules**

1. **You may show the brand.** You own the product, or you have permission to publish its name, logo and interface here. Say which in the pull request.
2. **Everything on screen is true.** No invented customers, testimonials, statistics or capabilities. Imaginary components may simplify the product; they may not claim something it does not do ([`components/`](components)).
3. **Everything in the folder is yours to share.** Fonts under an open licence (ship the licence text), music and sound you made or have a licence to redistribute, no footage or frames from other people's videos. If a font's licence forbids redistribution, leave it out, git-ignore it and say so in the README.
4. **No renders in git.** MP4, MOV, WAV and GIF stay out. Link to the video (a release on your fork, your site, a social post) from the README.
5. **Stay small.** No file over 2 MB, the folder under 8 MB.
6. **One new component.** Every film in this repo invents at least one. Name yours in the README and the ledger.

**Then**

```bash
python tools/preflight.py examples/community/<your-film>
```

Add a row for your film to [`examples/community/README.md`](examples/community/README.md) and open the pull request. The logo, name and interface you add stay yours; you are giving this repository permission to show them as part of your example. The rest of your folder (storyboard, composition code, tools) is contributed under the repository's [MIT licence](LICENSE).

## Add a theme

Every theme in the gallery tells the same 45-second story about the fictional **Acme Pulse** in a different visual language. A new theme earns its place when its four frames could not be mistaken for any existing sheet.

1. Read two or three existing sheets and their data files first, for example `docs/themes/101-noise-cancelling.html` and `docs/themes/data/101.json`.
2. Copy [`docs/themes/_template.html`](docs/themes/_template.html) to `docs/themes/NNN-your-slug.html` with the next free number. Keep the shared chrome as it is and prefix your classes `.tNNN-`.
3. Draw the four key frames (hook, reveal, proof moment, CTA) in HTML, CSS and inline SVG. No scripts, no external requests, no images other than the Acme mark. Keep the story's facts: 38 dashboards, checkout conversion −18% since 09:42 after deploy #2231, a human presses **Roll back**, and **Start free**.
4. Write `docs/themes/data/NNN.json` with the same keys as the other data files. Mark a reference `"verified": true` only if you opened the link and it says what your note says.
5. Build the thumbnail and the gallery:

   ```bash
   python -m http.server 8766 --directory docs &
   python tools/make_thumbs.py --chrome "<path to chrome>" --only NNN
   python tools/build_gallery.py
   ```

6. Borrow grammar, never assets: no real brand's logo, product shot or copy in the frames. Real products belong in `references` only.

## Fix or add a tool

Tools use the Python standard library where they can (`numpy`, `pillow` and `soundfile` are the only extras), print their usage when called with no arguments, and exit non-zero when they find a problem so CI can gate on them. Add a row to [`tools/README.md`](tools/README.md).

## What happens to your pull request

A maintainer approves the checks, reads the storyboard, watches the film and replies. Expect questions about truth (where does this number come from?) and variety (why this transition, here?) more than about code style. Small fixes may be pushed straight to your branch if you allow edits from maintainers.

Security problems go through [`SECURITY.md`](SECURITY.md), not a public issue.
