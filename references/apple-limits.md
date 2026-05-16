# Apple App Store Connect — Character Limits

Authoritative limits as of App Store Connect 2026. Updated when Apple changes them.

## Metadata fields (per app, per locale unless noted)

| Field                          | Max chars | Indexed for search? | Notes                                                                 |
|--------------------------------|----------:|---------------------|-----------------------------------------------------------------------|
| App Name                       |        30 | Yes (highest weight)| Per-locale. Avoid emojis (Apple may reject).                          |
| Subtitle                       |        30 | Yes                 | Per-locale. Introduced iOS 11.                                        |
| Keywords                       |       100 | Yes                 | Per-locale. Comma-separated, no spaces. Not user-visible.             |
| Promotional Text               |       170 | No                  | Per-locale. Editable without app resubmit. Shows above Description.   |
| Description                    |      4000 | No (since iOS 11)   | Per-locale. First ~3 lines visible before "more".                     |
| What's New (Release Notes)     |      4000 | No                  | Per-version, per-locale.                                              |
| Support URL                    |       255 | No                  | Per-locale.                                                           |
| Marketing URL                  |       255 | No                  | Per-locale. Optional.                                                 |
| Privacy Policy URL             |       255 | No                  | Required.                                                             |

## In-App Purchase / Subscription fields

| Field                          | Max chars | Notes                                                                 |
|--------------------------------|----------:|-----------------------------------------------------------------------|
| Display Name                   |        30 | Indexed for search. Per-locale.                                       |
| Description                    |        45 | Indexed for search. Per-locale.                                       |
| Promotional Image              |       n/a | 1024×1024 PNG/JPG.                                                    |

## In-App Events

| Field                          | Max chars | Notes                                                                 |
|--------------------------------|----------:|-----------------------------------------------------------------------|
| Event Name                     |        30 | Indexed for search.                                                   |
| Short Description              |        50 | Indexed for search.                                                   |
| Long Description               |       120 | Indexed for search.                                                   |

## Custom Product Pages

- Up to **35** Custom Product Pages per app.
- Each can have its own screenshots, app previews, and Promotional Text.
- Since 2024 each can be **assigned to organic search keywords** (not only paid traffic).

## Screenshots

| Device                              | Required? | Max count | Caption indexed?            |
|-------------------------------------|-----------|-----------|-----------------------------|
| iPhone 6.9" (15/16/17 Pro Max)      | Required  |        10 | Yes (OCR, since June 2025)  |
| iPhone 6.5" (older fallback)        | Optional  |        10 | Yes                         |
| iPad 13"                            | Required* |        10 | Yes                         |
| Mac                                 | Required* |        10 | Yes                         |
| Apple Vision Pro                    | Required* |        10 | Yes                         |
| Apple TV                            | Required* |        10 | n/a                         |
| Apple Watch                         | Required* |        10 | n/a                         |

\* Required only if the app supports that platform.

## App Previews (video)

- Up to **3** per locale per device class.
- 15–30 seconds.
- First frame should be a strong still (used as poster).

## Locales

App Store Connect supports **40+ locales**. Each locale has its own independent budget for **every** field above. Default locale (the one you set at app creation) is the fallback when a specific locale is missing.

## Sources

- App Store Connect Help: Reference → Maximum length for metadata fields.
- Apple Developer Guidelines.
- App Store Connect UI (in-product enforcement).
