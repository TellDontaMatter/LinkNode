"""
build_graph.py — builds output/graph.json from notes/*.md without needing Ollama.
Extracts: [[wikilinks]], ## headings, shared concept terms, folder grouping.
Run: python build_graph.py
Optionally tries Ollama for enrichment but falls back cleanly if unavailable.
"""

import json, re, urllib.request
from pathlib import Path
from collections import defaultdict

BASE = Path(__file__).resolve().parent
NOTES = BASE / "notes"
OUT   = BASE / "output" / "graph.json"

# ── helpers ──────────────────────────────────────────────────────────────────

def clean(s):
    s = re.sub(r"[_\-]", " ", str(s)).strip()
    s = re.sub(r"\s+", " ", s)
    return s.strip()

def pretty_stem(p: Path) -> str:
    return clean(p.stem)

def folder_label(p: Path) -> str:
    """Return the nearest date-folder label above a file, or None."""
    for part in reversed(p.relative_to(NOTES).parts[:-1]):
        if re.match(r"\d{2}[A-Z]{3}\d{4}", part):
            return part          # e.g. "27NOV2026"
        if part.lower() not in ("images", "shorts_10s", "shorts_30s",
                                 "stingers", "memes", "long_form",
                                 "mid_form", "masterclasses", "scheduling",
                                 "linknode_production_package_v2"):
            return clean(part)
    return None

def extract_wikilinks(text: str):
    return [clean(m) for m in re.findall(r"\[\[([^\]]+)\]\]", text)]

def extract_headings(text: str):
    raw = re.findall(r"^#{2,3} (.+)", text, re.MULTILINE)
    results = []
    for m in raw:
        # strip leading "N. " or "N) "
        m = re.sub(r"^\d+[\.\)]\s*", "", m).strip()
        # strip markdown bold/italic
        m = re.sub(r"\*+", "", m).strip()
        m = clean(m)
        if 4 <= len(m) <= 55 and not m.startswith("0."):
            results.append(m)
    return results[:6]

def try_ollama(title, content):
    payload = {
        "model": "qwen2.5:7b",
        "prompt": f"Note title: {title}\n\nContent:\n{content[:800]}\n\n"
                  f"Return ONLY valid JSON: {{\"concepts\":[...],\"links_to\":[...]}}",
        "stream": False
    }
    try:
        req = urllib.request.Request(
            "http://localhost:11434/api/generate",
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=8) as r:
            resp = json.loads(r.read())["response"].strip()
            resp = resp.replace("```json","").replace("```","").strip()
            return json.loads(resp)
    except Exception:
        return None

# ── GROUP colours ─────────────────────────────────────────────────────────────
# group 1 = session/date folders  2 = note hubs  3 = concepts  4 = production types

GROUP = {
    "27NOV2026": 1, "28NOV2026": 1,
    "Push by PhilC": 2, "LinkNode": 2, "Project Alpha": 2,
    "Engine Rule Book": 3, "E2E": 3, "WHAT9": 3,
    "TikTok": 3, "LinkedIn": 3, "YouTube": 3, "Metricool": 3,
    "Local AI": 3, "Python": 3, "Ollama": 3, "Knowledge Graph": 3,
    "Git": 3, "GitHub Pages": 3,
    "ElevenLabs": 3, "Canva": 3, "Gemini": 3,
    "Push Check": 3, "Face Behind The Voice": 3,
    "Memes": 4, "Stingers": 4, "Shorts": 4,
    "Masterclass": 4, "Long Form": 4, "Mid Form": 4,
}

# ── SKIP low-value production template files ──────────────────────────────────
SKIP_PATTERNS = [
    r"short10_\d+", r"short30_\d+", r"stinger_\d+",
    r"meme_\d+", r"long_0\d", r"mid_0\d",
    r"schedule", r"captions", r"README_MUSE",
]

def should_skip(p: Path) -> bool:
    name = p.stem.lower()
    return any(re.search(pat, name) for pat in SKIP_PATTERNS)

# ── ALIASES: map variant spellings to canonical node IDs ─────────────────────
ALIASES = {
    "projectalfa": "Project Alpha",
    "processed projectalfa": "Project Alpha",
    "project alpha overview": "Project Alpha",
    "push by philc engine rule book": "Engine Rule Book",
    "push by philc   engine rule book": "Engine Rule Book",
    "linknode production capsule  v2": "Face Behind The Voice",
    "linknode face behind voice capsule v2": "Face Behind The Voice",
    "linknode face behind voice capsule v2 1": "Face Behind The Voice",
    "02 claude takeover capsule   push engine": "Claude Takeover Capsule",
    "01 new claude chat   starter prompts": "Starter Prompts",
    "03 e2e push engine 2026 11 28": "E2E",
    "03 e2e   push engine 2026 11 28": "E2E",
    "e2e (end to end)": "E2E",
    "e2e — push engine, end of session 2026 11 28": "E2E",
    "e2e   push engine, end of session 2026 11 28": "E2E",
    "02 claude takeover capsule push engine": "Claude Takeover Capsule",
    "claude takeover capsule   push engine": "Claude Takeover Capsule",
    "push by philc — engine rule book": "Engine Rule Book",
    "push by philc   engine rule book": "Engine Rule Book",
    "linknode production capsule  v2": "Face Behind The Voice",
    "linknode production capsule   v2": "Face Behind The Voice",
    "system instruction: multi tier production package generator": "Qwen Production Package",
    "required deliverables package": "Production Package",
    "phase 1: graphic assets & stingers": "Stingers",
    "readme for muse": "Muse",
    "readme muse scheduling": "Muse Scheduling",
    "readme": "LinkNode",
    "sse agency": "SSE Agency (Next.js)",
    "01 new claude chat starter prompts": "Starter Prompts",
    "04 tiktok ep01 calendar": "TikTok EP01 Calendar",
    "face behind the voice — locked rule": "Face Behind The Voice",
    "face behind the voice   locked rule": "Face Behind The Voice",
    "local ai implementation": "Local AI",
    "python integration": "Python",
    "integration and collaboration": "Push by PhilC",
    "how to take over (instructions for you, the new chat)": "Claude Takeover Capsule",
    "automation workflows": "Automation Workflows",
    "04 tiktok ep01 calendar": "TikTok EP01 Calendar",
    "qwen production instruction capsule": "Ollama",
    "sse agency": "SSE Agency",
}

def canonicalize(label: str) -> str:
    key = label.lower().strip()
    return ALIASES.get(key, label)

# ── BUILD ─────────────────────────────────────────────────────────────────────

def build():
    nodes_map = {}   # id → group
    edges_set = set()

    def add_node(label: str, group: int = 3):
        label = canonicalize(label)
        if label and len(label) > 1:
            nodes_map.setdefault(label, group)

    def add_edge(a: str, b: str):
        a, b = canonicalize(a), canonicalize(b)
        if a and b and a != b:
            key = tuple(sorted([a, b]))
            edges_set.add(key)

    # ── seed anchor nodes ─────────────────────────────────────────────────────
    for label, group in GROUP.items():
        add_node(label, group)

    # ── 1. scan notes ─────────────────────────────────────────────────────────
    all_md = [p for p in NOTES.rglob("*.md") if not should_skip(p)]

    for path in all_md:
        raw_title = pretty_stem(path)
        title = canonicalize(raw_title)
        date_folder = folder_label(path)
        content = path.read_text(encoding="utf-8", errors="ignore")

        add_node(title, 2)

        # link to date folder
        if date_folder:
            folder_node = clean(date_folder)
            add_node(folder_node, GROUP.get(folder_node, 1))
            add_edge(folder_node, title)

        # wikilinks
        for wl in extract_wikilinks(content):
            add_node(wl, 3)
            add_edge(title, wl)

        # headings → concept nodes
        for h in extract_headings(content)[:6]:
            if len(h) < 60:
                add_node(h, 3)
                add_edge(title, h)

        # optional Ollama enrichment
        ollama_data = try_ollama(title, content)
        if ollama_data:
            for concept in ollama_data.get("concepts", [])[:5]:
                c = canonicalize(clean(concept))
                add_node(c, 3)
                add_edge(title, c)
            for link in ollama_data.get("links_to", [])[:3]:
                l = canonicalize(clean(link))
                add_node(l, 3)
                add_edge(title, l)

    # ── 2. hard-coded semantic backbone ──────────────────────────────────────
    backbone = [
        ("Push by PhilC", "Engine Rule Book"),
        ("Push by PhilC", "E2E"),
        ("Push by PhilC", "TikTok"),
        ("Push by PhilC", "LinkedIn"),
        ("Push by PhilC", "Push Check"),
        ("Push by PhilC", "Face Behind The Voice"),
        ("Push by PhilC", "Metricool"),
        ("Engine Rule Book", "WHAT9"),
        ("Engine Rule Book", "E2E"),
        ("E2E", "WHAT9"),
        ("TikTok", "ElevenLabs"),
        ("TikTok", "Metricool"),
        ("YouTube", "Gemini"),
        ("Memes", "Push by PhilC"),
        ("Stingers", "Push by PhilC"),
        ("Shorts", "TikTok"),
        ("Shorts", "YouTube"),
        ("Masterclass", "LinkNode"),
        ("Masterclass", "Git"),
        ("Masterclass", "Local AI"),
        ("LinkNode", "Knowledge Graph"),
        ("LinkNode", "Python"),
        ("LinkNode", "Local AI"),
        ("LinkNode", "Ollama"),
        ("LinkNode", "GitHub Pages"),
        ("Knowledge Graph", "Python"),
        ("Knowledge Graph", "Ollama"),
        ("Git", "GitHub Pages"),
        ("Local AI", "Ollama"),
        ("Local AI", "Python"),
        ("Face Behind The Voice", "ElevenLabs"),
        ("Face Behind The Voice", "TikTok"),
    ]
    for a, b in backbone:
        add_node(a); add_node(b)
        add_edge(a, b)

    # ── 3. topic affinity cross-links (keyword matching) ─────────────────────
    topic_keywords = {
        "Local AI":        ["local ai", "ollama", "qwen", "llm", "ai model"],
        "Python":          ["python", "pathlib", "app.py", "script"],
        "Git":             ["git", "commit", "push", "branch", "gitignore"],
        "GitHub Pages":    ["github pages", "github.io", "deploy", "pages"],
        "Knowledge Graph": ["knowledge graph", "graph.json", "force graph", "d3", "linknode"],
        "TikTok":          ["tiktok", "vertical", "9:16", "short form"],
        "LinkedIn":        ["linkedin"],
        "ElevenLabs":      ["elevenlabs", "voiceover", "narration", "pacing"],
        "Metricool":       ["metricool", "scheduler", "schedule"],
        "Canva":           ["canva"],
        "Memes":           ["meme", "top text", "bottom text"],
        "Stingers":        ["stinger", "motion graphic"],
        "Shorts":          ["short", "10s", "30s", "reel"],
        "Masterclass":     ["masterclass", "step-by-step", "teleprompter"],
        "Push Check":      ["push check", "push-check.lovable", "door"],
        "E2E":             ["e2e", "end to end", "what9", "extract table"],
        "Face Behind The Voice": ["face behind", "host", "bald", "narrator"],
    }
    for path in all_md:
        raw_title = pretty_stem(path)
        title = canonicalize(raw_title)
        content = path.read_text(encoding="utf-8", errors="ignore").lower()
        for topic, keywords in topic_keywords.items():
            if any(kw in content for kw in keywords):
                add_edge(title, topic)

    # ── 4. emit ───────────────────────────────────────────────────────────────
    # only keep nodes that have at least one edge
    connected = set()
    for a, b in edges_set:
        connected.add(a); connected.add(b)
    for label in list(nodes_map):
        if label not in connected:
            del nodes_map[label]

    nodes = [{"id": label, "group": g} for label, g in sorted(nodes_map.items())]
    links = [{"source": a, "target": b} for a, b in sorted(edges_set)
             if a in nodes_map and b in nodes_map]

    OUT.write_text(json.dumps({"nodes": nodes, "links": links}, indent=2), encoding="utf-8")
    print(f"✓ wrote {len(nodes)} nodes, {len(links)} links → {OUT}")

if __name__ == "__main__":
    build()
