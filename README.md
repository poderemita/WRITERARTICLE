![WRITERARTICLE](writerarticle/assets/wordmark.png)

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

Download or clone this repository. Copy the [writerarticle](writerarticle/) folder into `~/.agents/skills/` so the entry point is `~/.agents/skills/writerarticle/SKILL.md`. Keep all supporting files together. Invoke `$writerarticle` with your topic, audience, and any sources you want to use.

> $writerarticle Turn these interview notes into a 700-word article for first-time managers. Preserve direct quotes and flag any claims that need more evidence.

> $writerarticle Review this draft for search intent. Suggest a title, a meta description, and two internal links from the supplied articles. Leave the body unchanged.

**American English (en-US) is the default** for articles, revisions, outlines, captions, alt text, and SEO metadata, even when you ask in another language. You can request a different language or regional variety for any deliverable.

Review sources and rendered files before publishing. WRITERARTICLE requires your authorization to publish and cannot guarantee rankings or indexing.

[Skill instructions](writerarticle/SKILL.md) · [Evaluation guide](writerarticle/evals/README.md) · [Changelog](writerarticle/CHANGELOG.md)

## Technical reference

| Component | Details |
| --- | --- |
| Skill version | 5.0.0 |
| Codex entry point | [Instructions](writerarticle/SKILL.md) |
| Supporting material | [Task guides](writerarticle/references/) |
| Runtime and integrations | Python, PyYAML, and Pillow support editorial checks and image handling. Source verification needs access to the cited material. CMS access is optional. |

**Installation check.** Open a new Codex session and invoke `$writerarticle`. The installed folder should contain `SKILL.md` directly. Keep its supporting directories together and store project files separately.

**Verification.** Check one draft against its sources and inspect the final article and image captions before publication.

## Updates and support

Review the [change history](https://github.com/poderemita/WRITERARTICLE/commits/main/) for fixes and enhancements. Record the commit ID when reproducing a result. To update, replace the complete skill folder from a single revision and repeat the verification step.

For help, [open an issue](https://github.com/poderemita/WRITERARTICLE/issues) with the version, operating system, steps to reproduce, and expected and actual results. Remove credentials and private project data.
