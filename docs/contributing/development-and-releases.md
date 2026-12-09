---
icon: lucide/code-2
---

# Development and releases

From the repository root:

```sh
uv sync --locked
uv run python -m unittest discover -s tests -v
uv run deltadocs build --strict
uv build --no-sources
```

Run `tests/smoke_wheel.py` with the Python interpreter of an isolated environment containing the built wheel. It checks packaged resources and builds sites outside the source checkout.

The Pages workflow checks Python 3.11 and 3.14, builds pull requests, and deploys the default branch. Commit the project and lockfile, select GitHub Actions as the Pages source, and configure the published URL.

The repository-only publishing workflow runs on a published GitHub Release. Its tag must equal `v` plus the package version. Configure PyPI Trusted Publishing for the repository, `publish.yml`, and the `pypi` environment. Configure required environment reviewers if release approval is needed. The workflow tests, builds the site and distributions, smoke-tests the wheel, and uploads through Trusted Publishing. It is not included in workflow exports.
