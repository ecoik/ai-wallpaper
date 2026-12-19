<div align="center">

# AI Wallpaper Gallery

**489 AI wallpapers for phone and desktop, in 26 series, free to download.**

Pure static site. No server, no build step, hosted on Cloudflare Pages.

[![License: MIT](https://img.shields.io/badge/license-MIT-144a8a)](LICENSE) ![Static site](https://img.shields.io/badge/site-static_HTML-144a8a) ![Cloudflare Pages](https://img.shields.io/badge/hosting-Cloudflare_Pages-f38020) ![PWA](https://img.shields.io/badge/PWA-installable-5a0fc8)

[English](README.md) · [简体中文](README.zh-CN.md)

</div>

---

Live at [images.anemy.org](https://images.anemy.org), updated weekly. Latest batch: 2026-12-18.
More from Ecoik: [ecoik.com](https://ecoik.com) · [payout calculators & teardowns](https://tools.ecoik.com)

## Use it without deploying

Open [images.anemy.org](https://images.anemy.org), pick phone or desktop, filter by series, category or tag, and download the original or the smaller data-saving version. No account, no watermark.

- Phone wallpapers: 397, portrait, originals up to 1440×3120
- Desktop wallpapers: 92, landscape 4K
- Series include 山水之间 (ink landscapes), 四季 (four seasons), 青花 (blue-and-white porcelain), 敦煌 (Dunhuang), 山海经神兽 (Shanhaijing beasts) and 21 more

## How it works

One JSON file drives everything. `wallpapers.json` holds the site name, the series list and every wallpaper record; the homepage renders filters, search and cards from it in the browser. A Python script generates each wallpaper's detail page, the series pages, `sitemap.xml` and the RSS feed.

```mermaid
flowchart LR
  A[New PNG batch + metadata.json] --> B[tools/add-batch.py]
  B --> C[WebP originals + small versions]
  B --> D[wallpapers.json]
  B --> E[Detail pages, series pages, sitemap, feed]
  C --> F[Cloudflare Pages]
  D --> F
  E --> F
```

## Features

| Feature | Detail |
|---|---|
| Filters | Device (phone/desktop), series, category, tag and text search, combinable; state syncs to the URL |
| Weekly banner | Newest series shown on the homepage with its latest wallpaper as cover |
| Daily wallpaper | One pick per day, rotated by date |
| Favorites | Star wallpapers, stored in your browser's localStorage only |
| Two download sizes | Original, plus a data-saving version (1080 wide for phone, 1920 for desktop) |
| Detail pages | Every wallpaper has its own page with size, generation model and parameters where recorded |
| PWA | Installable, with icons and manifest; no service worker |
| RSS | `feed.xml` carries every wallpaper with the original image attached |

## Commands

| Command | Who | What it does |
|---|---|---|
| `python3 tools/add-batch.py incoming/ --dry-run` | Maintainer | Preview a new batch: series, numbering, titles |
| `python3 tools/add-batch.py incoming/` | Maintainer | Ingest a batch: convert to WebP, make small versions, append to `wallpapers.json`, rebuild all pages |
| `python3 tools/add-batch.py --rebuild` | Maintainer | Rebuild detail pages, series pages, sitemap and feed after editing copy |
| `python3 tools/check-site.py` | Maintainer | Self-check before packaging: filters, footer, counts, file existence |
| `python3 -m http.server --directory .` | Anyone | Local preview (the homepage fetches `wallpapers.json`, so `file://` will not work) |

A batch is a folder of PNGs plus a `metadata.json` listing title, category, season and caption per image, optionally wrapped in a new series definition. Desktop batches add `"kind": "desktop"` to the series and each item.

## Deploy your own

Any static host works; the live site uses Cloudflare Pages connected to this repository.

1. Fork or clone this repository. Note it is large (about 760 MB) because the wallpaper images live in the repo.
2. Cloudflare dashboard → Workers & Pages → Create → Pages → Connect to Git, pick the repo.
3. Framework preset: None. Build command: empty. Output directory: empty (the root is the site).
4. Bind your own domain, and update `site.base_url` in `wallpapers.json`, then run `python3 tools/add-batch.py --rebuild`.

## Limits

- Favorites live in one browser's localStorage. No account, no cross-device sync.
- Search runs in the browser over titles, tags and categories. There is no server-side search.
- Generation model and parameters are recorded per wallpaper where known; early batches only say which built-in tool made them.
- The repository carries every image, so clones are heavy. There is no Git LFS.

## FAQ

**Is it free?** Yes. Browsing and downloading cost nothing and need no account.

**Where is my data?** Favorites never leave your device. The site itself is static files.

**How is this different from wallpaper apps?** No app to install, no ads in the gallery, and every image has a permanent page you can link to. The trade-off is no personalization beyond local favorites.

**Can I use a wallpaper commercially?** Ask first, see Feedback below.

## Feedback

Open an [issue](https://github.com/ecoik/ai-wallpaper/issues) or write to hello@ecoik.com. We reply within 48 hours on weekdays.

## License

[MIT](LICENSE) for the code. The wallpaper images are not covered by the MIT license: download them from the site for personal use, and ask before commercial use or redistribution.
