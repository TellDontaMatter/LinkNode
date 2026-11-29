# PushDeck

Repo: TellDontaMatter/PushDeck (public) · Found 2026-11-29

Chris's own posting tool: queue, approve and fire posts to X, YouTube, Facebook, Instagram and TikTok.

## How it works
- python pushdeck.py add <platform> "<text>" → pending
- approve <id> → approved; run → sends approved posts that are due
- The queue (queue.json) syncs to the repo, which is public, so queued posts are visible before they go out
- X sender is text only (no image)
- YouTube uploads private by default (relay.py)

## Related
- [[EF-01 Claude Code Cheatsheet]] (X post drafted for it)
- [[Engine Rule Book]]: X belongs to Grok's lane, YouTube to Gemini's
- [[Claude Code Cheatsheet - Fixed]]
