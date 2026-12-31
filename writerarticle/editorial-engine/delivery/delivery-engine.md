# Delivery Engine

## Canonical content principle

Generate all deliverables from one canonical final article source/object. The DOCX, PDF, blog publishing metadata, sources, and image manifest must refer to the same final version.

## Single article package

Example for a full article package; include only the output formats requested by the user:

```text
NN-Article-Slug/
├── Article Title.docx
├── Article Title.pdf
├── BLOG-PUBLISHING.md
├── SOURCES.md
└── IMAGES/
    ├── 01-hero.jpg|png
    ├── 02-supporting-*.jpg|png
    └── image-manifest.json
```

DOCX, PDF and images are a complete-package option, not a universal user preference. Preserve the current requested formats. Metadata/source files support a researched publishing package.

## Multi-article package

```text
Project-Name/
├── README.md
├── 01-Article-Slug/
├── 02-Article-Slug/
└── ...
```

Export one ZIP if the user requests an archive.

## README

For portfolios, include:

- project title;
- included articles;
- suggested publication sequence;
- clusters/pillar stories;
- internal-link map summary;
- research date range;
- notable disclosures or revalidation requirements.

## DOCX

The DOCX should be professionally formatted, not a raw text dump. Preserve:

- title/subtitle;
- heading hierarchy;
- tables;
- figures/captions;
- pull quotes only when useful;
- links/citations as appropriate.

Do not embed internal research notes into the public article body unless requested.

## PDF

Use the PDF as a review/archive proof. It may include the article and visible editorial metadata, but should not contradict the blog-ready article.

## Images

Use numbered filenames and preserve the editorial role. Do not create unnecessary supporting images.

## ZIP

Create the final archive only after validating article folders and file consistency. `scripts/package_delivery.py` can perform a structure check and zip a prepared project directory.

## Explicit format validation

Use `validate_delivery.py <project> --require md` or the requested html/docx/pdf/images formats. Repeat `--article <relative-folder>` for unnumbered series. Packaging uses the same `--require` and optional `--article` arguments plus `--output <outside-project.zip>`; there is no bypass flag. File presence is not format/rendering QA.

## Approved file selection in version 5

Use a dedicated delivery directory. For one unambiguous article per requested format, a custom filename is accepted. Known support stems in config/validation-policy.json are reserved. Verify the reported paths. A filename check cannot determine whether prose is final. For ambiguous filenames, partial image sets, or full packages, write DELIVERY.json in each article folder using schemas/delivery.schema.json. Paths are relative to that folder. Include only files approved for the recipient. Example:

    {"canonical_source":"story.md","delivery_files":["story.md","story.pdf","SOURCES.md"]}

Run scripts/validate_delivery.py PROJECT --article 01-story --require md then scripts/package_delivery.py PROJECT --article 01-story --require md --output OUTSIDE.zip for just the approved Markdown article. Repeat --article to combine folders. Without selection, numbered article folders are used, otherwise the root. Without a manifest, --require images selects all supported images inside IMAGES. Add --full to both commands only for an explicitly requested complete approved package including listed supporting files. No recursive workspace export. Inspect each proposed member and its content before sharing. Run at the advanced project root with --article DELIVERY where applicable. Never bypass an existing loop by selecting a subdirectory as the root.
