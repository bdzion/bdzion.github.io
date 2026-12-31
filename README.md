# Md Bodrud-Doza, PhD

Academic website of a Postdoctoral Scholar at the University of Guelph. REAL Decision Lab is a developing research program connecting agricultural landscapes, water quality, and environmental decisions.

[Visit the website](https://bdzion.github.io/) · [Research](https://bdzion.github.io/research.html) · [Publications](https://bdzion.github.io/publications.html) · [Teaching](https://bdzion.github.io/teaching.html) · [Academic CV](https://bdzion.github.io/cv.html)

## Faculty-recruitment structure (November 2026)

Primary navigation is Research · Publications · Teaching · CV · Contact; the name links to Home. Case studies, Experience and Collaboration are linked from the footer and from within pages. The former Research journey page was merged into Publications in December 2026; its old address redirects there.

- `index.qmd` introduces the research, shows a field-level finding from Medway Creek, and links to current projects, selected papers, teaching, professional experience and public writing.
- `research.qmd`: three pillars, the Observe → Understand → Plan → Decide & Learn framework, a status ledger (published / active / submitted / developing) and a five-year plan.
- `projects.qmd`: four case studies (published PhD research, the active Healthy Lake Huron project, food-system stress testing, and a future research plan).
- `teaching.qmd`: philosophy, courses supported as a Graduate Teaching Assistant, student-feedback evidence, courses I can teach, mentoring.
- `_includes/record-summary.html` is generated from `publications.json` and `scholar-metrics.json` for the Publications and CV pages. The career timeline is on Experience.

`scripts/check_site.py` now also requires the primary navigation on every page, the section anchors other pages link to, four to eight featured publications, and a set of accuracy statements (for example that REAL Decision Lab is a developing program, that Healthy Lake Huron outputs are planned, and that the teaching role was Graduate Teaching Assistant). If you change one of those statements because the facts changed, update the matching phrase in `required_text` in the same pull request. See maintenance guide section U.

The active Mitacs Accelerate project works with Healthy Lake Huron partners; Ausable Bayfield Conservation Authority (ABCA) is the formal Mitacs partner. Earth observation, GeoAI, and food-system resilience are developing research directions.

Start with [MAINTENANCE_GUIDE.md](MAINTENANCE_GUIDE.md) for beginner-friendly editing, publication cards, photos, status wording, checks, deployment, and rollback instructions.

Live site: https://bdzion.github.io

## Edit the website

Each page is a separate Quarto Markdown file. Edit text in `index.qmd`, `research.qmd`, `projects.qmd`, `teaching.qmd`, `experience.qmd`, `publications.qmd`, `cv.qmd`, `collaboration.qmd`, or `contact.qmd`. Navigation, site metadata, and footer links are in `_quarto.yml`; colours, spacing, and responsive layout are in `styles.css`.

You can edit these files directly on GitHub. Use a new branch and pull request for every edit. Review the passing build before merging; merging to `main` publishes automatically. Pull requests build and check without deploying.

## Add a publication

Edit `publications.json`, the single source for the publication page and homepage featured papers. Copy an existing object and give it a unique `id`. Supply the citation, category, year (or `null`), DOI (or `null`), URL (or `null`), `first_authored`, `featured`, and `topics`. For featured entries also supply a `title`; optional `journal`, `contribution`, and `display_tags` improve the compact cards. Use exact publication metadata and DOI links, and do not invent missing fields.

Categories follow the supplied CV: First-Authored Articles, Co-Authored Articles, Book Chapters, Working Papers, Conference Abstracts, Technical Reports and Policy Contributions, Policy Brief, and Selected Public and Policy Writing. Topic tags are editorial browsing aids based on the supplied titles, not claims that every tagged paper uses each method. Earth observation and GeoAI remain developing directions.

`python scripts/render_publications.py` regenerates the HTML includes. Quarto runs this automatically before every render, so do not edit the generated publication includes directly. Entries remain readable when JavaScript is disabled; JavaScript adds search and topic/authorship/year/category/view filters. Exact totals are not used as profile metrics.

## Replace or update the CV

The manually reviewed `assets/Md_Bodrud_Doza_Academic_CV.pdf` is the canonical download. It was replaced on 31 December 2026 by a ten-page version, together with a three-page `assets/Md_Bodrud_Doza_Short_CV.pdf` and a two-page `assets/Md_Bodrud_Doza_Resume.pdf`. When a fact changes, update all three. Update the master document outside the repository, export/review every page, then replace the PDF through a pull request. Update the web summaries and `publications.json` separately when facts change; Quarto does not regenerate the CV.

The stale `assets/cv-content.json` was removed. `scripts/build_cv.py` is a retired entry point that stops without writing a file, preventing accidental replacement of the final PDF. See maintenance guide section J. No PDF-generation library is needed.

Never upload a private CV, home address, phone number, immigration or family details, or referee contacts. The photo policy covers the portrait, field monitoring site, research journey and one professional consultation photograph on Experience. Audit text, links, metadata, and embedded content before publishing. Only institutional contact details belong on this site. Original Word documents are deliberately excluded from this repository.

## Replace photos or add research projects

The portrait is `assets/portrait.webp`; the social-sharing image is `assets/social-preview.png`. Use compressed derivatives with EXIF metadata removed. Update image alt text and size attributes when replacing them. Add research project text to `research.qmd`, with a clear distinction between completed work and developing ideas. Do not imply the REAL Decision Lab is a staffed established lab. Follow the image policy in `scripts/check_site.py` and replace the existing derivative when a photo needs updating. Do not upload sensitive datasets.

## Preview locally

Install Python 3 and Quarto 1.10.19, then from this folder:

```sh
quarto preview
```

To build and check:

```sh
quarto render
python -m unittest discover -s tests
python scripts/check_site.py
```

The publication renderer and site checker use only the Python standard library. The canonical CV is a separately reviewed upload. The rendered `_site/` directory and Quarto cache are ignored by Git.

## Deployment

`.github/workflows/publish.yml` renders on GitHub Actions, checks local links and document structure, uploads `_site`, and deploys through the official GitHub Pages action. Repository Settings → Pages → Source must be **GitHub Actions**. No personal access token or extra secret is required. The deployment job requests only `pages: write` and `id-token: write`; repository content is read-only in the workflow. Check the Actions tab for progress or failures. A successful deployment publishes https://bdzion.github.io.

## Custom domain later

First obtain a domain and configure its DNS using GitHub's current custom-domain documentation. Add it in Settings → Pages → Custom domain, update `website.site-url` in `_quarto.yml`, and ensure HTTPS is enabled. If using a `CNAME` file, add it as a project resource. See https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site.

## Content conventions

The supplied Website Content document controlled the public wording and research framing. The public academic CV supplied the historical record. The postdoctoral appointment begins September 2026, as confirmed by the owner. Citation figures come from `scholar-metrics.json` and always appear with their source and date. The site uses Canadian prose conventions while preserving published titles. There is no analytics or tracking code and no third-party font dependency. This is a personal research website and does not use official university branding.

## Research and teaching content

The Research tab leads to the REAL Decision Lab research-program page. `updates.json` supplies the dated homepage Updates list through `scripts/render_updates.py`. The current Mitacs project was confirmed active by the owner; the CPRA direction remains submitted. Teaching philosophy, supported courses, evaluation evidence and teaching interests are on the Teaching page; Experience keeps a short summary and the `#teaching-and-mentoring` anchor. The journey derivative is `assets/images/journey/research-journey.webp`, from `ResearchJourney - only.jpg`. One professional consultation photograph appears in Experience as `assets/images/experience/leadership-consultation.webp`. See the maintenance guide for updating areas, the return loop, project status, Updates, teaching, and the journey photo.

## Academic website refinement

The Research page uses OBSERVE → UNDERSTAND → PLAN → DECIDE & LEARN, with a five-step adaptive return loop. Its "Status of the work" ledger (`#current-and-developing-projects`) has four groups: Completed · published, Active · funded, Submitted · decision pending, and Developing ideas. It replaced the earlier five project cards in the November 2026 redesign. `updates.json` retains news records; the renderer displays the three newest items after excluding journal articles. Experience groups academic/applied research and climate/development/leadership, with teaching kept on the same page. Featured publication cards retain exact titles and show journal/year before the contribution. The web CV is a concise overview with one main download button. The publication system and Quarto/GitHub Pages architecture are preserved. Shared links use a landscape preview and page-specific search metadata; deployment is restricted to the main branch.

The publication timeline uses journal articles and book chapters for its overlapping domain bands, followed by selected DOI-linked milestones. The complete record and filters still include all output categories. Featured contributions explain the studies' findings or methods without changing formal titles/citations. The supplied lab logo appears only beside the Research Lab name. Collaboration has compact section shortcuts and concise proposal wording.

Main protection was absent when checked on 9 October 2026. The GitHub connection cannot administer rules. Follow maintenance guide section T to require PRs and the `build` check and disable force pushes/deletion; repository visibility is unchanged.
