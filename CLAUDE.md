# client3

- Python 3.12. This app runs the Cohort platform itself, from the source in platform/.
- Use only `from cohort_platform import ...` and `@cohort/ui`; never internal modules.
- Custom behaviour lives in app/, web/src/ and config/. Never edit platform/: CI compares it with the release.
- Upgrade by replacing platform/ with `scripts/sync_platform.py` from the platform repo, then
  update both lock files and open a PR.
- Review dependency and lock-file changes carefully. No credentials in the repo.
