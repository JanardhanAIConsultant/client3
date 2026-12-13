# client3

- Python 3.12. This app runs the Cohort platform itself, from released packages.
- Use only `from cohort_platform import ...` and `@cohort/ui`; never internal modules.
- Custom behaviour lives in app/, web/src/ and config/. Do not copy or edit platform source.
- Upgrade both release URLs (pyproject.toml and web/package.json) together, then update both
  lock files and open a PR.
- Review dependency and lock-file changes carefully. No credentials in the repo.
