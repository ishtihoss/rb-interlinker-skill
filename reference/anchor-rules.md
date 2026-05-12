# Anchor Rules

These are the 8 hard rules enforced by the production picker. Violations are rejected by the deterministic validator — they are not suggestions.

## Hard rules

### 1. Keyword-rich anchors

Each anchor must describe what the destination is about. Use multi-word noun phrases naming equipment, services, locations, or topics.

**Good anchors:**
- "used farm tractors"
- "skid steer business"
- "Cat 306 mini excavator"
- "equipment financing"
- "site and regional auctions"
- "DOT axle weight limits"

**Forbidden anchors (always rejected):**
- Bare brand mentions: "Ritchie Bros.", "rbauction.com", "Ritchie Bros"
- Generic CTAs: "click here", "read more", "this page", "more", "here", "this"
- Single common words: "tractor", "auction", "buy"

If the body contains only generic phrases near the right concept, **skip that link** — do not invent a better anchor.

### 2. Verbatim anchor text

The anchor string must appear **exactly** in the source body — same case, same punctuation, same spacing. Copy it character-for-character. Anchors that don't match verbatim are rejected.

If you want to link "skid steer attachments" but the body says "skid-steer attachments" (with a hyphen), the verbatim anchor is "skid-steer attachments". Match what's in the text.

### 3. Topical closeness (tight fit only)

The destination must be tightly related to the reader's interest at the point of the anchor. Off-topic links hurt SEO even when surface keywords overlap.

Concrete failure modes to avoid:

- **Temporal collisions:** Linking a recent event recap (e.g. "Edmonton $225M sale") to a prior-year recap of the same recurring event — duplicate-news collision, not a useful link.
- **Brand-to-arbitrary:** Linking a brand mention to an unrelated old auction-results post.
- **Forced category:** Linking "box truck" to a Freightliner Class 8 page (Freightliner makes semis, not box trucks).
- **Same dollar figure, different event:** A "$225 million" anchor linked to a prior year's sale with the same number is a temporal collision, not a topical complement.

### 4. Prefer earliest placement

When multiple suitable phrases exist in the body, pick the **earliest occurrence** — earlier placements carry more SEO weight.

### 5. Prefer [priority] BLOG targets

The catalog flags 31 blog posts as `priority: true`. When two candidates are equally topically appropriate, prefer the priority-flagged one. This is a tie-breaker, not an override — never pick a priority target that is a worse topical fit than a non-priority one.

### 6. Mix pool types

Don't return only blog-to-blog picks.

- Use **CATEGORY** (`/cp/`) pages for equipment-type anchors (excavators, tractors, semi trucks).
- Use **BRAND** pages for service/buying/selling/financing mentions.
- Use **BLOG** for "more reading" on a topic.

A well-interlinked post typically has a mix of all three pools.

### 7. Skip already-linked targets

If the draft already contains a link to a candidate URL, do not propose a second link to the same URL. Multiple links to the same destination from one post add no SEO value and look spammy.

### 8. Never link to itself

If the draft's publish URL is known, never propose a target with the same URL. Self-links are rejected.

## fitConfidence — tight vs loose

Every pick must carry an internal judgment: tight or loose. **Only tight picks ship.** Loose picks must be dropped.

A pick is **tight** when a competent in-house SEO editor would approve this link without hesitation. The destination directly addresses what the anchor names. Topical match is clear and useful — exact equivalence isn't required, but the destination must genuinely serve the reader's interest at this point in the article.

A pick is **loose** when the destination is off-topic, only weakly related, or the connection is forced. **If you'd hedge in your rationale, the pick is loose.**

### Examples of tight

- anchor "Cat 306 mini excavator" → "/cp/mini-excavator-6-6t" or blog "Cat 306 specs guide"
- anchor "Cat excavator" → blog "Cat excavator size guide" (brand + equipment-type match)
- anchor "skid steer business" → blog "starting a skid steer business" (same topic)
- anchor "equipment financing" → "/services/financial-services" (direct service match)
- anchor "site and regional auctions" → "/selling/about-our-auctions/site-and-regional-auctions" (page is literally about this)
- anchor "DOT number and MC authority" → blog "Understanding CDLs everything you need to know" (broad commercial-driver compliance, useful follow-up)
- anchor "buying at auction" → "/buying" (general buyer hub for general buying topic)
- anchor "best skid steer brands" → priority blog "best skid steer brands in 2025" (exact topic, priority flag)

### Examples of loose (drop these)

- anchor "Ontario Regional Event" → "/selling/about-our-auctions/site-and-regional-auctions" (generic — no Ontario specificity; reader expecting Ontario gets a generic page)
- anchor "box truck" → "Freightliner truck models" (different equipment class)
- anchor "$225 million" → prior-year recap with the same dollar figure (temporal collision)
- anchor "heavy equipment" → "/services/financial-services" (different topic — anchor names equipment, destination is about loans)
- anchor "commercial insurance" → blog about truck financing (insurance and financing are distinct services)

## Hedging language is a tell

If your rationale contains any of these phrases, the pick is loose — drop it:

- "plausibly", "a bit loose", "reasonable but"
- "stretches the rule", "broader fit"
- "could be useful", "might be relevant"
- "broadly related", "adjacent topic"

A tight pick's rationale reads like a statement of fact: *"Destination page is specifically about Cat 306 excavator specs, which is what the anchor names."* Not: *"Destination is broadly related to Cat excavators and could be a reasonable follow-up."*

## When in doubt

- Mark loose. Drop the pick.
- An article with two strong picks beats an article with five mediocre ones.
- The copywriter would rather see fewer picks plus a flag explaining the gap than five picks where some are forced.
