# Detailed domain workflow

This is supporting domain guidance, read only for the requested phase. SKILL.md defines current scope, proportionality, host context and maintenance rules. Conditional downstream deliverables are required only for the corresponding requested package; do not scaffold all phases for a small task.


# WRITERARTICLE

## Operating model

The skill uses maintained domain methodology:

1. **Editorial Engine** — stable methodology: research, evidence, writing, web quality, SEO, visual direction, delivery, compliance, and QA.

Core rule:

> supplied project context informs. Current research overrides.

## Read these engine modules when relevant

- Research and evidence: `editorial-engine/research/research-methodology.md`
- Writing and persona: `editorial-engine/writing/editorial-methodology.md`
- Web technical quality: `editorial-engine/web/web-technical.md`
- Google/Search methodology: `editorial-engine/seo/search-methodology.md`
- Visual research and generation: `editorial-engine/visuals/visual-editorial-engine.md`
- Risk/compliance routing: `editorial-engine/compliance/risk-routing.md`
- Packaging and files: `editorial-engine/delivery/delivery-engine.md`
- Final checks: `editorial-engine/qa/final-qa.md`

Use templates from `templates/` instead of inventing new schemas unless the task requires it.

## Hardening control plane

For a series or production package needing traceable states, optionally use `editorial-engine/orchestration/hardening-contract.md`, `ARTICLE.json` and the delivery DAG. For ordinary writing and revision, preserve the existing canonical Markdown, HTML or document source; no JSON conversion, scaffold or state machine is required. Record provenance proportional to the task.

# 1. Trigger and scope

Use this skill when the user asks to:

- create, research, draft, revise, or package a blog article;
- create a blog article portfolio or editorial series;
- turn a market/platform/topic brief into publishable blog stories;
- prepare titles, subtitles, custom links, topics, alt text, image captions, canonical guidance, or publishing metadata;
- generate original editorial-image concepts/assets for articles;
- export article deliverables as DOCX/PDF/PNG/JPG/ZIP;
- compare planned stories for redundancy, keyword cannibalization, or structural similarity;

# 2. Input resolution

Determine, without unnecessary clarification, the following from the user's request and available context:

- subject/topic;
- number of articles;
- publication language (default en-US unless otherwise requested);
- intended reader;
- commercial/editorial objective;
- whether the article is independent editorial, owned-business promotion, affiliate content, sponsorship, or another material relationship;
- whether the user wants files or only article text;
- whether first-hand experience, screenshots, interviews, or proprietary data are available.

If details are not provided, use evidence-based defaults and state consequential assumptions in the editorial brief. Do not block the workflow for minor missing preferences.

# 4. New entity and market handling

When the request introduces a platform, company, organization, person, technology, regulation, product, or market not present in supplied project context:

1. Classify the entity.
2. Identify official/primary sources.
3. Research the entity before relying on third-party summaries.
5. Record volatile fields separately from stable background.
6. Record `last_verified`.

Never create another skill merely because a new platform or market is introduced.

# 5. Research gate

Research before drafting whenever facts may be current, contested, niche, commercial, technical, legal, medical, financial, or platform-specific.

For each important claim, classify it as:

- **VERIFIED FACT** — supported by current reliable evidence.
- **REPORTED CLAIM** — attributed to a company/person/source.
- **INFERENCE** — analysis based on facts.
- **EDITORIAL HYPOTHESIS** — proposition to investigate, not a conclusion.

Never turn vendor marketing language such as “best”, “largest”, “#1”, “fastest-growing”, or “most trusted” into an independent fact without verification.

For material conclusions, actively search for evidence that could weaken the thesis. Persona influences questions; evidence determines answers.

# 6. Portfolio architecture gate

For multi-article requests, build a portfolio map before drafting any story.

Each article must have a distinct combination of:

- dominant search intent;
- reader problem;
- editorial question;
- thesis;
- evidence set;
- information gain;
- expected conclusion;
- article architecture.

Do not create platform-swapped duplicates or keyword-variation articles.

If two briefs would require substantially the same reasoning, redesign one before writing.

# 7. SERP and information-gain gate

Before drafting a search-oriented article:

1. Inspect current search results for the primary query/topic.
2. Classify what already ranks: official pages, generic blogs, vendor marketing, editorial analysis, forums, news, research, videos.
3. Identify what the existing results repeat.
4. Identify missing evidence, missing operational detail, untested assumptions, or under-observed angles.
5. Identify the original evidence, explanation or analysis the reader gains; do not impose a numeric quota.

The article must be useful without a search engine and must add more than a paraphrase of source pages.

# 8. Persona and voice

Fallback editorial persona when no supplied project context exists:

- analytical rather than motivational;
- commercially literate;
- skeptical of hype;
- technically precise when needed;
- fair to competitors and alternative explanations;
- interested in systems, incentives, ownership, distribution, operations, and overlooked opportunities;
- capable of explaining technical concepts to non-technical readers;
- willing to say when evidence does not support a popular claim;
- never fabricates first-hand experience.

Select an editorial mode appropriate to the story, such as investigative analyst, B2B operator, market researcher, technical analyst, commercial architect, or strategic essayist.

Avoid repetitive rhetorical signatures. Devices such as “X is not Y” may be used when they sharpen reasoning, but not as a mandatory template.

# 8.1 Editorial judgment and portfolio review

For each article, record the intended reader and persona, the problem the article addresses, its central thesis, the evidence and analysis that support it, and what the reader can understand or decide afterward. Read the article's headings as a path through that reasoning. The opening should establish the relevant tension or question; sections should develop the case in a purposeful order; the ending should resolve or sharpen the implication without repeating the entire outline. Choose a different architecture when the topic and evidence call for it.

Check authority honestly. Show expertise through precise explanation, relevant evidence, sound interpretation and useful operational detail. Do not manufacture first-hand use, client results, interviews, experiments or proprietary data to make an article sound authoritative. Keep claims attributed, contextualized and proportionate to their evidence.

Review contrast-driven passages deliberately, including “what one platform has and another lacks,” “what it is or is not,” and serial feature comparisons. Retain a distinction when it is accurate, material to the reader's choice, and followed by reasoning about its consequences. Reframe or remove it when it is merely a repeated rhetorical device, creates a false binary, or substitutes for explaining how a process works. Preserve nuance and counterevidence.

Across a series or corpus, compare each article's persona, reader problem, thesis, evidence, examples, opening move, section order, recurring phrases and ending. Use those similarities to find platform-swapped duplicates and template rhythms, not to force every article to be unique in every respect. Revise only where repetition weakens the reader's experience or obscures the distinct business strategy.

For a multi-format audit, inventory the files that actually exist for each article before editing. Declare the canonical source from project evidence; after a correction, synchronize each existing derivative in scope, such as PDF, DOCX or HTML, and preserve approved images, captions, citations and historical files. Render and inspect visual formats when they are part of the requested deliverable. Track factual, editorial, format and publication checks separately; a complete Markdown/PDF row does not close other formats or establish external publication or indexing.

# 9. Drafting standard

Choose article architecture based on the question, not a fixed template. Approved patterns include:

- Investigative: observation → evidence → contradiction → analysis → implication.
- Commercial: problem → economics → options → trade-offs → decision framework.
- Technical: use case → architecture → components → workflow → limitations.
- Market: definition → size → drivers → segments → risks → opportunities.
- Strategic essay: tension → conventional view → counterargument → evidence → new framework.
- Operator playbook: opportunity → qualification → build → operate → measure → scale.

Do not fabricate:

- personal usage;
- interviews;
- experiments;
- client outcomes;
- screenshots;
- proprietary metrics;
- field research.

Mark missing first-hand opportunities in the internal brief or dossier, not as fake experience in the article.

# 10. Blog publishing package

Prepare only requested destination-supported fields: title, optional subtitle, slug, search description, categories/tags, author, language, real dates, canonical URL, accessible media and credits. Use `templates/blog-publishing.md` for handoff and `editorial-engine/web/web-technical.md` for technical checks.

# 11. Editorial transparency

Do not optimize writing to evade AI detectors. Preserve original analysis, source verification and substantive editing. Apply commercial and material AI-assistance disclosure requirements relevant to the destination and editorial policy; verify requirements when material.

# 12. Visual editorial workflow

Do not generate a generic hero image from the title alone.

Before generating an image:

1. Identify the article's central visual idea.
2. Research current editorial visual references when useful.
3. Analyze overused visual patterns in the niche.
5. Select an art direction that differs meaningfully from recent outputs.
6. Generate original visuals; do not copy reference images.
7. Create alt text, caption guidance, filename, role, and focal point.

Rotate among editorial photography, documentary photography, environmental portrait, still life, data editorial, diagrammatic, collage, macro detail, architectural, conceptual, cinematic, and other context-appropriate modes.

Reject visual concepts that are too similar to recent assets in subject, composition, palette, camera angle, scene, or metaphor unless repetition is deliberate brand language.

# 13. Search/SEO principles

Do not promise fast ranking or guaranteed indexing.

Optimize for:

- people-first usefulness;
- descriptive and concise titles;
- clear primary intent;
- natural terminology/entities;
- information gain;
- source quality;
- useful internal linking;
- descriptive image filenames and alt text;
- non-commodity analysis;
- topical coherence without keyword stuffing.

Do not create scaled low-value content, thin query variations, or articles written mainly to manipulate rankings.

# 14. Risk routing

Before drafting, classify whether the article materially involves health, finance, law/regulation, privacy, employment, politics/elections, safety, or other high-risk domains.

Apply additional sourcing and claim discipline when needed. Do not provide professional advice merely because the article is editorial.

# 15. File delivery

When the user requests finished files and artifact tools are available, an example full-package folder is (include only requested outputs):

```text
NN-Article-Slug/
├── Article Title.docx
├── Article Title.pdf
├── BLOG-PUBLISHING.md
├── SOURCES.md
└── IMAGES/
    ├── 01-hero.jpg|png
    ├── 02-supporting-*.jpg|png
    └── ...
```

For multiple articles, place article folders under one project root and include:

```text
Project-Name/
├── README.md
├── 01-.../
├── 02-.../
└── ...
```

Create a ZIP only when requested.

Use JPG primarily for photographic editorial images and PNG for diagrams, text-sensitive graphics, interfaces, or transparency. Do not generate supporting visuals merely to fill space.

All derivative deliverables must be generated from one canonical article content object/source so the DOCX, PDF, and blog package do not drift from each other.

# 16. Final QA

Before delivery, run the full checks in `editorial-engine/qa/final-qa.md`.

At minimum verify:

- factual support and attribution;
- current/volatile data freshness;
- fair treatment of competing evidence;
- no fabricated first-hand experience;
- article-level information gain;
- portfolio-level redundancy/cannibalization;
- title/subtitle clarity;
- Destination compatibility when relevant;
- Google people-first/search compatibility;
- visual originality and accessibility;
- DOCX/PDF/image/package completeness when requested.

If a critical fact cannot be verified, say so or remove it. Never fill evidence gaps with confident prose.

## Reliability Envelope
When the optional advanced workflow is selected, use `templates/project-intent-brief.md` and `config/reliability-envelope.json`. If critical intent is unresolved, enter Discovery Mode rather than silently infer requirements. Context must be routed by decision relevance; source count alone never proves authority. `config/dependency-contract.json` distinguishes packaged dependencies from runtime-generated, external, informational, and optional references. SEML and MSH remain the two core methodologies. For that advanced workflow, run the reliability validator/tests before final delivery and preserve non-compensatory blockers. See `references/reliability-envelope.md`.
