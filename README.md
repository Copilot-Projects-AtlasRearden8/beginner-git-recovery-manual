# Beginner Git Recovery Manual

A calm, practical guide to undoing common Git mistakes safely, using branches, and opening pull requests—even when you are building alone.

The manual is written for people who want to understand what a command will do before they run it. It favors small, inspectable steps and local-first workflows over clever shortcuts.

**By Asdale Dynamics, LLC.**

## Start here

- Read the [safety-first checklist](docs/01-safety-first.md) before changing history.
- Use [undoing changes](docs/02-undoing-changes.md) to choose the right recovery for your situation.
- Follow the [branch workflow](docs/03-branches.md) to keep experiments separate.
- Use [pull requests](docs/04-pull-requests.md) to review and merge your own work.
- Keep the [recovery recipes](docs/05-recovery-recipes.md) and [glossary](docs/06-glossary.md) nearby.
- Prefer the [HTML guide](site/index.html) for a browsable, phone-friendly version.

## Read or run locally

Markdown files are readable in any text editor or on GitHub. The HTML site has no build step or external dependencies. Open `site/index.html` in a browser, or serve it locally:

```sh
python3 -m http.server 8000 --directory site
```

Then visit `http://localhost:8000`. Stop the server with Ctrl+C.

Check the site’s local links and basic HTML structure with:

```sh
python3 scripts/check_site.py
```

## Scope and safety

Git recovery is not a substitute for a backup. Before a risky change, make a copy of important uncommitted work or create a clearly named safety branch. If a command’s effect is unclear, stop and inspect `git status` and `git log` instead of guessing. Commands that rewrite shared history need extra care; this guide explains safer alternatives.

This guide covers ordinary Git use. It does not cover repository administration, credential recovery, or advanced recovery of corrupted repositories.

## License

This project is available under the MIT License. See [LICENSE](LICENSE).
