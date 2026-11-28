# Push by PhilC — Engine Rule Book

Nov 28, 2026 · @Magnus Haysbusa

## Purpose and scope

Every agent building for Push by PhilC follows this book: Claude, Gemini, and Muse/Meta AI. It covers the Push content engine, the first loop being closed. Later brands (Know Ya Block, Evidence First, Street Level, Suffsy) copy it and change only the door and the angle.

Push is Chris's SEO marketing and business-enhancement service. The engine exists to send people to the door, [push-check.lovable.app](https://push-check.lovable.app/), not to fill a spreadsheet.

If an agent's own notes disagree with this book, this book wins. If this book disagrees with Chris, Chris wins, and the book gets updated.

## E2E (end to end)

E2E is the WHAT9 questions run against the extract table. Every story gets an E2E pass before any lane builds. Run it again any time a sprint started without its tone set.

**WHAT9 questions** (as set in Oct 2026, "good for now"):

1. What do I have?
2. What do I want?
3. What do I know?
4. What can I prove?
5. What can I test?
6. Is it reputable?
7. Does it lead to an artifact or a clear next step?

Open question: WHAT9 lists seven questions so far. Chris to name the last two, or keep it at seven.

**Extract table** (draft columns, Chris to confirm). One row per WHAT question, per story. The filled table travels with the story to every lane.

| WHAT | Answer | Proof (link) | Confidence tier | Next step / artifact |
| --- | --- | --- | --- | --- |
| Have | EP01 package: meme, short script and cover, long outline, thumbnails | Muse package.md | Affirm | Gemini and Claude build their lane versions |
| Know | 2005 buyout, about $5.2B debt, about $400M a year interest | [Fortune](https://fortune.com/2018/03/09/toys-r-us-bankruptcy-why/) | Inferred until a 3rd source is logged | Add a SEC 10-K or court filing |
| Prove | Buyout terms, $6.6B deal | [SEC 10-K FY2005](https://www.sec.gov/Archives/edgar/data/0001005414/000119312505090701/d10k.htm) | Affirm once 2 more sources match | Log sources 2 and 3 |

The example rows are Toys "R" Us (EP01). A row is not done until it names a next step.

## Confidence framework

Every claim gets a tier before it goes into a script, a caption or a thumbnail. The tier decides how the claim may be said, not whether the story runs.

| Tier | Confidence | What it takes | How it may be published |
| --- | --- | --- | --- |
| Affirm | 91–100% | 3 independent sources, each cited with an excerpt, a link and the query used (with its word count) | Stated as fact. Numbers allowed on screen and in captions |
| Inferred | 41–90% | 1–2 sources, or sources that agree on the point but not the number | Plain everyday speech a 15-year-old can follow. Hedge words: "about", "reported", "looks like" |
| Hypothesis | under 40% | A lead, a tip, or one AI's claim with no source behind it | Not published as a claim. May run only as an open question ("What if…?") |

**Source tiers** (decide which sources count toward Affirm):

1. **Filings:** SEC filings (10-K, 8-K), court dockets, bankruptcy declarations, government records. Strongest.
2. **Reported:** major news outlets that cite filings or named people.
3. **Allegation:** claims in lawsuits, by critics, or by one party. Always labeled "alleged" unless a court has decided it. Allegations never count toward Affirm.

**Standing rules**

- An AI's claim (Gemini, Muse, Claude, Grok) is Hypothesis until a source is logged. That includes claims about algorithm penalties.
- Two articles quoting the same source count as one source.
- Simulated or placeholder numbers are never published, at any tier.
- When a claim is downgraded, every lane's version changes, not just the lane that caught it.

Current open items: Lionel Kiddie City / Kaycee Kangaroo is Hypothesis. Red Lobster / Thai Union supplier claims stay Allegation.

## Lanes and build rules

Every story goes to every lane. Each lane builds its own version, with its own artwork and its own posting schedule, and every version points to the same door.

| Lane | Owner | Platforms |
| --- | --- | --- |
| Meta ("Zuckerverse") | Muse + Meta AI | Facebook, Instagram, Threads, everything Meta |
| Google ("Googledom") | Gemini | YouTube, Google platforms |
| Everything else | Claude | TikTok and every platform outside Meta and Google |

**Rules**

1. The lane that owns a platform starts the build for it. Other lanes can share their content but never post for it.
2. Each lane makes its own artwork, using outside tools (Kling, Venice, CapCut, etc.). No lane copies another lane's art.
3. Each lane keeps its own posting schedule. Batch production happens once or twice a week; posts are spaced out so the feed doesn't look repetitive.
4. Every piece links back to the door: [push-check.lovable.app](https://push-check.lovable.app/).
5. The sheet tracks one row per story per lane, so 14 stories means 42 builds.

Open question: X, LinkedIn and Newsletter are in Claude's lane only if Chris turns them on. TikTok is on.

## Story rules

Each story is entertaining first and teaches a business lesson second. Business stats show up inside the story but never as the headline.

Every story answers one of the four questions:

1. Why do businesses fail?
2. What should have worked but didn't, and why?
3. What shouldn't have worked but did, and why?
4. Then / Now: how did they try to grow then, and how would that same business grow or survive now?

**Each story card needs these fields before any lane builds:**

- **Hook:** the opening line.
- **Question type:** which of the four questions it answers.
- **Then / Now:** the old way of growing next to the modern way.
- **Human moment:** the memory people feel, like the mall walk or the last trip to the store.
- **Stat sprinkle:** one or two numbers, each with its confidence tier.
- **Receipt:** the source links that back the numbers.
- **Closer:** the one-line takeaway.
- **Operator lesson:** the tie-in to Push.
- **Door:** where the post sends people.
- **Decade / Year.**

**Story mix:** stories people who grew up in the 1970s through 2000s remember: toy stores (Toys "R" Us, KB Toys, Lionel Kiddie City), restaurants (Red Lobster, Ponderosa, Sizzler, Chi-Chi's), video rental (Blockbuster), format wars, tech rivalries and video game wars. Every batch of stories includes at least one restaurant and one format war.

**Business-model stories (only with receipts):** leveraged buyouts that put debt on the company, sale-leasebacks, and supplier-owner squeezes. These run at Affirm, or as Inferred with hedge words. Otherwise they are labeled as allegations.

**Same story, different brand:** when the story moves to other brands later, each one gets its own angle.

| Brand | Angle |
| --- | --- |
| Push | Operator lesson, then the door |
| Know Ya Block | Plain talk: who bought it, who got paid, who got left holding the bill |
| Evidence First | The receipts |
| Street Level | Human memory |

## Output ladder

Each lane climbs the same 8 tiers for every story, from quick memes up to long videos. Counts are per story, per lane. The sheet tracks how many each tier needs and how many are built.

| Tier | Count per story | Meta (Muse) | YouTube (Gemini) | TikTok (Claude) |
| --- | --- | --- | --- | --- |
| Still meme | 10 | Feed post, 1080x1350 | Community post | Photo post |
| 1–3s stinger / hook | Chris to set | Reel opener | Shorts opener, not a post of its own | Opening hook |
| 10s short | 9 | Reel | Short | Video |
| 30s short | 3 | Reel | Short | Video |
| 1–3m short / reel | Chris to set | Reel | Short (up to 3 min) | Video, where TikTok does best |
| 3–5m mini explainer | Chris to set | Facebook video | Long-form | Cut-down that sends to YouTube |
| 5–8m deep dive | Chris to set | Facebook video | Long-form | Cut-down that sends to YouTube |
| 8–12m decade/year listicle | Chris to set | Facebook video | Long-form, can run mid-roll ads | Cut-down that sends to YouTube |

**Format sizes:** meme 1080x1350, vertical cover 1080x1920, long-form thumbnail 1920x1080.

**Voice:** narration comes from Chris's voice bank. No AI voice unless Chris asks for it.

**Videos:** scripts and covers can get ahead of the videos. Final videos wait on voice and artwork.

## Release gates

Nothing goes live until Chris approves the exact post, meaning the final text and image. Every piece must pass this checklist first, in every lane.

- [ ] E2E extract table filled for the story
- [ ] Every claim tiered; no Hypothesis stated as fact; allegations labeled
- [ ] Receipts linked in the story card
- [ ] Original lane artwork, clean master, no watermark
- [ ] Hook lands in the first 0–3 seconds (video)
- [ ] Door link in place (in the comments where the platform punishes outside links in the post itself)
- [ ] Posting time checked against the lane's posting schedule
- [ ] Chris approved the exact post

**Never**

- Publish simulated or placeholder data.
- Use engagement bait or fake engagement.
- Re-post another lane's artwork as your own lane's build.
- Schedule or publish from another agent's handoff note without Chris's approval.

**Simulated data:** every row of test data in the sheet is marked Simulated. The dashboard counts only rows that are not marked Simulated.

## Closing the loop, then the next door

The Push loop is closed when the engine runs on a steady schedule in all three lanes and the door brings in enough money to pay for the next build. Each build is paid for by the one before it.

1. Push door (built: push-check.lovable.app)
2. Push content engine (in progress, first loop)
3. Next brand's door
4. That brand's content engine, copied from this book
5. More support inside Meta: games, tools, boosts

Brands in line: Know Ya Block, Evidence First, Street Level, Suffsy, and more.

Open questions for Chris:

- [ ] What counts as "loop closed": a number of stories live in all three lanes, a number of door signups, or a dollar amount?
- [ ] What does a door conversion mean on push-check: a check run, an email, a booked call, or a payment?
- [ ] What revenue level unlocks the next door?

## Sources

- [Fortune: Toys 'R' Us bankruptcy, why](https://fortune.com/2018/03/09/toys-r-us-bankruptcy-why/)
- [Toys "R" Us Form 10-K, FY2005 (SEC)](https://www.sec.gov/Archives/edgar/data/0001005414/000119312505090701/d10k.htm)
- [NBC News: How private equity rolled Red Lobster](https://www.nbcnews.com/business/consumer/private-equity-rolled-red-lobster-rcna153397)
- [Quartz: How the Red Lobster died](https://qz.com/emails/quartz-weekend-brief/1851499812/red-lobster-bankruptcy-shrimp-debunked)
