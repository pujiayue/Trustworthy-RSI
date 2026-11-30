# Repository Provenance

## Literature sources

The initial catalog was prepared from the survey's author-supplied BibTeX bibliography and one-page LaTeX classification tree, supplied on 22 October 2026.

- The bibliography contains 415 entries. Two explicit template-testing entries (`smith2024example` and `doe2023benchmark`) are excluded, leaving 413 references.
- The classification tree cites 263 distinct references in 392 placements across eight chapters and 29 subsections. All citation keys resolve to bibliography entries.
- The remaining 150 references are retained in the complete index as additional bibliography entries. No classification has been inferred for them.
- Publication metadata, source URLs, and classification labels follow the supplied materials. Their presence is not a claim of independent source verification, publication status verification, or demonstrated RSI evidence.
- Paragraphs introducing the process framework use the survey's S1–S4/RI definitions. The local survey draft was consulted for context; the manuscript itself is not distributed here.

The catalog does not add paper-specific experimental results, abstracts, or evidence ratings. Source metadata remains in `data/papers.json`; `data/taxonomy.json` preserves the supplied hierarchy. Both the reading list and complete index can be regenerated with the standard-library-only script.

## Manuscript citation sync and weekly updates

The November 30, 2026 refresh reconciled the existing reading list with the 334 citation keys emitted by the manuscript build. The catalog keeps older records not cited in that version. [The citation map](../data/survey_citations.json) records all 334 mappings; [Literature Updates](LITERATURE_UPDATES.md) distinguishes subsequent catalog additions from the manuscript bibliography.

The canonical catalog lives on `main`. After editing its JSON metadata, taxonomy and matching BibTeX, run `python3 scripts/build_readme.py` and `python3 scripts/validate.py`. Then run `python3 scripts/sync_pages.py PATH_TO_GH_PAGES_CHECKOUT` and repeat with `--check`. Publish the generated `data.js`, `index.html` and `assets/references.bib` on `gh-pages`; the site and its BibTeX download share the repository inventory.

## Figure selection

The survey project source archive was downloaded from the author's open Overleaf project on 22 October 2026. The archive contains `assets/main_figure.pdf` and `assets/abstract_figure.png`.

**Repository cover (updated 25 October 2026):** `assets/abstract-figure.pdf` is an unchanged copy of the author-supplied `abstract_figure.pdf` from the local Downloads directory (PDF modified 24 October 2026). Its single 1412 × 626 pt page was rendered with Poppler to the 2600 × 1153 px `assets/visual-abstract.png`. This full-bleed landscape image is the README's first figure and links to the source PDF. It has no external white margin and retains the complete artwork.

**Expandable survey framework:** `assets/overview.pdf` is an unchanged copy of `assets/main_figure.pdf` from the project archive. `assets/overview.png` preserves the original 2605 × 1605 px rendering. The inline `assets/overview-cropped.png` trims only its outer white margin to pixel bounds `(259, 62, 2347, 1573)`, retaining the 2088 × 1511 px content. The original PDF remains linked from the expandable figure.

The original image artwork and PDF content were not redesigned or rewritten.

## Presentation reference

[Awesome RSI](https://github.com/lobehub/awesome-rsi) inspired the overview-image placement, navigable contents, topic hierarchy, and linked-paper format. Its README prose, artwork, and paper summaries were not copied into this repository.

## Local validation

`scripts/validate.py` checks citation-key resolution, duplicate IDs and placements, required metadata, source-URL syntax, complete BibTeX/JSON field agreement, generated-file consistency, figure signatures, and repository-local Markdown file and anchor targets. It does not test external URL availability or independently audit the scientific content of the references.

The initial publishing credential permits repository content updates but does not have GitHub's `workflow` scope. The validation workflow is therefore distributed as an optional template in `docs/ci/validate.yml`; automatic GitHub Actions checks are not enabled by this initial publication. The same validation was completed locally before publication.
