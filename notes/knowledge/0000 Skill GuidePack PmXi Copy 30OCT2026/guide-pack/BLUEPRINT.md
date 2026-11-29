# Blueprint — Guide Pack

```
WANT ──┐
FILE ──┼──► apply ──► spec
GUIDE ─┘         ├──► specification sheet
TEMPLATES ◄──────┤
                 └──► blueprint
                         └──► prompt (all three)
```

## Build
1. Load styleguide.md (preloaded). Swap file to change style.
2. If templates/ is empty, write the three default templates. After that, reuse.
3. Read WANT (want.txt or --want).
4. Read the target FILE (optional but this tool is for a file).
5. Fill {{WANT}} {{FILE_NAME}} {{FILE_EXCERPT}} {{GUIDE}}.
6. Write out/spec.txt, out/spec-sheet.md, out/blueprint.md, out/prompt.txt.

## Surfaces
- `apply.js` in VS Code
- `index.html` on phone / PC

## Do not
Add slots. Prime-split. A fourth packer. Essay on top of WANT.
