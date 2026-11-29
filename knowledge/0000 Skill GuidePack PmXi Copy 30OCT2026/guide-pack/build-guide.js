#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const ROOT = __dirname;
const TPL = path.join(ROOT, "templates", "styleguide.md");

function read(p) {
  return fs.readFileSync(p, "utf8");
}

function parseArgs(argv) {
  const out = { want: "", extra: "", dest: path.join(ROOT, "styleguide.md") };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--want") out.want = argv[++i];
    else if (a === "--want-file") out.want = read(argv[++i]).trim();
    else if (a === "--extra") out.extra = argv[++i];
    else if (a === "--extra-file") out.extra = read(argv[++i]).trim();
    else if (a === "--out") out.dest = argv[++i];
    else if (a === "--template") out.tpl = argv[++i];
  }
  return out;
}

function fill(tpl, map) {
  return tpl.replace(/\{\{([A-Z_]+)\}\}/g, function (_, key) {
    return map[key] != null ? map[key] : "";
  });
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  const wantPath = path.join(ROOT, "want.txt");
  const want = (args.want || (fs.existsSync(wantPath) ? read(wantPath).trim() : "")).trim();
  if (!want) {
    console.error("Need WANT. --want, --want-file, or want.txt");
    process.exit(1);
  }
  const tplPath = args.tpl || TPL;
  if (!fs.existsSync(tplPath)) {
    fs.mkdirSync(path.dirname(tplPath), { recursive: true });
    fs.writeFileSync(
      tplPath,
      "# Styleguide\n\nWANT: {{WANT}}\n\nStated lines only. Missing slots do not exist.\n{{EXTRA}}\n"
    );
    console.error("built template " + tplPath);
  }
  const body = fill(read(tplPath), { WANT: want, EXTRA: args.extra || "" }).trim() + "\n";
  fs.writeFileSync(path.resolve(args.dest), body);
  console.error("wrote " + args.dest);
  process.stdout.write(body);
}

main();
