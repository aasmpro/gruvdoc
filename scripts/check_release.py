"""Run the same build and packaging checks locally and in GitHub preflight."""

import argparse
import os
import shutil
import sys
import tempfile
from pathlib import Path

from release_support import (
    PYTHONS,
    TWINE,
    UV,
    ReleaseError,
    Runner,
    check_versions,
    require_clean,
    verify_distributions,
    write_json,
)


def verify(runner, pythons=PYTHONS, output=None, *, clean=True):
    root = runner.root
    if clean:
        require_clean(runner)
    head = runner.git("rev-parse", "HEAD")
    version = check_versions(root)
    if runner.run("uv", "--version").split()[1] != UV:
        raise ReleaseError(f"Release checks require uv {UV}.")
    constraints = root / "scripts/release-build-constraints.txt"
    with tempfile.TemporaryDirectory(prefix="deltadocs-check-") as temporary:
        work = Path(temporary)
        for python in pythons:
            print(f"Checking Python {python}", flush=True)
            environment = work / f"env-{python}"
            env = dict(
                os.environ,
                UV_PROJECT_ENVIRONMENT=str(environment),
                UV_PYTHON=python,
                PYTHONNOUSERSITE="1",
            )
            # Never inherit a user PYTHONPATH into isolated package checks.
            env.pop("PYTHONPATH", None)
            env.pop("VIRTUAL_ENV", None)
            runner.run("uv", "sync", "--locked", "--python", python, env=env)
            runner.run(
                "uv",
                "run",
                "--locked",
                "--python",
                python,
                "python",
                "-m",
                "unittest",
                "discover",
                "-s",
                "tests",
                "-v",
                env=env,
                live=True,
            )
            runner.run(
                "uv",
                "run",
                "--locked",
                "--python",
                python,
                "deltadocs",
                "build",
                "--strict",
                env=env,
                live=True,
            )
            distributions = work / f"dist-{python}"
            runner.run(
                "uv",
                "build",
                "--no-sources",
                "--sdist",
                "--wheel",
                "--python",
                python,
                "--build-constraint",
                constraints,
                "--out-dir",
                distributions,
                env=env,
            )
            hashes = verify_distributions(distributions, version)
            runner.run(
                "uv",
                "tool",
                "run",
                "--python",
                python,
                "--from",
                f"twine=={TWINE}",
                "twine",
                "check",
                "--strict",
                *(distributions / name for name in sorted(hashes)),
                env=env,
            )
            sdist = next(distributions.glob("*.tar.gz"))
            rebuilt = work / f"rebuilt-{python}"
            runner.run(
                "uv",
                "build",
                sdist,
                "--wheel",
                "--no-sources",
                "--python",
                python,
                "--build-constraint",
                constraints,
                "--out-dir",
                rebuilt,
                env=env,
            )
            for label, wheel in (
                ("wheel", next(distributions.glob("*.whl"))),
                ("sdist", next(rebuilt.glob("*.whl"))),
            ):
                venv = work / f"{label}-{python}"
                runner.run("uv", "venv", "--python", python, venv, env=env)
                interpreter = venv / "bin/python"
                # Install runtime requirements from the same lock as the checkout.
                requirements = work / f"requirements-{python}.txt"
                runner.run(
                    "uv",
                    "export",
                    "--locked",
                    "--no-dev",
                    "--no-emit-project",
                    "--format",
                    "requirements-txt",
                    "--output-file",
                    requirements,
                    env=env,
                )
                runner.run(
                    "uv",
                    "pip",
                    "install",
                    "--python",
                    interpreter,
                    "-r",
                    requirements,
                    wheel,
                    env=env,
                )
                runner.run(
                    interpreter,
                    root / "tests/smoke_wheel.py",
                    cwd=work,
                    env=env,
                    live=True,
                )
            if output is not None and python == pythons[-1]:
                output = Path(output)
                if output.exists() and any(output.iterdir()):
                    raise ReleaseError(f"Artifact output must be empty: {output}")
                output.mkdir(parents=True, exist_ok=True)
                for name in hashes:
                    shutil.copy2(distributions / name, output / name)
                write_json(
                    output / "manifest.json",
                    {
                        "format": 1,
                        "version": version,
                        "sha": head,
                        "files": hashes,
                        "repository": os.environ.get("GITHUB_REPOSITORY"),
                        "run_id": os.environ.get("GITHUB_RUN_ID"),
                        "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
                    },
                )
    if runner.git("rev-parse", "HEAD") != head:
        raise ReleaseError("HEAD changed while checks were running.")
    if clean:
        require_clean(runner)
    print(f"All release checks passed for {version} at {head}.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--python", choices=PYTHONS, action="append")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    try:
        verify(Runner(root), tuple(args.python or PYTHONS), args.output)
    except (ReleaseError, OSError, ValueError) as error:
        print(f"Release checks stopped: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
