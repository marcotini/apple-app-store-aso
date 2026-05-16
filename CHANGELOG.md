# Changelog

All notable changes to this skill will be documented here.

The format is loosely based on [Keep a Changelog](https://keepachangelog.com/).

## [0.2.0] — 2026-05-16

### Added

- `scripts/fetch_listing.py` — fetch public App Store listings via the free iTunes Search API. Four call modes: `--id` (single or comma-separated), `--bundle-id`, `--url` (extracts the numeric ID from any-locale App Store URL), `--search` (free-text). Supports `--country`, `--field` (extract a single field per result), `--raw` (full Apple response vs the ASO-relevant subset). Standard library only — no API key, no third-party dependency.
- `SKILL.md` — new "Competitive analysis" section with the find → fetch → report workflow, and an explicit report format for per-competitor blocks and cross-cutting observations.
- `SKILL.md` — Core workflow step 6: pull competitor context when the user asks, or when drafting metadata for a competitive category without context. Fetch real listings before opining; do not invent.
- `references/aso-playbook.md` — "Competitive analysis — what's realistic from public data" section. Explicit list of what the iTunes Search API exposes vs. what it doesn't (subtitle, keywords field, promotional text, install counts, keyword volume, ranking position).

### Known limitations (carried forward)

- Public API does not expose Subtitle, Keywords field, or Promotional Text for competitor apps. The skill is instructed to name this gap rather than fabricate values.
- Install counts, keyword volume, ranking position, and share of voice remain out of scope (paid third-party services or Apple's private App Store Connect API).

## [0.1.0] — 2026-05-16

### Added

- `SKILL.md` — workflow, hard character limits, output format, failure modes
- `references/apple-limits.md` — canonical App Store Connect character limits (metadata, IAP, in-app events, screenshots, locales)
- `references/aso-playbook.md` — 2025–2026 ASO best practices, including the June 2025 algorithm update (screenshot caption OCR indexing, new-app-boost elimination, organic-keyword Custom Product Pages)
- `scripts/validate_metadata.py` — character-limit validator with flag mode and interactive mode. Exit code 0 on full pass, 1 on any failure. Enforces the no-space rule on the keywords field.

### Known limitations

- Scope is **Apple App Store only**. Google Play character limits and ranking rules differ and are out of scope.
- Validator checks character limits and the keyword-space rule. It does not detect trademarked terms, sentiment, or keyword cannibalization across fields.
- ASO playbook reflects state of the platform as of May 2026; Apple periodically changes ranking signals and limits.
- No automated regression tests yet — every release requires a manual smoke run of the validator with a passing case and at least one failing case.
