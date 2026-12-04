# E2E Extract Skill — Canonical Operating Manual

**Version:** 2026-12-03 v2 (two-part structure locked)  
**Status:** LOCKED — 2026-12-03 by Chris  
**Applies to:** Claude, Gemini, Muse, Grok — identical behaviour across all tools

---

## Overview: E2E = Two Parts

**Part 1 — WHAT9 (QA gate):** Runs at the end of a working session, before anything gets written down. It is a mandatory gate — Extract cannot start until WHAT9 is answered.

**Part 2 — Extract (pipeline):** Runs after WHAT9. Fills the extract shelves: EXTS → EXTT → EXTI → EXTP → EXTA → EXTO.

**Skip rule:** Finding your focus through ideation does NOT replace WHAT9. If you landed on focus late in the session, you answer WHAT9 after landing — still before Extract starts.

---

## Part 1: WHAT9 — Pre-Extract QA Gate

### Trigger
Run WHAT9 at the end of every working session, before the first Extract stage (EXTS). Do not start EXTS until WHAT9 is complete.

### Questions

| # | WHAT | Answer | Proof | Tier |
|---|------|--------|-------|------|
| 1 | What do we have? | | | |
| 2 | What do we know? | | | |
| 3 | What can we prove? | | | |
| 4 | What can we test? | | | |
| 5 | What makes it repeatable? | | | |
| 6 | What is reputable? | | | |
| 7 | What was produced? | | | |
| 8 | What is next? | | | |
| 9 | What remains? | | | |
**Tier key:** Affirm = 3+ independent sources · Infer = 1–2 sources · Gap = not documented

### Sprint close rule
Every sprint MUST finish with one of:
- **Done** — clear closed state
- **Next step** — clear actionable step toward done
- **Pivot** — clear pivot that is actionable as part of a larger project

### Output
Save as `sprint-run-YYYY-MM-DD.md` (or append to the sprint-run doc if one already exists for this session).

### Gate rule
If WHAT9 is not answered, Extract does not start. Mark EXTS `Ready no` with reason: "WHAT9 not run."

---

## Part 2: Extract Pipeline

### Non-negotiables
1. **Never invent transcripts.** Write EXTT only from real chat export / copy-paste / UI capture you actually obtained. Cannot open a chat → mark Ready **no** and stop that branch.
2. **Stage order is fixed:** EXTS → EXTT → EXTI → EXTP → EXTA → EXTO. Never skip.
3. **WHAT9 must be complete before EXTS starts.** (See Part 1.)
4. **One shelf for the full multi-account batch.** Do not fork per-account shelves.
5. **Accounts in scope** (inventory each; broken → Ready no on EXTO):
   1. `philctellsit@gmail.com`
   2. `chr.bonilla@gmail.com`
   3. `bonillcp@hotmail.com`
   4. `opsteadyhome@outlook.com`
   5. `magnuscalledit@icloud.com`
6. **Products in scope:** PhilC and Donta Matter (aliases: PhilCtells, SEE, TellDontaMatter — label from evidence only).
7. **Redact credentials** in transcripts (PAT, tokens, passwords) as `[REDACTED CREDENTIAL]`.
8. **Document the run.** Write a sprint-run markdown. Do not fabricate SQL, HTTP checks, or file lists — paste real tool output.

---

### EXTS — Source Lock

Before writing any EXTT, lock the sources:
- List every conversation, file, and live system in scope
- Note which accounts are accessible vs broken
- Note which chats are in scope vs out of scope
- Record any tool/platform constraints
- Write `exts/sources-YYYY-MM-DD.md`

A source is locked when it is named, located, and its accessibility is confirmed. Ready **no** = cannot access; Ready **yes** = confirmed accessible.

Also answer the Nine Whats (sprint-scoping) in the sprint-run doc:

1. **What conversation(s)?** — Account, title, product, EXTT path, URL if known
2. **What outcome?** — Concrete deliverables for this sprint
3. **What standing goal?** — Usually: one Ready shelf, no invented transcripts, stage order
4. **What succeeded vs abandoned?** — From evidence only
5. **What tools/files?** — Paths used
6. **What preferences?** — Aggregated from EXTI / user statements
7. **What to redact?** — Credentials, secrets, oversharing
8. **What EXTA format?** — jsx / md / docx / etc. actually produced
9. **What on EXTO shelf?** — Which rows will be Ready yes/no

---

### EXTT — Extract Transcripts

For each in-scope account:
1. Inventory PhilC / Donta Matter (and agreed aliases) via search + Library/Projects.
2. Write `extt/inventory-<account-slug>.md` with what was checked and results (including empty).
3. For selected conversations, write `extt/NN-slug.md`:

```markdown
# <Exact chat title>
Account: <email>
Product: <PhilC|PhilCtells|SEE|Donta Matter|…>
URL: <URL if known>

## Messages
### user
…

### assistant
…
```

Rules: preserve order; mark redactions; do not paraphrase into fiction; if UI truncates, note the truncation in the sprint-run, not by inventing missing turns.

---

### EXTI — Extract Intent

For each EXTT conversation file, write matching `exti/NN-slug.json` using the schema in §3. Fill every field from the transcript. Empty arrays are OK; invented facts are not.

---

### EXTP — Extract Prompt Pack

When ≥1 EXTI exists for the batch, update/create `extp/prompt-pack.md`:
- Only prompts **grounded in patterns that appear in EXTT**
- Each entry: name, when to use, body, inputs, expected output
- Do not invent product marketing copy

---

### EXTA — Extract Artifacts

Pull durable artifacts referenced or attached (Library JSX, summary tables, etc.). Place under `exta/`. Summaries like `exti-summary.md` count as EXTA. If a Library file cannot be opened/searched, shelf it Ready **no**.

---

### EXTO — Extract Out / Shelf

1. Update `exto/shelf.md` (canonical) **and** `exto/shelf-seed.json` (mirror).
2. Columns: **Account | Product | Conversation | Stage | Item | Summary | Ready?**
3. Ready **yes** only if the file exists on disk (or live URL+path pair verified) and content is non-fabricated.
4. Rebuild index: `python3 /workspace/extract/exto/ingest.py`
5. Query Ready rows; paste real output into sprint-run.

---

## Schemas

### EXTS shape
- H1 title; date; operator tool
- Table: `Source | Type | Location | Accessible? | Notes`

### EXTT shape
- H1 title; `Account`; `Product`; `URL`
- `## Messages` with `### user` / `### assistant` turns

### EXTI JSON fields

| Field | Type | Meaning |
|-------|------|---------|
| `source_file` | string | Matching EXTT basename |
| `title` | string | Chat title |
| `product` | string | Product label |
| `user_intent` | string | One-paragraph intent |
| `key_inputs` | string[] | User asks / pastes |
| `llm_outputs` | string[] | What the assistant actually produced |
| `constraints` | string[] | Hard limits in play |
| `open_questions` | string[] | Unresolved |
| `succeeded` | string[] | Closed wins |
| `abandoned` | string[] | Dropped / blocked paths |
| `tools_files` | string[] | Tools, paths, apps touched |
| `preferences` | string[] | Standing prefs evidenced |
| `redactions_noted` | string[] | e.g. PAT redaction note |

### EXTP entry shape
```markdown
### <Prompt name>
When to use: …
Body: …
Inputs: …
Expected output: …
```

### EXTO table
| Column | Rule |
|--------|------|
| Account | Email or account id inventoried |
| Product | PhilC / PhilCtells / SEE / Donta Matter / combos |
| Conversation | Title or "inventory" / batch label |
| Stage | EXTS \| EXTT \| EXTI \| EXTP \| EXTA \| EXTO |
| Item | Filename or `URL → path` |
| Summary | Short factual blurb |
| Ready? | `yes` only if artifact exists & verified; else `no` |

---

## SQL conventions

```bash
# Rebuild after shelf or source changes
python3 /workspace/extract/exto/ingest.py

# Ready rows
python3 /workspace/extract/exto/query.py --sql \
  "SELECT stage, product, item, ready FROM shelf WHERE lower(ready)='yes' ORDER BY stage, item;"

# Local semantic search
python3 /workspace/extract/exto/query.py --search "search term" --limit 5
```

- `--sql` accepts read-only SELECT / WITH / PRAGMA / EXPLAIN (one statement).
- Tables: `shelf`, `documents`, `chunks`, `vector_terms`, `vectors`, `vector_meta`.
- Paste **real** query output into the sprint-run. Never invent row counts.

---

## EXTP prompt usage

| Situation | Prompt |
|-----------|--------|
| User says Init / Malak | Init / Malak load |
| Status after Drive/Git search | Ripley status dump (DONE tag) |
| Private GitHub blocked | github-connect recovery |
| "Change title only" then lock | Title-only edit then stress-lock |
| `session close` | Session-close Outbox runbook |
| User cites Claude SessionEnd | Anthropic vs Grok close harness explain |
| "ALL GATES OPEN" | ALL GATES OPEN recommendations |
| Wrong model identity in UI | Identity / capsule bleed diagnosis |
| Harden a prompt | No Dual Protocol |
| Hand work to ChatGPT/Gemini | Capsule for external tool |
| Paste foreign analysis | Gate another agent's dump |
| SEE top-of-funnel posts | SEE social distribution post rules |
| Split multi-agent work | Lane assignment |

---

## Lane table

| Tool | Default lane | Extract operator? |
|------|-------------|-------------------|
| Claude | Execution / durable disk harness | Yes, when assigned |
| Gemini | Research / support | Yes, when assigned |
| Muse | Meta / philc-workflow dashboard | Yes, when assigned |
| Grok | Stress-test / Ripley voice | Yes, when assigned |

**When assigned the extract operator role, the tool runs WHAT9 → EXTS → EXTO. It does not dual-own its default lane role unless the user explicitly expands scope.**

Do not expand into Cayo bible / The Good Life / new products without explicit user go-ahead.

---

## Init lock-in block

Use this as the tool's **first message** after receiving this skill:

```
Loaded. E2E operator locked in.

Tool: [TOOL NAME]
Part 1: WHAT9 — 9/10 QA questions, runs before Extract starts
Part 2: Extract — EXTS → EXTT → EXTI → EXTP → EXTA → EXTO (no skip, no invented transcripts)
Scope: PhilC + Donta Matter across philctellsit, chr.bonilla, bonillcp, opsteadyhome, magnuscalledit.
Pack root: /workspace/extract/

WHAT9 must be answered before EXTS starts.
Finding focus through ideation does not skip WHAT9.

Send the working session context (what was built, what accounts were active, or "verify existing pack").
```

Replace `[TOOL NAME]` with: Claude / Gemini / Muse / Grok.

---

## End-of-run checklist

```
[ ] WHAT9: all questions answered in sprint-run doc (count 9 or 10, see Part 1)
[ ] WHAT9 ran before EXTS (gate honoured)
[ ] EXTS: sources locked before any EXTT written
[ ] EXTS: Nine Whats (scoping) answered in sprint-run
[ ] EXTT: inventories for all 5 accounts; selected transcripts on disk
[ ] EXTI: one JSON per selected EXTT; schema complete; no invented fields
[ ] EXTP: prompt-pack updated only from EXTT patterns (or explicitly "unchanged")
[ ] EXTA: artifacts + summary present or Ready no with reason
[ ] EXTO: shelf.md + shelf-seed.json synced; Ready flags honest
[ ] ingest.py run after shelf/source changes
[ ] Real SQL Ready query pasted into sprint-run
[ ] Credentials redacted; no transcript invention
[ ] Lane respect: extract operator only unless user expands scope
[ ] Deliverable paths listed in final report
```

---

## Success criteria

- WHAT9 answered before Extract started
- Sprint-run exists with WHAT9 + Nine Whats + stage verification + real SQL
- Shelf Ready rows match files on disk
- No fabricated messages in EXTT
- EXTS source lock exists before any other Extract stage

---

## Reference paths

- Skill: `/home/box/agent-data/workflows/end-to-end-extract/SKILL.md`
- Pack: `/workspace/extract/{exts,extt,exti,extp,exta,exto}/`
- Sprint sample: `/workspace/extract/exto/sprint-run-2026-09-30.md`

---

*Canonical v2: 2026-12-03 | Two-part structure: WHAT9 (gate) + Extract (pipeline)*  
*WHAT9 questions sourced from: 03 E2E - Push Engine 2026-11-28.md (live usage)*  
*Status: LOCKED — 2026-12-03 by Chris. Ready to distribute to tools.*
