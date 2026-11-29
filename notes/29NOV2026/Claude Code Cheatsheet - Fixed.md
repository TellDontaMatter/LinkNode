# Claude Code Cheatsheet - Fixed

Date: 2026-11-29 · Source: a 12-panel "Claude Code Workflow Cheatsheet 2026" image found on X · Brand: [[Evidence First]]

Verdict: the structure is right, the details aren't. Most panels hold up; a few commands, paths and the logo are wrong. It reads as AI-generated, so learn from it, don't copy from it.

## What holds up
- [[CLAUDE.md]] loads at the start of every session. Keep it short; pull other files in with @path.
- Memory layers: ~/.claude/CLAUDE.md (all projects) → ./CLAUDE.md (this project) → subfolders. CLAUDE.local.md stays personal.
- Skills live in .claude/skills/<name>/SKILL.md. The description line decides when one switches on.
- Hooks: PreToolUse / PostToolUse. A hook exiting with code 2 blocks the action.
- Daily loop: Shift+Tab to plan → build → /compact → Esc Esc or /rewind → commit → new session per feature.

## What was wrong
- /doccat → really /doctor. /reviid → really /rewind.
- ./.claude.md isn't a real path; claude/ should be .claude/.
- Permission rules use Tool(specifier), e.g. Bash(git push:*), not colons.
- The logo on the memory panel belongs to another AI company.

## The lesson
A rule in CLAUDE.md is a request. A permission rule is a lock. "Nothing posts without my approval" belongs in .claude/settings.json as an "ask" rule, not only in prose.

## What I'm adopting
1. "ask" rules on git push and youtube_uploader.py in .claude/settings.json
2. @notes/CURRENT.md import so the live capsule loads every session (replaces pasting [[Starter Prompts]])
3. A CLAUDE.md for linknode-builder
4. E2E, WHAT9 and Five Gates as project skills ([[E2E]])

Skipping: auto-format/test hooks, team-sharing setup, extra subagents (the AI lanes already do this).

## Links
- Corrected cheatsheet + assessment doc: https://claude.ai/artifact/W2QAV8aXNpbXLAes1tyzVf
- Fixed cheatsheet card (1080x1350): https://claude.ai/artifact/JebqJKaxLfwmJPtn94F9cT
- Posted as [[EF-01 Claude Code Cheatsheet]]
- Related: [[LinkNode]], [[PushDeck]], [[Claude Takeover Capsule]]
- Receipts: https://code.claude.com/docs/en/permissions · https://code.claude.com/docs/en/memory · https://code.claude.com/docs/en/commands
