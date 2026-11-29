"""LinkNode watcher: rebuilds the map when notes change and publishes it safely.

- Builds with build_graph.py (no Qwen, skips node_modules/.obsidian/etc, refuses to
  publish if the map suddenly explodes in size).
- Full graph stays local in output/graph.full.json. Only a filtered copy
  (public_filter.txt) goes to output/graph.json, which the live page shows.
- If this folder's origin is the PUBLIC LinkNode repo, only index.html and
  output/graph.json are ever committed. Nothing else leaves your PC.
- If origin is the private linknode-builder repo, everything is backed up there,
  and the page files are copied to C:\\LinkNode-site (public) if that clone exists.
"""
import json, re, shutil, subprocess, sys, time
from datetime import datetime
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent
SITE_DIR = Path(r"C:\LinkNode-site")
NOTES_DIR = REPO_DIR / "notes"
FULL_GRAPH = REPO_DIR / "output" / "graph.full.json"
PUBLIC_GRAPH = REPO_DIR / "output" / "graph.json"
SITE_FILES = ["index.html", "output/graph.json"]
SKIP = {"node_modules", ".git", ".obsidian", ".vscode", "__pycache__", "venv", ".venv", "dist", "build", "out"}
POLL_INTERVAL = 3


def say(msg):
    print(f"[{datetime.now():%H:%M:%S}] {msg}", flush=True)


def git(args, repo=REPO_DIR):
    return subprocess.run(["git"] + args, cwd=str(repo), capture_output=True, text=True)


def notes_state():
    state = {}
    for p in NOTES_DIR.rglob("*.md"):
        if any(part.lower() in SKIP for part in p.parts):
            continue
        try:
            state[str(p)] = p.stat().st_mtime
        except OSError:
            pass
    return state


def build():
    res = subprocess.run([sys.executable, str(REPO_DIR / "build_graph.py"), "--vault", str(NOTES_DIR),
                          "--out", str(FULL_GRAPH)], cwd=str(REPO_DIR), capture_output=True, text=True)
    out = (res.stdout + res.stderr).strip()
    if res.returncode != 0:
        say("BUILD STOPPED, live map left as it was:\n    " + out.replace("\n", "\n    "))
        return False
    say(out)
    return True


def write_public_graph():
    patterns = []
    filt = REPO_DIR / "public_filter.txt"
    if filt.exists():
        patterns = [l.strip() for l in filt.read_text(encoding="utf-8").splitlines()
                    if l.strip() and not l.strip().startswith("#")]
    rx = re.compile("|".join(f"(?:{p})" for p in patterns), re.I) if patterns else None
    g = json.loads(FULL_GRAPH.read_text(encoding="utf-8"))
    keep = [n for n in g["nodes"] if not (rx and rx.search(str(n["id"])))]
    ids = {n["id"] for n in keep}
    links = [l for l in g["links"] if l["source"] in ids and l["target"] in ids]
    PUBLIC_GRAPH.write_text(json.dumps({"nodes": keep, "links": links}, indent=2), encoding="utf-8")
    say(f"Public map: {len(keep)} nodes ({len(g['nodes']) - len(keep)} private ones held back).")


def push(repo, paths, message):
    git(["add", "--"] + paths, repo)
    if not git(["diff", "--cached", "--quiet"], repo).returncode:
        say(f"No changes to publish in {repo.name}.")
        return
    git(["commit", "-m", message], repo)
    git(["pull", "--rebase", "--autostash", "origin", "main"], repo)
    res = git(["push", "origin", "main"], repo)
    say(f"Pushed {repo.name}." if res.returncode == 0 else f"PUSH FAILED for {repo.name}:\n{res.stderr}")


def sync():
    say("Notes changed. Rebuilding map...")
    if not build():
        return
    write_public_graph()
    msg = f"Update LinkNode map ({datetime.now():%Y-%m-%d %H:%M})"
    origin = git(["remote", "get-url", "origin"]).stdout.strip().lower()
    if "linknode-builder" in origin:
        push(REPO_DIR, ["."], msg)                      # private backup of everything
        if (SITE_DIR / ".git").exists():
            for rel in SITE_FILES:
                (SITE_DIR / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(REPO_DIR / rel, SITE_DIR / rel)
            push(SITE_DIR, SITE_FILES, msg)
        else:
            say(f"Live site not updated: {SITE_DIR} isn't set up yet.")
    else:
        say("Safe mode: this folder points at the PUBLIC repo, so only the page and the filtered map are published.")
        push(REPO_DIR, SITE_FILES, msg)


def main():
    say(f"Watching {NOTES_DIR} (Ctrl+C to stop)")
    last = notes_state()
    sync()
    while True:
        time.sleep(POLL_INTERVAL)
        now = notes_state()
        if now != last:
            time.sleep(1)
            sync()
            last = notes_state()


if __name__ == "__main__":
    main()
