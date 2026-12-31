# Web article technical quality

## Semantic structure and LLM readability
Use one descriptive article title and logical H2/H3 hierarchy; render semantic HTML headings when delivering a website. State the reader problem and useful answer or thesis early when appropriate. Make sections independently understandable: name entities, define acronyms, and keep units, dates, geography, costs, eligibility, conditions and exceptions beside each claim. Keep citations clearly associated with their claims. Use tables with explicit headers for comparisons and lists for real steps. Keep essential content as selectable text, including explanations for diagrams.

Preserve original analysis, human voice, nuance and counterevidence. Avoid keyword stuffing, ambiguous pronouns, repetitive summaries, fixed section lengths and forced FAQs. Retrieval clarity is an editorial objective, not a guaranteed ranking or AI citation mechanism.

## Metadata and media
For a requested publishing handoff, prepare only destination-supported fields: title, optional subtitle, slug, accurate search description, language, verified author identity, real publication/modification dates and canonical URL. Do not invent domains, credentials or freshness. A search engine may choose a different snippet.

Keep alt text distinct from visible captions and credits; associate captions with images using supported markup without duplicate body paragraphs or orphaned punctuation. Preserve substantive explanation when moving captions. Use descriptive filenames and optimized accessible images; responsive delivery applies when implementing the website.

## Live website checks
Local article quality cannot establish deployed indexability. With available authorized access, check public access, HTTP status, rendered indexable text, crawlable internal links, robots.txt, robots meta and X-Robots-Tag, canonical consistency, redirects, sitemap and mobile usability. HTTP 200 alone does not prove indexability. A robots.txt block is not a reliable deindexing method. Never alter site crawl/canonical controls incidentally during article editing.

Use Search Console URL Inspection and indexing reports when available to distinguish live tests, actual indexed status and Google's selected canonical. Sitemap submission or an indexing request does not prove indexing. Report untested checks as NOT_AVAILABLE or pending, never PASS. Search crawling, AI retrieval and model training are separate controls; consult current provider documentation for requested deployments.

## Structured data
For actual web implementation, use Article or BlogPosting JSON-LD when appropriate, with verified headline, author identity/URL, dates, image and page identity as applicable. Values must agree with visible content. Never invent ratings, credentials, FAQs or dates. Validate rendered markup with an appropriate validator and Google Rich Results Test when available. Do not insert JSON-LD into ordinary article prose or require it for Markdown delivery.

## Limits and primary references
No guaranteed indexing, ranking, rich results, AI Overview inclusion or LLM citation. Google AI search uses foundational SEO; its guidance requires no special AI schema or AI text file. Do not require llms.txt or generalize Google's requirements to every LLM provider.

Reviewed 2026-10-28; recheck current mechanics for deployment.
- https://developers.google.com/search/docs/essentials/technical
- https://developers.google.com/search/docs/appearance/ai-features
- https://developers.google.com/search/docs/appearance/structured-data/article
- https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
