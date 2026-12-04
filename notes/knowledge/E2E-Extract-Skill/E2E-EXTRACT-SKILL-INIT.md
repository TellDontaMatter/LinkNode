# E2E Extract Skill — Tool Init Block

**Canonical source:** `C:\Users\New User\Desktop\.OneForall\E2E-EXTRACT-SKILL-CANONICAL.md`  
**Locked:** 2026-12-03 by Chris  
**Use this file to load the E2E skill into any tool. Each tool may execute differently — the required outputs are what must match.**

---

## What this skill is

E2E = two parts that always run in order:

**Part 1 — WHAT9** — 9 accountability questions answered at the END of a working session, BEFORE anything gets extracted. This is a gate. If WHAT9 is not answered, Extract does not start.

**Part 2 — Extract** — a 6-stage pipeline that fills the extract shelves: EXTS → EXTT → EXTI → EXTP → EXTA → EXTO.

Finding your focus through ideation does NOT replace WHAT9. Answer WHAT9 after landing — still before Extract starts.

---

## Part 1: WHAT9 — 9 questions (locked)

Answer all 9 before Extract starts. Save answers in the sprint-run doc.

1. What do we have?
2. What do we know?
3. What can we prove?
4. What can we test?
5. What makes it repeatable?
6. What is reputable?
7. What was produced?
8. What is next?
9. What remains?

**Tier each answer:** Affirm (3+ independent sources) · Infer (1–2 sources) · Gap (not documented)

**Sprint close rule:** Every sprint must end with a clear done state, a clear next step toward done, or a clear pivot that is actionable as part of a larger project.

**Gate rule:** If WHAT9 is not complete → mark EXTS `Ready no`, reason: "WHAT9 not run." Do not proceed.

---

## Part 2: Extract pipeline (locked stage order)

| Stage | Name | What it produces |
|-------|------|-----------------|
| EXTS | Source Lock | Named, located, confirmed sources; Nine Whats answered |
| EXTT | Transcripts | Real chat exports — never invented |
| EXTI | Intent | JSON intent pack per conversation |
| EXTP | Prompt Pack | Reusable prompts grounded in EXTT patterns |
| EXTA | Artifacts | Durable files, library items, summaries |
| EXTO | Shelf | Canonical shelf.md + shelf-seed.json; Ready flags honest |

**Never skip a stage. Never invent transcripts. Never fabricate SQL output or file lists.**

---

## Non-negotiables (identical across all tools)

1. WHAT9 answered before EXTS starts
2. Stage order fixed: EXTS → EXTT → EXTI → EXTP → EXTA → EXTO
3. No invented transcripts — cannot access a chat → mark Ready no, stop that branch
4. One shelf for the full multi-account batch
5. Accounts in scope: philctellsit@gmail.com · chr.bonilla@gmail.com · bonillcp@hotmail.com · opsteadyhome@outlook.com · magnuscalledit@icloud.com
6. Products in scope: PhilC and Donta Matter (label from evidence only)
7. Redact credentials as `[REDACTED CREDENTIAL]`
8. Document the run — write a sprint-run markdown, paste real tool output only

---

## How to confirm load

Reply with:

```
Loaded. E2E operator locked in.

Tool: [your tool name]
Part 1: WHAT9 — 9 questions, runs before Extract starts
Part 2: Extract — EXTS → EXTT → EXTI → EXTP → EXTA → EXTO (no skip, no invented transcripts)
Scope: PhilC + Donta Matter across 5 accounts.

Send the working session context or say "verify existing pack."
```

---

## Adaptability note

Each tool may approach execution differently — different search methods, different file handling, different response style. That is expected and acceptable. What must be identical across all tools:

- WHAT9 runs before Extract, every time
- The 9 questions, answered and tiered
- Stage order never changes
- No invented content enters any stage
- Sprint-run doc written with real output
- Shelf Ready flags reflect actual file state

**When in doubt, check the canonical:** `C:\Users\New User\Desktop\.OneForall\E2E-EXTRACT-SKILL-CANONICAL.md`

---

*Init block v1 · 2026-12-03 · Derived from canonical locked by Chris*
