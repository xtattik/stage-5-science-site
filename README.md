# Stage 5 Science

A MkDocs Material textbook site for NSW Stage 5 (Years 9-10) science, organised by branch: Skills, Biology, Chemistry, Physics, Earth and Space, plus Resources. Content follows the NESA Science 7-10 Syllabus (2023), Stage 5. Equations are LaTeX rendered by MathJax (with `mhchem` for `\ce{...}`).

The structure (theme, styles, page template, AI study prompt builder, image tool and Cloudflare deploy config) was copied from the Stage 4 site, `xtattik/stage-4-science-site`.

## Setup

Python 3.13 (see `.python-version`). From the repo root on Windows:

```powershell
python -m venv venv
venv\Scripts\python.exe -m pip install -r requirements.txt -r requirements-dev.txt
```

`requirements.txt` is the build/preview set (also what Cloudflare installs); `requirements-dev.txt` adds test and image tooling.

## Preview and build

```powershell
venv\Scripts\python.exe -m mkdocs serve          # live preview at http://127.0.0.1:8000
venv\Scripts\python.exe -m mkdocs build --strict # must exit 0 with no warnings
```

## Tests

```powershell
venv\Scripts\python.exe -m pytest                # image tool tests
node --test tests/prompt-builder.test.mjs        # prompt builder tests
```

## Deploy

Hosted the same way as the Stage 4 site: a Cloudflare **Workers** project with static assets (not Pages), built from GitHub on every push to `main`. `wrangler.jsonc` in the repo root names the Worker `stage-5-science-help` and serves the built `./site` folder.

One-time setup in the Cloudflare dashboard (after the first push to GitHub):

1. **Workers & Pages** > **Create** > **Workers** tab > **Import a repository**, and pick `xtattik/stage-5-science-site`.
2. Project name: `stage-5-science-help`. It must match `name` in `wrangler.jsonc`.
3. Build settings:
    - Build command: `pip install -r requirements.txt && mkdocs build`
    - Deploy command: `npx wrangler deploy`
    - Root directory: leave blank (repo root)
4. If the build picks the wrong Python, add a build variable `PYTHON_VERSION` = `3.13` (matches `.python-version`).
5. **Save and Deploy.** The site appears at https://stage-5-science-help.xtattik.workers.dev/ (the `site_url` in `mkdocs.yml`).

After that, every push to `main` rebuilds and redeploys. To check a build locally first, run `mkdocs build --strict`; a warning there will usually fail the Cloudflare build too.

## Layout

| Path | Purpose |
|---|---|
| `docs/` | The published site (pages at `docs/<branch>/<slug>.md`) |
| `docs/_template/page-template.md` | Template for new topic pages (not built) |
| `docs/stylesheets/`, `docs/javascripts/` | Site CSS, MathJax config and the AI study prompt builder |
| `docs/images/<branch>/<page>/` | Page images |
| `docs/files/` | Downloads (practical report scaffolds, NESA periodic table) |
| `workbooks/` | Source and builder for the printable workbooks (see `workbooks/README.md`) |
| `specs/`, `plans/` | Design spec and implementation plans |
| `tools/`, `tests/` | Image optimiser and tests |
| `mkdocs.yml` | Site configuration and nav |

## Adding a topic page

1. Copy `docs/_template/page-template.md` to `docs/<branch>/<slug>.md` and write the page.
2. Add it to `nav` in `mkdocs.yml` and to the branch's `index.md`.
3. Add a matching focus area (same `code` as the page path) to `docs/javascripts/prompt-builder.js`. The tests check that every topic page has one.
4. Write or extend its workbook in `workbooks/content/`, then build it.

## Syllabus mapping

Each topic page has a closed "Syllabus mapping" box under its title, for teachers. It lists the Stage 5 points that the page covers, with a link to each section. The boxes are left out of the site search.

To change what a page covers, edit `specs/syllabus-map.yaml` and run `python tools/syllabus_boxes.py`. It rewrites the boxes and the full list in [specs/stage-5-syllabus-map.md](specs/stage-5-syllabus-map.md). The tests check that every link goes to a real section, so renaming a heading that the map uses fails until the map is updated.

## Printable workbooks

There is one workbook for each topic rubric. After you change a workbook, a page's key words or a rubric, rebuild:

```powershell
venv\Scripts\python.exe workbooks/build.py                 # every workbook
venv\Scripts\python.exe workbooks/build.py atoms-bonding   # just one
```

It needs Chrome or Edge. Commit the PDFs in `docs/files/workbooks/`, because Cloudflare doesn't build them. The format is in `workbooks/README.md`.

## Keeping images a sensible size

Wide pictures slow pages down, so PNG and JPEG files are kept to 1000 px wide at most. After adding images, run:

```powershell
venv\Scripts\python.exe -m tools.optimise_images --dry-run   # report only, writes nothing
venv\Scripts\python.exe -m tools.optimise_images             # optimise everything under docs/images
```

It shrinks anything wider than `--max-width` (default 1000) keeping the shape, never enlarges, keeps transparency, skips SVGs and animated images, and only replaces a file if the result is smaller. It needs Pillow, which is in `requirements-dev.txt` only.
