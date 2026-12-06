# Pisina Prokat - Spartakos (third pools site)

Static site, Greek + English (38 + 38 pages), served by the Cloudflare worker `pisina-prokat` (Workers Builds: push to `main` = deploy).

- Build: `python3 src/build.py` rewrites `site/` (commit `src/` and `site/` together). Needs Pillow.
- Pages: `src/content_el*.py` and `src/content_en*.py` (same keys in both languages). In text, `{{k:KEY|text}}` links to a page, `{{ph:NAME}}` inserts a photo with its caption.
- Photos: `src/photos/*.jpg` with Greek and English captions in `src/photos.py`. The build makes `img/NAME.jpg` (what Google Images indexes), WebP 640/1200 and a 1200×630 og image.
- SEO: canonical + hreflang el/en/x-default, `sitemap.xml` (index) → `sitemap-pages.xml` and `sitemap-images.xml`, JSON-LD (business, breadcrumbs, WebPage/Article, FAQ, ImageObject with licence info).
- Site address: `vars.SITE_URL` in `wrangler.jsonc`. When a custom domain is attached to the worker, change SITE_URL, rebuild, push, then set `REDIRECT` to `"on"` so other hosts 301 to it.
- Lead form: `worker.js` handles `POST /api/lead` and emails pisina.gr@gmail.com via Email Routing (binding LEAD), same as the other two sites.
- Specialisation (owner decision 2026-11-03): this site owns **pool liners, liner replacement, leaks and renovation of existing pools**. Do not add small/mini pool, holiday-rental, villa or area/region pages: other Spartakos sites own those. Removed pages 301 in `worker.js` (MOVED).
- Owner rules: prefab (prokat) pools only, no prices (price "on request"), light theme.

Builds: push to `main` starts Cloudflare Workers Builds through the Cloudflare GitHub app. If a push gets no "Workers Builds" check on GitHub, the app link is broken (happened 2026-12-04, reconnected 2026-12-06): GitHub → Settings → Applications → Cloudflare Workers and Pages.
