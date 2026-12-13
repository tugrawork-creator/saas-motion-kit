## What this adds

<!-- One or two sentences. For a film: the product, the format and the one message. -->

## Checklist

**A film** (`examples/community/…`)
- [ ] `python tools/preflight.py examples/community/<my-film>` says `ready for a pull request`
- [ ] I own this product, or I have permission to publish its name, logo and interface here
- [ ] Every claim on screen is true and its source is in `BRIEF.md`
- [ ] Fonts, music and sound are mine or licensed for redistribution, and the README credits them
- [ ] No rendered video in the pull request; the README links to it
- [ ] I added a row to `examples/community/README.md`

**A theme** (`docs/themes/…`)
- [ ] The four frames tell the Acme Pulse story and use no real brand's assets
- [ ] `docs/themes/data/NNN.json`, the thumbnail and the rebuilt gallery are included
- [ ] References marked `"verified": true` were opened and checked

**A tool or docs change**
- [ ] `python -m py_compile tools/*.py` passes and `tools/README.md` is updated

<!-- Delete the sections that do not apply. First pull request? CI waits for a maintainer to approve it; that is normal. -->
