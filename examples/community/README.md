# Community films

Films made with the kit by other people, for real products. Each folder holds the brief, the storyboard with its ledger and the HyperFrames composition, so you can see how the film was made and re-render it. The renders themselves are linked, not stored.

Unlike the rest of the repository, these are **not** Acme: the brands, names and interfaces here belong to the people who contributed them and are shown with their permission.

| Film | Product | Format | Theme it started from | New component | Made by |
|---|---|---|---|---|---|
| *Yours could be the first.* | | | | | |

## Add yours

1. Make the film with the [seven stages](../../playbook). Keep `BRIEF.md` and `STORYBOARD.md`.
2. Put the project in `examples/community/<product>-<format>/` with a `README.md` (the one message, the theme and how you changed it, your new component, a link to the video, credits and licences).
3. Run the same checks CI runs:

   ```bash
   python tools/preflight.py examples/community/<your-film>
   ```

4. Add a row to the table above and open a pull request.

The full rules (what you may show, what stays out of git, size limits) are in [CONTRIBUTING.md](../../CONTRIBUTING.md#add-your-film). If you would rather just share the finished video, open a [Show your film](https://github.com/tugrawork-creator/saas-motion-kit/issues/new?template=show-your-film.yml) issue instead.
