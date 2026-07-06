# RB Interlinker — a Claude Skill for blog.ritchiebros.com copywriters

A Claude Skill that helps copywriters insert high-quality internal links into draft blog posts for **blog.ritchiebros.com** before publishing. It encodes the exact rules used by the production retroactive interlinking pipeline so drafts ship with the same link quality the existing 381-post corpus is being upgraded to.

## What it does

Given a draft article (Markdown, HTML, or plain text), the skill:

1. **Classifies** the article type — event recap, how-to / startup guide, buying / spec guide, market report, or other.
2. **Picks** internal links from a bundled 467-entry catalog (381 blog posts + 29 rbauction.com brand pages + 57 `/cp/` category pages, with 31 priority-flagged posts).
3. **Applies** the production picker's rules:
   - Keyword-rich anchor text (no "click here" or bare brand mentions).
   - Verbatim anchor text (matches the draft body character-for-character).
   - Topically tight fit only (loose picks are dropped).
   - Section-affinity (financing links live in the cost section, inventory links live in the spec section, etc.).
   - Article-type recipes (event recaps get an *upcoming auction* slot; how-to guides get a mandatory mid-article CTA).
   - Mid-article "next step" CTA — at least one forward-motion anchor before the last 25% of the body.
4. **Validates** picks against a deterministic checklist (verbatim, forbidden-anchor list, no self-links, no duplicates, CTA position).
5. **Returns** picks with target URL, pool, slot, section, and rationale — plus a SUMMARY block flagging anything the copywriter should know about.

The skill is **read-only by design**. It proposes links; the copywriter pastes the final draft into WordPress themselves.

## Install

### As a Claude.ai workspace skill

1. Zip the contents of this repo (`SKILL.md`, `data/`, `reference/`, `examples/`) into `rb-interlinker.zip`.
2. In your Claude.ai workspace settings, upload the zip as a new skill.
3. Distribute the skill to the copywriting team in your workspace.

### As a Claude Code skill (for engineering-authored posts)

1. Clone this repo: `git clone https://github.com/<owner>/rb-interlinker-skill.git`
2. Symlink or copy it into your Claude Code skills directory: `~/.claude/skills/rb-interlinker/`
3. Use it in any Claude Code session via the skill picker.

## Usage

In a Claude conversation with the skill loaded, paste your draft and ask:

> Here's my draft for the Q2 Edmonton sale recap. Interlink it.

The skill will:
1. Classify the article (in this example: `event_recap`).
2. Load the catalog and rules.
3. Return picks like:

```
[anchor: "upcoming auctions in Edmonton"]
→ target: https://www.rbauction.com/heavy-equipment-auctions/nisku-ab-2026150
→ pool: category
→ priority: no
→ slot: upcoming-auction-same-city
→ section: "What's next"
→ rationale: Event page is the next scheduled Nisku/Edmonton auction; matches the recap's region exactly.

[anchor: "how to sell heavy equipment"]
→ target: https://www.rbauction.com/selling
→ pool: brand
→ priority: no
→ slot: how-to-sell-guide-same-city
→ section: "How sellers benefited"
→ rationale: Anchor directly names the topic of the /selling hub.

...

SUMMARY
Article type: event_recap
Picks accepted: 5
Slots filled: upcoming-auction-same-city, market-trends-report, buyer-registration-funnel, how-to-sell-guide-same-city, category-pages-for-highlighted-equipment
Slots unfilled: auction-history-calendar (no clear catalog match)
Mid-article CTA position check: pass
Flags: none
```

You then review each pick, accept/edit/reject, and paste the final draft into WordPress.

## What's bundled

- `SKILL.md` — the skill's instructions for Claude.
- `data/catalog.json` — 467 candidate target URLs (snapshot from 2026-05-12).
- `data/section-affinity.json` — heading-pattern → preferred pool map (7 rules).
- `data/article-type-recipes.json` — per-type link-slot recipes (4 types).
- `reference/anchor-rules.md` — the 8 hard rules + tight-vs-loose taxonomy.
- `reference/article-type-classifier.md` — how to detect article type.
- `examples/` — before/after worked examples for Event Recap and How-to drafts.

## Catalog refresh

The bundled catalog is a static snapshot. In production it's regenerated on a weekly cron by the parent interlinking pipeline. To refresh the catalog for this skill:

1. Run the production pipeline's catalog builders (`src/fetch-posts.js` + `src/build-rb-catalog.js` in the parent repo).
2. Run the catalog merge script (see parent repo's `scripts/`).
3. Drop the resulting `catalog.json` into this repo's `data/` directory and commit.

Phase 1.5 of the parent project will expand the catalog from 467 to ~2,215 entries by ingesting `https://www.rbauction.com/sitemaps/search` (1,653 fine-grained `/cp/` pages + 152 per-event `/heavy-equipment-auctions/` pages). Once that ships, this skill should be re-bundled with the expanded catalog.

## Source of truth

The rules encoded in this skill mirror the production picker (`build-unified-map.js`) and its deterministic validator. If the rules change in the production pipeline, this skill should be updated to match — divergence between the retroactive pipeline and the pre-publish skill is a bug.

## License

MIT — see `LICENSE`.

## Acknowledgements

Built from the rules and catalog of the blog.ritchiebros.com internal interlinking pipeline (2026-05). See the parent PRD for the full system design.
