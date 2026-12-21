# Contributing

Open an issue with a synthetic prompt, requested language and expected behavior. For behavior changes add a regression case and try a nearby request that should not activate the skill. See [evaluation](tests/REPORT.md).

Run `python tests/check.py` with Python 3.10+ from the repository root. Preview the static site with `python -m http.server 8000 --directory docs --bind 127.0.0.1`. Test both translations and keyboard navigation. Update both READMEs for user-facing changes. Keep identifying information out of examples and screenshots.
