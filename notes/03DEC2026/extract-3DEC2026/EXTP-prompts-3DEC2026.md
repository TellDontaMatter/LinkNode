# EXTP — Prompt Pack (2026-12-03)

Reusable prompts extracted from this session's conversations.

---

## PROMPT-01: WHAT9 analysis — data-backed only

**Use when:** You have a set of gate questions (WHAT9 or similar) and want a structural audit of phrasing, consistency, and improvement opportunities. Data-backed outputs only.

```
Analyze these [N] questions:
[paste questions]

Deliver:
- Word count per question
- Sources queried (file paths or session)
- Structural findings (pronoun consistency, interrogative pattern, verb tense)
- What changed from prior version [if applicable]
- Improvements backed by data only — no speculative suggestions
```

---

## PROMPT-02: Pronoun / referent clarification

**Use when:** A question set uses mixed pronouns ("we", "it", "I") and you need to verify whether the variation is intentional or an error.

```
In this question set, clarify the referents:
[paste questions]

For each pronoun used: who or what does it refer to?
If mixed, is each variation intentional or inconsistent?
Do not suggest changes unless the referent is ambiguous.
```

---

## PROMPT-03: Single distribution file — any-tool format

**Use when:** You have a canonical skill doc and need a single paste-ready init block that any tool can use, without prescribing execution style.

```
Build a single tool init block from this canonical:
[paste or reference canonical]

Requirements:
- Covers: what the skill is, the gate questions, pipeline stages, non-negotiables, confirm-load response
- Descriptive enough that any tool can adapt execution
- Must-match outputs clearly stated
- Link back to canonical for full detail
- Do not prescribe how each tool executes — only what it must produce
```

---

## PROMPT-04: E2E full run trigger

**Use when:** A session is ending and needs a full E2E run — WHAT9 gate + complete Extract pipeline.

```
Run full E2E on this conversation.

Part 1: Answer all 9 WHAT9 questions from this session. Tier each answer (Affirm/Infer/Gap). Apply sprint close rule.
Part 2: Run EXTS → EXTT → EXTI → EXTP → EXTA → EXTO. No invented content. Save all files to [destination].

WHAT9 questions:
1. What do we have?
2. What do we know?
3. What can we prove?
4. What can we test?
5. What makes it repeatable?
6. What is reputable?
7. What was produced?
8. What is next?
9. What remains?
```

---

*Extracted: 2026-12-03 | Operator: Claude | Account: philctellsit@gmail.com*
