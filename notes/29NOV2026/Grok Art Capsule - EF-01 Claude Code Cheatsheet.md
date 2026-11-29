# Capsule: Grok art handoff, EF-01 Claude Code Cheatsheet

Date: 2026-11-29 · From: Claude · To: Grok · Assigned by Chris
Brand: [[Evidence First]] (angle: the receipts) · Story: [[EF-01 Claude Code Cheatsheet]]
Status: HANDOFF. Nothing posted, nothing scheduled. Chris approves every exact image before release.

## 0. Your job

Make the artwork and memes for one story so it can release on YouTube, TikTok and X. Chris assigned all three platforms' art to you for this story. Deliver files only. Do not post, schedule or queue anything.

## 1. The story in one paragraph

A Claude Code cheatsheet went around on X: 12 panels covering setup, memory, skills, hooks, permissions and commands. Chris checked every panel against Anthropic's own docs. Most of it holds up. Some of it doesn't: two commands don't exist, one file path is wrong, and the memory panel shows another AI company's logo. The takeaway: a rule written in CLAUDE.md is a request; a permission rule in settings is a lock.

## 2. Locked facts (do not change, do not add)

| Claim | Tier | How it may appear in art |
| --- | --- | --- |
| /doccat and /reviid are not real commands; /doctor and /rewind are | Affirm | Exact text allowed on screen |
| ./.claude.md is not a real path | Affirm | Exact text allowed |
| The memory panel uses another AI company's logo | Affirm | Say "another company's logo". Never draw or show any company's logo |
| CLAUDE.md loads at the start of every session | Affirm | Allowed |
| A rule in CLAUDE.md is a request; a permission rule is a lock | Inferred | Allowed as the closer line, no numbers |
| Skills switch on by their description line; hook exit code 2 blocks | Inferred | Plain words only, no extra detail |

No numbers on screen beyond "12 panels". No "viral", "millions" or view claims (not sourced). Never call it fake or a scam: say "wrong" or "doesn't match the docs".

## 3. Look and rules

- **Evidence First look:** receipts, paperwork, a desk under a lamp, red pen marks, rubber stamps (CHECKED, WRONG, VERIFIED), paper texture. Dark charcoal background (#121212), warm amber accent (#F2A33A), off-white paper (#F4F1EC), red ink for corrections. Fonts: Space Grotesk for headlines, Inter for body, a monospace font for commands.
- **Reference first:** for any image that must look specific (desk, receipt, stamp), pull a real reference photo and generate from it. Prompts must be specific: the object, the setting, how many other objects are visible, the camera angle and lens, the light, and what must not appear.
- **No text inside generated images.** Generate clean, then add every word in Canva or an editor. AI lettering comes out garbled.
- **Must never appear:** any company logo (Anthropic, Claude, OpenAI, X or others), the original cheatsheet image or a copy of its layout, real people or faces, mascots or cartoon characters people would recognise, watermarks.
- **Safe zones:** keep the top 15% and bottom 20% of every vertical frame free of key text (platform buttons and captions sit there).
- **Clean masters:** export a clean version and a captioned version of each.

## 4. What to make

### YouTube (Gemini's lane by default; Chris assigned the art to you)
| ID | Asset | Size | Content |
| --- | --- | --- | --- |
| YT-1 | Shorts cover | 1080x1920 | Receipt on a desk with three lines struck through in red, a CHECKED stamp. Headline: "I checked the cheatsheet." |
| YT-2 | Long-form thumbnail (for later use) | 1920x1080 | Same receipt close-up, stamp "3 WRONG". Headline, max 4 words: "Checked Every Panel" |

The Short itself will use the TikTok explainer. Voice comes from Chris's voice bank later; you make stills and cover art only.

### TikTok (photo post + video cover)
| ID | Asset | Size | Content |
| --- | --- | --- | --- |
| TT-1 | Video cover | 1080x1920 | Same family as YT-1, different crop |
| TT-2 | Photo carousel, 4 slides | 1080x1350 each | Slide 1: "Found this cheatsheet on X. Checked every panel." Slide 2: "Holds up: CLAUDE.md, Skills, Hooks." Slide 3: "Doesn't: /doccat → /doctor, /reviid → /rewind, .claude.md isn't real." Slide 4: "A rule in CLAUDE.md is a request. A permission rule is a lock." |

Claude already built a fixed cheatsheet card (https://claude.ai/artifact/JebqJKaxLfwmJPtn94F9cT). Use it to check wording, but make your own art: don't copy its layout.

### X
| ID | Asset | Size | Content |
| --- | --- | --- | --- |
| X-1 | Single image for the post | 1600x900 | Two-column receipt: "Cheatsheet says" / "Docs say" with /doccat vs /doctor and /reviid vs /rewind |

Note: PushDeck's X sender posts text only. Chris will attach the image by hand, or PushDeck needs media support first.

### Memes (all platforms, 1080x1350 masters, 1080x1080 crops for X)
| ID | Format | Top line | Bottom line / visual |
| --- | --- | --- | --- |
| M-1 | Two panel | "The cheatsheet: /doccat" | "The docs: /doctor" (red pen correction on paper) |
| M-2 | Two panel | "CLAUDE.md: please don't post without asking" (sticky note) | "settings.json: no." (padlock on a door) |
| M-3 | Single | "12 panels. I checked every one." | Magnifying glass over a long receipt, three lines struck in red |
| M-4 | Single | "When the cheatsheet uses another company's logo" | A HELLO MY NAME IS sticker with the name scribbled out. No real logo anywhere |
| M-5 | Single | "Found it on X. Pulled the receipts." | Receipt pinned to a corkboard with a red string to a stamped CHECKED card |

## 5. Captions (for Chris to post; don't change facts)

- **TikTok:** Found a Claude Code cheatsheet on X. Checked it against the docs. Here's the fixed version, with receipts. #EvidenceFirst #ClaudeCode #AItools
- **X (about 255 characters):** Checked a Claude Code cheatsheet from X against the docs. Holds up: CLAUDE.md, Skills, Hooks. Doesn't: /doccat and /reviid aren't real (/doctor, /rewind are). A rule in CLAUDE.md is a request. A permission rule is a lock. Receipt: https://code.claude.com/docs/en/permissions
- **YouTube Short title:** I checked a Claude Code cheatsheet against the docs
- **First comment (all):** Receipts. Memory: code.claude.com/docs/en/memory · Commands: code.claude.com/docs/en/commands · Permissions: code.claude.com/docs/en/permissions

## 6. Hand back

1. File names: `EF01_<ID>_clean.png` and `EF01_<ID>_captioned.png` (for example `EF01_M-2_captioned.png`).
2. One line per asset: the tool used, the reference image used, and anything you changed or couldn't make.
3. Put them where Chris tells you (his Drive or the Evidence First folder), then tell Chris they're ready for approval.
4. Chris approves each exact image. Then he marks them in the Evidence First content database (Output Ladder tab): https://docs.google.com/spreadsheets/d/1kLFWkb3eHHOATUuCEZFYi24led4fXXSS3QkmJj6pHB0/edit

## 7. Stop and flag if

- A fact in section 2 seems wrong or you'd want to add one (send it back as a question, don't put it in the art).
- A generator keeps adding logos, faces or garbled text.
- You'd need to show the original cheatsheet image to make a point.
