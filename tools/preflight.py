"""Pre-flight for an example film: run locally what CI runs, before you open a pull request.

Usage:
  python tools/preflight.py examples/community/my-film
  python tools/preflight.py --all            # every folder under examples/community/

Checks (see CONTRIBUTING.md):
  1. the folder has README.md, BRIEF.md, STORYBOARD.md and index.html
  2. STORYBOARD.md passes tools/variety_audit.py (which also checks `ref:` credits)
  3. no rendered video or uncompressed audio, no file over 2 MB, the folder stays under 8 MB
  4. fonts and audio come with their licence: a "Credits and licenses" section in README.md,
     or a LICENSES.md / CREDITS.md file in the folder
  5. scripts and stylesheets loaded from a CDN carry an integrity hash (warning only)
Exit code 1 when a check fails, so it can gate CI. Standard library only.
"""
import argparse, glob, os, re, subprocess, sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
REQUIRED = ["README.md", "BRIEF.md", "STORYBOARD.md", "index.html"]
RENDERS = {".mp4", ".mov", ".webm", ".mkv", ".avi", ".wav", ".aiff", ".gif"}
LICENSED = {".woff", ".woff2", ".ttf", ".otf", ".mp3", ".m4a", ".ogg", ".opus", ".flac"}
LICENCE_FILES = {"licenses.md", "license.md", "licences.md", "licence.md", "credits.md"}
SKIP_DIRS = {"node_modules", ".hyperframes", "renders", "snapshots", ".thumbnails", ".git", "__pycache__", "capture"}
MAX_FILE = 2 * 1024 * 1024
MAX_TOTAL = 8 * 1024 * 1024
CREDITS = re.compile(r"^#{1,6}\s.*(credit|licen[cs]e)", re.I | re.M)
REMOTE = re.compile(r"<(script|link)\b[^>]*\b(?:src|href)\s*=\s*[\"']https?://[^\"']+[\"'][^>]*>", re.I)


def files_of(folder):
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for n in names:
            yield os.path.join(root, n)


def check(folder):
    errors, warnings = [], []
    rel = lambda p: os.path.relpath(p, folder).replace("\\", "/")
    if not os.path.isdir(folder):
        return [f"{folder} is not a folder"], []

    for name in REQUIRED:
        if not os.path.isfile(os.path.join(folder, name)):
            errors.append(f"missing {name}")

    story = os.path.join(folder, "STORYBOARD.md")
    if os.path.isfile(story):
        run = subprocess.run([sys.executable, os.path.join(HERE, "variety_audit.py"), story],
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        if run.returncode != 0:
            tail = [l for l in (run.stdout + run.stderr).splitlines() if l.strip()][-12:]
            errors.append("the variety audit has warnings (fix them or mark a deliberate repeat as motif:)\n      "
                          + "\n      ".join(tail))

    total, licensed, licence_file = 0, [], False
    for path in files_of(folder):
        size = os.path.getsize(path)
        total += size
        ext = os.path.splitext(path)[1].lower()
        if ext in RENDERS:
            errors.append(f"{rel(path)}: renders and uncompressed audio stay out of git; link to the video instead")
        elif size > MAX_FILE:
            errors.append(f"{rel(path)}: {size / 1048576:.1f} MB, over the 2 MB per-file budget")
        if ext in LICENSED:
            licensed.append(rel(path))
        if os.path.basename(path).lower() in LICENCE_FILES:
            licence_file = True
    if total > MAX_TOTAL:
        errors.append(f"the folder is {total / 1048576:.1f} MB, over the 8 MB budget")

    readme = os.path.join(folder, "README.md")
    if licensed and not licence_file:
        text = open(readme, encoding="utf-8", errors="replace").read() if os.path.isfile(readme) else ""
        if not CREDITS.search(text):
            errors.append(f"fonts or audio without a licence note ({licensed[0]}): add a 'Credits and licenses' "
                          "section to README.md or a LICENSES.md next to the files")

    index = os.path.join(folder, "index.html")
    if os.path.isfile(index):
        for tag in REMOTE.finditer(open(index, encoding="utf-8", errors="replace").read()):
            if "integrity=" not in tag.group(0).lower() and "rel=\"icon\"" not in tag.group(0).lower():
                warnings.append("a CDN script or stylesheet has no integrity hash: " + tag.group(0)[:110])
    return errors, warnings


def main():
    ap = argparse.ArgumentParser(description="Pre-flight an example film before a pull request.")
    ap.add_argument("folders", nargs="*", help="example folders, e.g. examples/community/my-film")
    ap.add_argument("--all", action="store_true", help="check every folder under examples/community/")
    a = ap.parse_args()
    folders = list(a.folders)
    if a.all:
        base = os.path.join(HERE, "..", "examples", "community")
        folders += sorted(d for d in glob.glob(os.path.join(base, "*")) if os.path.isdir(d))
    if not folders:
        if a.all:
            print("pre-flight · no community examples yet")
            return 0
        ap.print_usage()
        return 2

    failed = 0
    for folder in folders:
        errors, warnings = check(folder)
        print(f"pre-flight · {os.path.normpath(folder)}")
        for w in warnings:
            print(f"  [warn] {w}")
        for e in errors:
            print(f"  [fail] {e}")
        if errors:
            failed += 1
        else:
            print("  => ready for a pull request" + (" (read the warnings first)" if warnings else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
