import argparse
import json
import re
from pathlib import Path

IGNORE_DIRS = {"node_modules", ".git", ".next", "dist", "build", "out", "__pycache__", ".obsidian", ".vscode", "vendor", "site-packages", "venv", ".venv"}
IGNORE_DIR_SUFFIXES = (".zip",)
MAX_NODES = 600  # tripwire: a normal rebuild is ~150 nodes
IGNORE_FILES = {"LICENSE", "LICENSE.md", "CHANGELOG.md", "CODE_OF_CONDUCT.md", "CONTRIBUTING.md", "SECURITY.md"}

ALIASES = {
    "local ai": "Ollama",
    "localai": "Ollama",
    "qwen2.5": "Ollama",
    "qwen2.5:7b": "Ollama",
    "linknode face behind voice capsule v2": "Face Behind The Voice",
    "push by philc engine rule book": "Engine Rule Book",
    "02 claude takeover capsule push engine": "Claude Takeover Capsule",
    "01 new claude chat starter prompts": "Starter Prompts",
    "03 e2e push engine 2026 11 28": "E2E",
    "readme for muse": "Muse",
    "git": "Git",
    "github": "Git",
    "shorts": "Shorts",
    "memes": "Memes",
}

WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]+)?\]\]")
HEADING_RE = re.compile(r"^#{2,3}\s+(.+)$", re.MULTILINE)


_CANON: dict[str, str] = {}


def normalize_id(raw: str) -> str:
    display = re.sub(r"\s+", " ", raw.strip())
    lookup_key = re.sub(r"[\s_\-–—]+", " ", display.lower()).strip()
    if lookup_key in ALIASES:
        return ALIASES[lookup_key]
    # README / readme / Readme become one node: first spelling seen wins
    return _CANON.setdefault(lookup_key, display)


def iter_vault_markdown(root: Path):
    for p in root.rglob("*.md"):
        if any(part.lower() in IGNORE_DIRS for part in p.parts):
            continue
        if p.name in IGNORE_FILES:
            continue
        yield p


def extract_from_vault(vault_root: Path) -> tuple[list[dict], list[dict]]:
    raw_nodes: list[dict] = []
    raw_links: list[dict] = []

    for md_path in iter_vault_markdown(vault_root):
        text = md_path.read_text(encoding="utf-8", errors="ignore")
        note_id = normalize_id(md_path.stem)
        raw_nodes.append({"id": note_id, "group": 1})

        for match in WIKILINK_RE.findall(text):
            target = normalize_id(match)
            if target and target != note_id:
                raw_links.append({"source": note_id, "target": target})

        for heading in HEADING_RE.findall(text):
            clean_heading = re.sub(r"^\d+[\.\)]\s*", "", heading).strip()
            clean_heading = re.sub(r"[`*_]", "", clean_heading).strip()
            target = normalize_id(clean_heading)
            if target and target != note_id and len(target) <= 60:
                raw_nodes.append({"id": target, "group": 2})
                raw_links.append({"source": note_id, "target": target})

    return raw_nodes, raw_links


def sanitize_graph(raw_nodes: list[dict], raw_links: list[dict]) -> dict:
    nodes_by_id: dict[str, dict] = {}
    for n in raw_nodes:
        nid = normalize_id(n["id"])
        if not nid or nid.startswith(("http://", "https://")):
            continue
        existing = nodes_by_id.get(nid)
        if not existing or n.get("group", 2) < existing["group"]:
            nodes_by_id[nid] = {"id": nid, "group": n.get("group", 2)}

    clean_links: list[dict] = []
    seen_edges: set[tuple[str, str]] = set()
    for link in raw_links:
        src = normalize_id(link["source"])
        tgt = normalize_id(link["target"])
        if not src or not tgt or src == tgt:
            continue
        if src.startswith(("http://", "https://")) or tgt.startswith(("http://", "https://")):
            continue
        if src not in nodes_by_id:
            nodes_by_id[src] = {"id": src, "group": 2}
        if tgt not in nodes_by_id:
            nodes_by_id[tgt] = {"id": tgt, "group": 2}

        edge = (src, tgt)
        if edge not in seen_edges:
            seen_edges.add(edge)
            clean_links.append({"source": src, "target": tgt})

    return {"nodes": list(nodes_by_id.values()), "links": clean_links}


BACKBONE = [
    ("Push by PhilC", "Engine Rule Book"),
    ("Push by PhilC", "E2E"),
    ("Push by PhilC", "TikTok"),
    ("Push by PhilC", "LinkedIn"),
    ("Push by PhilC", "Metricool"),
    ("Push by PhilC", "Face Behind The Voice"),
    ("Engine Rule Book", "E2E"),
    ("Engine Rule Book", "WHAT9"),
    ("E2E", "WHAT9"),
    ("TikTok", "ElevenLabs"),
    ("TikTok", "Metricool"),
    ("YouTube", "Gemini"),
    ("Memes", "Push by PhilC"),
    ("Shorts", "TikTok"),
    ("Shorts", "YouTube"),
    ("LinkNode", "Knowledge Graph"),
    ("LinkNode", "Python"),
    ("LinkNode", "Ollama"),
    ("LinkNode", "GitHub Pages"),
    ("Knowledge Graph", "Python"),
    ("Knowledge Graph", "Ollama"),
    ("Git", "GitHub Pages"),
    ("Ollama", "Python"),
    ("Face Behind The Voice", "ElevenLabs"),
    ("Face Behind The Voice", "TikTok"),
]

KEYWORD_AFFINITY = {
    "Ollama":        ["ollama", "qwen", "local ai", "llm"],
    "Python":        ["python", "pathlib", "app.py", "script"],
    "Git":           ["git commit", "git push", "branch", ".gitignore"],
    "GitHub Pages":  ["github pages", "github.io", "deploy"],
    "Knowledge Graph": ["knowledge graph", "graph.json", "force graph", "d3", "linknode"],
    "TikTok":        ["tiktok", "vertical", "9:16"],
    "LinkedIn":      ["linkedin"],
    "ElevenLabs":    ["elevenlabs", "voiceover", "narration"],
    "Metricool":     ["metricool", "scheduler"],
    "Canva":         ["canva"],
    "Memes":         ["meme", "top text", "bottom text"],
    "Shorts":        ["short", "10s", "30s", "reel"],
    "E2E":           ["e2e", "end to end", "what9", "extract table"],
    "Face Behind The Voice": ["face behind", "host", "narrator"],
}


def main():
    parser = argparse.ArgumentParser(description="Build and sanitize LinkNode graph.json")
    parser.add_argument("--vault", type=Path, default=Path("notes"), help="Root directory of Markdown notes")
    parser.add_argument("--out", type=Path, default=Path("output/graph.json"), help="Output graph.json path")
    parser.add_argument("--merge", type=Path, default=None, help="Optional raw Ollama JSON to merge and sanitize")
    args = parser.parse_args()

    nodes, links = extract_from_vault(args.vault)

    if args.merge and args.merge.exists():
        extra = json.loads(args.merge.read_text(encoding="utf-8"))
        nodes.extend(extra.get("nodes", []))
        links.extend(extra.get("links", []))

    # Backbone edges
    for a, b in BACKBONE:
        nodes.extend([{"id": a, "group": 2}, {"id": b, "group": 2}])
        links.append({"source": a, "target": b})

    # Keyword affinity
    for md_path in iter_vault_markdown(args.vault):
        text = md_path.read_text(encoding="utf-8", errors="ignore").lower()
        note_id = normalize_id(md_path.stem)
        for topic, keywords in KEYWORD_AFFINITY.items():
            if any(kw in text for kw in keywords):
                links.append({"source": note_id, "target": topic})

    graph = sanitize_graph(nodes, links)
    if len(graph["nodes"]) > MAX_NODES:
        top = sorted(graph["nodes"], key=lambda n: n["group"])[:10]
        raise SystemExit(
            f"TRIPWIRE: {len(graph['nodes'])} nodes (limit {MAX_NODES}). Something that isn't your notes "
            f"got into the notes folder. Graph NOT updated. Check for project/code folders in notes. "
            f"First nodes: {[n['id'] for n in top]}"
        )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(graph, indent=2), encoding="utf-8")
    print(f"Wrote {len(graph['nodes'])} nodes and {len(graph['links'])} links to {args.out}")


if __name__ == "__main__":
    main()
