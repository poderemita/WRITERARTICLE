![WRITERARTICLE](assets/wordmark.png)

# WRITERARTICLE for Codex

WRITERARTICLE helps you research, write, and revise blog articles and editorial series. It checks claims against sources, preserves the author’s voice, and prepares headlines, links, and metadata for publication.

## Why it matters

A small edit can change what the evidence says. If six of eight survey respondents preferred a new design, a headline about “most customers” overstates the finding. WRITERARTICLE helps you catch that shift and correct it across the headline, article, captions, and search description.

## Who it’s for

| Audience | What you can do |
| --- | --- |
| Writers and bloggers | Turn notes into a draft or improve a single paragraph in your own voice. |
| Editors and content teams | Check facts, spot repetition across a series, and keep revisions consistent across formats. |
| Researchers and subject matter experts | Compare sources, trace claims to evidence, and explain uncertainty to readers. |
| SEO specialists and marketers | Match articles to search intent, improve headings, and suggest useful internal links. |
| Publishers and agencies | Review approved files and prepare selected articles for delivery. |

## Get started

Copy the folder containing [SKILL.md](SKILL.md) into your Codex skills directory as `writerarticle`. Keep all supporting files together. Invoke `$writerarticle` with your topic, audience, and any sources you want to use.

> $writerarticle Turn these interview notes into a 700-word article for first-time managers. Preserve direct quotes and flag any claims that need more evidence.

> $writerarticle Review this draft for search intent. Suggest a title, a meta description, and two internal links from the supplied articles. Leave the body unchanged.

**American English (en-US) is the default** for articles, revisions, outlines, captions, alt text, and SEO metadata, even when you ask in another language. You can request a different language or regional variety for any deliverable.

Review sources and rendered files before publishing. WRITERARTICLE requires your authorization to publish and cannot guarantee rankings or indexing.

## Version 5 operations

Use config/task-routing.json to combine task resources without duplicate reads. Language overrides apply per deliverable. For evidence and release records see editorial-engine/verification/evidence.md. Follow editorial-engine/delivery/delivery-engine.md for selective and full approved exports. Preserve existing projects. Run scripts/validate_project.py <project> --advanced to inspect before resuming. Never reinitialize a populated folder.

For maintenance run python scripts/run_regression_suite.py and python scripts/validate_distribution.py. See evals/README.md for independent model evaluation. Never store evaluation outputs inside the skill. After intentional changes refresh the inventory and rerun all checks. Use scripts/package_skill.py only for requested exports.
