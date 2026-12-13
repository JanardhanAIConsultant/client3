# client3

- Python 3.12. Use only `from cohort_platform import ...`; never internal modules.
- Custom behaviour lives in app/ and config/. Do not copy or edit platform source.
- Upgrade by changing the pinned version and wheel URL, running `uv lock`, and opening a PR.
- Review dependency and lock-file changes carefully. No credentials in the repo.
