# Article Type Classifier

The picker uses different link-slot recipes for different article types. Before picking anchors, classify the draft into one of these four types (or `other`).

## Decision flow

Read the draft title and first two H2 sections. In most cases the title alone is sufficient.

```
Does the title name a specific city/region + a sale/auction + a dollar figure or year?
  YES → event_recap
  NO  → continue

Does the title contain "how to", "guide", "start a", or describe a multi-step process,
AND is the body organized as instructional sections (Startup costs, Step 1, etc.)?
  YES → how_to_or_startup_guide
  NO  → continue

Does the title contain "buying guide", "specs", "comparison", or focus on a specific
equipment type/model the reader is evaluating to purchase?
  YES → buying_or_spec_guide
  NO  → continue

Does the title contain "market report", "pricing", "outlook", "quarterly", "trends",
AND does the body present price/demand data and analysis?
  YES → market_report
  NO  → other
```

## Type details

### event_recap

**Looks like:**
- "Edmonton spring sale shows buyer demand strong with over $225 million sold"
- "Q1 Phoenix auction tops $40M with record attendance"
- "Australia sale wraps up with $18M sold across 3 days"

**Signals:**
- Past-tense reporting.
- Total-sold figure prominent.
- City/region named in title.
- Body covers: top lots, attendance, demand signals, named buyers/sellers if any.

**Use recipe slots from:** `data/article-type-recipes.json` → `types.event_recap.slots`

### how_to_or_startup_guide

**Looks like:**
- "Start a profitable business with a box truck guide"
- "How to start a skid steer business"
- "Your step-by-step guide to buying your first excavator"
- "How to get into the trucking industry"

**Signals:**
- Imperative, instructional tone.
- Body organized into clear sequential sections (Startup costs / Choose your equipment / Get insurance / Register your business).
- Audience: someone planning to do the thing the article describes.
- Often a long-form post (2000+ words).

**Use recipe slots from:** `data/article-type-recipes.json` → `types.how_to_or_startup_guide.slots`

**Special rule:** the `mid-article-next-step-cta` slot is REQUIRED for this type. If you cannot fill it with a tight-fit candidate from the catalog, flag it in the SUMMARY block — do not silently ship without one.

### buying_or_spec_guide

**Looks like:**
- "How to buy a used excavator: 7 things to check"
- "Cat 306 mini excavator: full specs guide"
- "Bobcat S70 vs S450: which compact skid steer is right for you?"
- "Buying guide: best wheel loaders under 200 hp"

**Signals:**
- Focused on a specific equipment type or model.
- Audience evaluating a purchase decision.
- Body includes specs tables, comparison charts, or buying checklists.
- Outcome: reader should be able to decide which unit to buy.

**Use recipe slots from:** `data/article-type-recipes.json` → `types.buying_or_spec_guide.slots`

### market_report

**Looks like:**
- "Q1 2026 used-equipment pricing report"
- "Heavy equipment demand outlook: spring 2026"
- "Trucking market trends: what dealers are seeing"

**Signals:**
- Data-driven (charts, tables, price indices).
- Audience: industry stakeholders, dealers, fleet managers — not first-time buyers.
- Often references industry data sources or proprietary RB data.
- Body has analytical sections rather than instructional ones.

**Use recipe slots from:** `data/article-type-recipes.json` → `types.market_report.slots`

### other

If the draft doesn't fit any of the four canonical types, classify as `other` and proceed using only the general picker rules (no type-specific recipe). Common `other` examples:

- Company news and press releases.
- Interviews with industry figures.
- Webinar recaps.
- Q&A or FAQ-style posts.

For `other` drafts, the section-affinity rules still apply, the anchor rules still apply, and the mid-article CTA rule is a recommendation (not required). Surface the classification to the user so they know which rules are being applied.

## When unsure

Pick the closest type and tell the user which type you chose. If two types fit roughly equally (e.g. a buying guide that also explains how to start a related business), pick the type the title most clearly signals and surface the alternative as a flag.

Do not invent a fifth type. If genuinely none fit, use `other`.
