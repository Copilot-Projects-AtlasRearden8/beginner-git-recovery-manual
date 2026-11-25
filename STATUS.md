# Project status

## What was built

- A six-chapter Markdown manual in `docs/` covering safe recovery, undoing changes, branches, pull requests, common recovery recipes, and Git terms.
- A responsive, accessible, dependency-free HTML guide in `site/`, with matching recovery guidance and a compact branch and PR workflow.
- A README, MIT License, and a small Python checker for the static site's local links and basic document structure.

## How to run

Open `site/index.html` directly, or serve the site from the project root:

```sh
python3 -m http.server 8000 --directory site
```

Visit `http://localhost:8000` and stop the server with Ctrl+C. Run the site check from the project root:

```sh
python3 scripts/check_site.py
```

## Verification

- `python3 scripts/check_site.py` — passed; document title, language, main landmark, and local page/asset links are present.
- Local HTTP smoke test — passed; the guide and stylesheet were served successfully.
- License requirement — passed; the exact copyright line appears once in `LICENSE`.
- Workflow-file check — passed; no `.github/workflows` directory or files were added.

## Known gaps

- The HTML guide is a concise single-page companion; the Markdown chapters contain the fuller explanations and recipes.
- Validation is local and structural. No external HTML validator, browser compatibility matrix, or hosted GitHub pull-request exercise was run.
- Git hosting interfaces and repository conventions vary; adapt branch names and merge choices to the repository in use.
