#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const ROOT = __dirname;
const TPL = path.join(ROOT, "templates");
const OUT = path.join(ROOT, "out");

function read(p) {
  return fs.readFileSync(p, "utf8");
}

function write(p, s) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, s);
}

function ensureTemplates() {
  fs.mkdirSync(TPL, { recursive: true });
  const defaults = {
    "blueprint.md": "# Blueprint\n\nWANT: {{WANT}}\nFILE: {{FILE_NAME}}\n\n## Build\nMake the smallest tool that matches WANT.\nUse the styleguide as the only style reference.\nDo not add slots the WANT did not state.\n\n## File in play\n{{FILE_EXCERPT}}\n",
    "spec-sheet.md": "# Specification sheet\n\nWANT: {{WANT}}\nFILE: {{FILE_NAME}}\n\n## Must\n- Take a file\n- Apply the preloaded styleguide\n- Keep and reuse templates\n- Emit blueprint prompt, specification sheet, and spec\n\n## Style lock\n{{GUIDE}}\n",
    "spec.md": "WANT: {{WANT}}\nFILE: {{FILE_NAME}}\nGUIDE: styleguide.md\nOUT: blueprint + specification sheet + spec\n",
  };
  let built = [];
  for (const [name, body] of Object.entries(defaults)) {
    const dest = path.join(TPL, name);
    if (!fs.existsSync(dest)) {
      write(dest, body);
      built.push(name);
    }
  }
  return built;
}

function excerpt(text, n) {
  const t = String(text || "").trim();
  if (t.length <= n) return t;
  return t.slice(0, n) + "\n…";
}

function fill(tpl, map) {
  return tpl.replace(/\{\{([A-Z_]+)\}\}/g, function (_, key) {
    return map[key] != null ? map[key] : "";
  });
}

function parseArgs(argv) {
  const out = { file: null, want: null, guide: path.join(ROOT, "styleguide.md") };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--file") out.file = argv[++i];
    else if (a === "--want") out.want = argv[++i];
    else if (a === "--want-file") out.want = read(argv[++i]).trim();
    else if (a === "--guide") out.guide = argv[++i];
    else if (!a.startsWith("--") && !out.file) out.file = a;
  }
  return out;
}

function main() {
  const built = ensureTemplates();
  const args = parseArgs(process.argv.slice(2));
  const wantPath = path.join(ROOT, "want.txt");
  const want = (args.want || (fs.existsSync(wantPath) ? read(wantPath).trim() : "")).trim();
  if (!want) {
    console.error("Need WANT. Use --want, --want-file, or want.txt");
    process.exit(1);
  }

  let fileName = "(none)";
  let fileBody = "";
  if (args.file) {
    const fp = path.resolve(args.file);
    if (!fs.existsSync(fp)) {
      console.error("File not found: " + fp);
      process.exit(1);
    }
    fileName = path.basename(fp);
    fileBody = read(fp);
  }

  const guide = fs.existsSync(args.guide) ? read(args.guide).trim() : "";
  const map = {
    WANT: want,
    FILE_NAME: fileName,
    FILE_EXCERPT: excerpt(fileBody, 1200),
    GUIDE: guide,
  };

  fs.mkdirSync(OUT, { recursive: true });
  const blueprint = fill(read(path.join(TPL, "blueprint.md")), map);
  const sheet = fill(read(path.join(TPL, "spec-sheet.md")), map);
  const spec = fill(read(path.join(TPL, "spec.md")), map);

  write(path.join(OUT, "blueprint.md"), blueprint);
  write(path.join(OUT, "spec-sheet.md"), sheet);
  write(path.join(OUT, "spec.txt"), spec);

  const prompt = [
    "Build from this pack. Do not add slots.",
    "",
    spec.trim(),
    "",
    "--- blueprint ---",
    blueprint.trim(),
    "",
    "--- specification sheet ---",
    sheet.trim(),
  ].join("\n") + "\n";

  write(path.join(OUT, "prompt.txt"), prompt);

  if (built.length) console.error("built templates: " + built.join(", "));
  console.error("wrote out/blueprint.md out/spec-sheet.md out/spec.txt out/prompt.txt");
  process.stdout.write(prompt);
}

main();
