# Apple App Store ASO Playbook (2025–2026)

Condensed best practices. Updated after Apple's June 2025 algorithm update.

## What changed in June 2025

Apple started indexing **screenshot captions** via OCR — the first significant change to discovery surface since 2017. Practical consequence: text overlays on screenshots now contribute to search ranking. Treat the captions like a second 100-character keyword budget you can spread across 10 frames.

Two other concurrent shifts:

- **New-app boost eliminated.** Newly released apps no longer get an artificial visibility lift in their first 1–2 weeks. Driving external traffic from day 1 (paid, social, PR) is now required to seed Apple's relevance signals.
- **Custom Product Pages can be assigned to organic keywords** (previously only paid ads / Apple Search Ads). Means up to 35 alternate listings can each be tuned to a different long-tail keyword cluster.

## Ranking signals, ordered by weight

1. **App Name keywords.** Highest weight. Apps rank ~10% higher for keywords here vs. elsewhere.
2. **Subtitle keywords.** Second-highest.
3. **Keywords field.** 100-char per-locale budget. Comma-separated, no spaces (each space wastes a character).
4. **In-App Purchase / Subscription display names + descriptions.** Indexed since 2017. Often overlooked.
5. **In-App Event** name / short / long descriptions. Indexed.
6. **Screenshot caption OCR text** (since June 2025).
7. **Ratings & reviews.** 4.0+ average is the threshold below which install conversion drops sharply.
8. **Engagement & retention signals.** Apple uses post-install behavior (open rate, day-7 retention) as a relevance signal.
9. **Update cadence.** Apps updated every 2–4 weeks rank higher than dormant ones, all else equal.

**Not** ranking signals: Description text (since iOS 11), Promotional Text, developer name (other than as an exact-match query).

## Field-by-field playbook

### App Name (30 chars)

- Pattern that wins: `Brand — Primary Keyword` or `Brand: Category Descriptor`.
- Examples: *Calm — Meditation & Sleep*, *Duolingo: Language Lessons*.
- Don't waste the slot on a tagline. Don't use emojis (rejection risk).
- Trademark check before submission.

### Subtitle (30 chars)

- This is the **secondary keyword field** disguised as a tagline.
- Pattern: 2–4 high-volume keywords woven into a benefit sentence.
- Don't repeat words from App Name — wasted slots.

### Keywords (100 chars)

- Comma-separated, **no spaces**. `photo,editor,filter` ✅ — `photo, editor, filter` ❌ wastes 2 chars.
- Don't repeat words already in App Name or Subtitle.
- Singular forms only — Apple stems automatically.
- Don't include category words Apple already infers (e.g., "app", "ios", "iphone", "free", your own brand).
- Trademarked competitor names → rejection under Guideline 5.2.5.
- Long-tail beats head terms for new/small apps: rank #1 for a 1,000-search/month term beats rank #50 for a 100,000-search/month term.

### Promotional Text (170 chars)

- Editable **without** app resubmit — use for time-sensitive messaging (sale, event, launch).
- Not indexed for search, but appears above the Description.
- Treat as a CTA line, not keyword bait.

### Description (4000 chars)

- Not indexed since iOS 11. Pure conversion copy.
- First **3 lines** are what the user sees before tapping "more". Make them concrete and benefit-led.
- Structure: hook → 3-5 feature bullets → social proof → call to action.
- Avoid wall-of-text. Short paragraphs, line breaks, occasional emoji are fine (unlike App Name).
- Don't keyword-stuff — wasted effort and feels spammy to humans (who do read).

### What's New (4000 chars)

- "Bug fixes and performance improvements" is a conversion killer. Always name at least one user-visible change.
- Use bullet list, lead with the most exciting item.
- Per-version, per-locale. Reset every release.

### Screenshots & captions (since June 2025)

- 6.9" iPhone screenshots are now mandatory. First 3 frames matter most (above fold on listing).
- Caption text is OCR-indexed → use action-oriented short phrases with secondary keywords.
- Don't repeat your App Name as a caption — already indexed.
- Localize captions, not just translate them — idioms and CTAs differ per market.

### App Preview videos

- Up to 3 per locale per device class. 15–30 seconds.
- First frame is the poster — pick a strong still.
- Show the app in use within the first 5 seconds; users skip otherwise.

## Localization strategy

- Each locale has its **own** 100-char keyword budget. Use it. Translating English keywords literally is the most common mistake.
- Subtitle and App Name should be localized to local search behavior, not literally translated.
- For markets where English terms dominate (e.g., dev tools in DE/NL/SE), mix native + English keywords.
- Description should be culturally adapted — humor, social proof references, regulatory disclosures all vary.
- CJK markets (ja, ko, zh-Hans, zh-Hant): character economics differ — fewer characters carry more meaning. Allocate budgets accordingly.

## Cadence & operations

- Ship a metadata change every **2–4 weeks**, even small. Signals freshness.
- Use **Custom Product Pages** to A/B-test positioning angles against organic keywords (since 2024).
- Track keyword rankings before/after changes. Without baseline data, "did it work?" is unanswerable.
- 4.0+ rating is the install-conversion threshold. Below 4.0, fix the product/UX problem before doing more ASO.

## Competitive analysis — what's realistic from public data

Most ASO decisions improve when you know what the top 3–5 apps in your category are actually doing. Apple's free iTunes Search API exposes enough of each listing for a useful read:

**Publicly visible** (and worth pulling before drafting your own metadata):
- App Name, Developer, Category + secondary genres
- Average rating + total ratings count
- Full Description text (and where competitors place their hook in the first 3 lines)
- Latest release notes (cadence + what they choose to highlight)
- Version, release date, last-update date → tells you their update cadence
- Supported locales → tells you which markets they entered (and which they haven't)
- Price, content rating, screenshots, minimum iOS

**Not publicly visible** (and don't pretend otherwise):
- Subtitle — only readable by opening the App Store URL in a browser
- Keywords field — Apple keeps each developer's 100-character keyword field private
- Promotional Text — also private
- Install counts, download estimates, keyword search volume, ranking position for a keyword, share of voice — all require paid tools (AppFollow, Sensor Tower, AppTweak, Mobile Action) or Apple's private App Store Connect API (own app only)

A useful competitor read from public data alone usually surfaces: positioning angles the category clusters around, unclaimed angles, update-cadence laggards, locale-coverage gaps, and rating-quality gaps. That's enough to make most metadata decisions.

## Common pitfalls (recap)

- Spaces in Keywords field → wasted chars.
- Brand repeated in Name + Subtitle + Keywords → wasted slots.
- Description treated as keyword-stuffing surface → wasted effort, harms conversion.
- "Bug fixes and performance improvements" release notes → conversion killer.
- Trademarked competitor names in Keywords → rejection.
- Single locale strategy with `--copy-en` for all → leaves long-tail traffic uncaptured.
- Static metadata for 6+ months → relevance decay.
