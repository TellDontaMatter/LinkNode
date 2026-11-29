# Specification sheet — Guide Pack

WANT: take a file, apply a preloaded styleguide, build and keep templates, emit blueprint + specification sheet + spec from WANT.

## Inputs
| Name | Where |
|---|---|
| WANT | want.txt, --want, --want-file, or HTML box |
| FILE | --file or file picker / paste |
| GUIDE | styleguide.md or --guide |
| TEMPLATES | templates/blueprint.md, spec-sheet.md, spec.md |

## Outputs
| File | Role |
|---|---|
| out/spec.txt | spec |
| out/spec-sheet.md | specification sheet |
| out/blueprint.md | blueprint |
| out/prompt.txt | single paste for a model |

## Rules
- Stated lines only.
- Missing slots do not exist.
- Templates are created once, then owned by you.
- Phone and PC.
- No number check.

## Commands
```
node apply.js --file path/to/file --want-file want.txt
node apply.js --file path/to/file --want "your sentence"
```
