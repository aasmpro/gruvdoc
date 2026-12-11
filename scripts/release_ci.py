"""Keep the existing Pages publication gate independent of local release checks."""

import argparse
import sys
from pathlib import Path

from release_support import GitHub, ReleaseError, Runner, project_version


def pages_allowed(github, root, tag=None):
    version = project_version(root)
    expected = f"v{version}"
    if tag is not None and tag != expected:
        raise ReleaseError(f"Pages release tag must equal {expected}.")
    release = github.release(expected)
    return bool(release and not release["draft"] and not release["prerelease"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("pages-gate",))
    parser.add_argument("--repository", required=True)
    parser.add_argument("--tag")
    args = parser.parse_args()
    runner = Runner(Path(__file__).resolve().parents[1])
    try:
        github = GitHub(runner, args.repository)
        print("allowed=" + str(pages_allowed(github, runner.root, args.tag)).lower())
    except (ReleaseError, OSError, ValueError, KeyError) as error:
        print(f"Pages gate stopped: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
