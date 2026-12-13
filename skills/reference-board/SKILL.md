---
name: reference-board
description: Compare candidate reference videos side by side and choose what to learn from each, before storyboarding a promo or motion video. Breaks each video the user supplies into shots and rhythm, builds a local board (contact sheets, shots on one time scale, a reading against the brief's tone and length), and turns the user's choices into credited REFERENCES.md rows. Use when someone has videos they love and asks which one to follow, how a reference is cut, or to compare references.
---

# reference-board

A film is only as good as what it learned from. This skill helps the user **choose** references, not collect them: put the candidates next to each other, read each against the brief, and decide what to borrow from which.

## Where the kit lives

`KIT` is two folders above this file: `${CLAUDE_SKILL_DIR}/../..`. If that path still shows a `${…}` placeholder, you are in a clone of the repository and `KIT` is the repository root. Run the tools from `KIT`; write everything else in the user's project. The tools need Python 3, `ffmpeg`, `ffprobe` and `pillow`.

## The rule

Borrow grammar (rhythm, structure, a transition type, a camera idea). Never take assets (their footage, frames, music, characters, logos or copy). Credit every reference by name and link. Read `KIT/creative/references.md` once before you start.

- **The user brings the files.** Work only with video files the user already has on their machine and may watch. Do not download videos from the web for them, and do not look for ways around a site's download restrictions.
- **Their work stays local.** Breakdowns go to `.references/` in the user's project. Make sure `.references/` is in the project's `.gitignore` before you write anything there.

## Steps

1. **Ask for 2 to 5 candidates** and, for each, who made it and where it can be watched. If the user does not know the creator or the link, say that the film cannot be credited yet and keep it as a study piece only. Also ask, if there is no `BRIEF.md` yet, for the film's lead tone (one from `KIT/creative/tone-matrix.md`) and its length.
2. **Break each one down:**
   ```bash
   python KIT/tools/breakdown.py <video> --id 01 --creator "<who>" --title "<title>" --url <link>
   ```
   Look at each `sheet.jpg` yourself. If a film that clearly has many shots comes back with one or two, it moves by dissolves or camera, not hard cuts: say so, and try `--threshold 0.05` once.
3. **Build the board** and open it for the user:
   ```bash
   python KIT/tools/reference_board.py --tone <tone> --duration <seconds> [--storyboard STORYBOARD.md]
   ```
   It writes `.references/board.html`. Tell the user the path and ask them to open it in a browser.
4. **Read it with them.** For each candidate say, in a sentence or two, what it is good for and what it is wrong for in *this* brief: pace against the tone, length against theirs, where the hook and the longest hold sit. Two candidates rarely serve the same purpose: one may teach the hook and another the proof moment. Recommend what to take from which, and say plainly when a favourite does not fit the brief.
5. **Gate: the user chooses** on the board (which films, what they borrow, in their own words) and copies the rows. Write them into `REFERENCES.md` next to the storyboard (`KIT/templates/REFERENCES.md`). A film with no creator and link does not go in.
6. **Carry it forward.** In the storyboard, write `ref:<id>` in the notes of each shot that borrows from a reference. `python KIT/tools/variety_audit.py STORYBOARD.md` fails when a `ref:` has no credited row.

## Honest limits

- Only hard cuts are measured. Dissolves, whips and fades through black are not cuts, and a cut between two similar dark shots can be missed at the default threshold (`--threshold 0.05` usually finds it).
- The reading compares pace and length with the brief. It cannot judge taste, story or craft: that is the user's call at the gate.
- A reference is something to learn from. A look so close it could pass for theirs is not borrowing grammar.
