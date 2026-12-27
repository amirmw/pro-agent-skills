---
name: seo-bilingual-schema
description: Structure bilingual RTL/LTR sites with clean JSON-LD Entity graphs (Person, Organization, SoftwareApplication), canonical tags, OpenGraph previews, and crawlable sitemaps.
---

# Bilingual Technical SEO & Entity Graph

Use when shipping multilingual sites (Persian + English, Arabic + English) so search engines connect founder identity, parent company, and sub-brands into one authoritative entity graph.

## 1. Connected JSON-LD Entities
- Link `Person` (`sameAs` -> LinkedIn, GitHub, official domain), `Organization` (parent company + sub-brands), and `SoftwareApplication` / `WebSite` nodes via stable `@id` URIs.
- Include both localized native names (`alternateName`) and Romanized names (`name`) cleanly so queries in either script surface the exact authoritative domain.

## 2. Crawlability & Rendering Hygiene
- Never block CSS/JS assets needed for rendering in `robots.txt`; keep clean `sitemap.xml` URLs returning `200 OK` without redirect loops.
- Populate unique `<title>`, `<meta name="description">`, canonical URL, and `og:image` per project/detail route.
