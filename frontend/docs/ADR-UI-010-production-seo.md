# UI 010 — approved production release and SEO audit

23 November 2026. Daniel explicitly approves deploying the current UI 009 candidate
to the existing **https://cartan.danielwahnich.dev** site and reviewing all SEO files.
This supersedes the previous local-only publication status, not scientific claims.

## Decision before implementation

Keep eight prerendered paths, stable canonicals, crawlable native links, factual
titles/descriptions, WebSite/Person/WebPage structured data, social previews,
sitemap, robots, manifest/favicon, legacy route aliases and real 404 responses.
Queries select the workspace; they do not create separate indexable publications.
Do not add fabricated dates, ratings, product/flight credentials or rich-result
markup unsupported by visible content. The optional existing llms.txt is a reading
guide, not a ranking mechanism. Do not create AI-specific SEO files or analytics.

Correct the actual structured-data mismatch: the opening poster was declared the
primary image on every route, even where it is hidden. Only home and vision have
a primary raster image; name their actual visible opening/assembly assets with
explicit concept labels. The social share poster remains a site-wide brand image.
Strengthen generated-package checks for exact title/description/robots/social
identity, crawlable route coverage and truthful primary-image references.

Primary sources inspected 23 November:
- https://developers.google.com/search/docs/appearance/ai-features — ordinary SEO
  requirements apply; no special AI file or schema is required.
- https://developers.google.com/search/docs/appearance/structured-data/sd-policies —
  structured data must describe visible, representative content.
- https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics —
  static metadata, crawlable links and genuine status codes.
- https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap —
  canonical URLs; lastmod only when accurate. Keep it omitted rather than use build time.
- https://vercel.com/docs/cli/deploy and https://vercel.com/docs/cli/alias —
  stage an existing prebuilt production package with --skip-domain, verify it, then
  promote; exact alias assignment is the documented prior CARTAN fallback if needed.

## Release boundary and evidence

Existing Vercel project `cartan`, ID `prj_yxSRyqClUe89HnLu7H2oQ39TPV5I`, scope
`daniels-projects-ca65133a`, verified through the authenticated CLI. Live prior
deployment is `dpl_3FeVnW7Nw8KNbgZ82uKVgB8mNTAX`, URL
`https://cartan-kh5l1bwtq-daniels-projects-ca65133a.vercel.app`.
Retain it for rollback. No new hosting project, domain, DNS change or Engine import.

Build only the frontend allowlist into a fresh temporary package. Verify tests,
frozen contract, asset hashes and package before upload. Link only that package to
the inspected existing project. Verify the staged deployment before promoting;
verify every published file against the sealed manifest with ordinary public TLS.
No public source/QA upload, credential logging, dependency install or paid job.
Search Console may use existing owner credentials only; do not expand permissions
or claim indexing if authorization remains unavailable.

Source/static/HTTP checks do not establish native browser, phone, screen-reader,
Core Web Vitals, field performance or ranking acceptance. Preserve UI 009's explicit
limitations. This is the user's approved release with those recorded limitations.
