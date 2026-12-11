"""Repository-only release primitives. No installed DeltaDocs dependency."""

import json
import re
import subprocess
import tarfile
import threading
import tomllib
import zipfile
from contextlib import contextmanager
from email.parser import BytesParser
from hashlib import sha256
from pathlib import Path

UV = "0.13.12"
CLIFF = "2.14.2"
TWINE = "7.0.0"
PYTHONS = ("3.11", "3.14")
SKILL = Path("src/deltadocs/resources/skills/deltadocs")
LOCAL_SKILL = Path(".agents/skills/deltadocs")
CHANGELOG = Path("docs/contributing/changelog.md")
MARKER = ".deltadocs-skill.json"


class ReleaseError(RuntimeError):
    """An actionable release failure; callers must preserve completed stages."""


class Runner:
    def __init__(self, root, log=None, *, verbose=True, label=None):
        self.root = Path(root)
        self.log = log
        self.verbose = verbose
        self.prefix = f"[{label}] " if label else ""

    def run(self, *args, cwd=None, env=None, input=None, live=False):
        if self.verbose:
            print(self.prefix + "+ " + " ".join(map(str, args)), flush=True)
        if live:
            if self.log:
                with Path(self.log).open("a") as log:
                    log.write("+ " + " ".join(map(str, args)) + "\n")
            return self.stream(args, cwd=cwd, env=env)
        result = subprocess.run(
            list(map(str, args)),
            check=False,
            cwd=cwd or self.root,
            env=env,
            # Validation commands must never inherit the maintainer's terminal.
            input="" if input is None else input,
            text=True,
            capture_output=True,
        )
        output = result.stdout + result.stderr
        if self.log:
            with Path(self.log).open("a") as log:
                log.write("+ " + " ".join(map(str, args)) + "\n" + output + "\n")
        if self.verbose and output:
            for line in output.splitlines():
                print(self.prefix + line, flush=True)
        if result.returncode:
            raise self.failure(args, result.returncode, output)
        return result.stdout.strip()

    def stream(self, args, *, cwd=None, env=None):
        output = [[], []]
        with subprocess.Popen(
            list(map(str, args)),
            cwd=cwd or self.root,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        ) as process:

            def read(stream, index):
                for line in stream:
                    output[index].append(line)
                    if self.verbose:
                        print(self.prefix + line, end="", flush=True)
                    if self.log:
                        with Path(self.log).open("a") as log:
                            log.write(line)
                stream.close()

            threads = [
                threading.Thread(target=read, args=(stream, index))
                for index, stream in enumerate((process.stdout, process.stderr))
            ]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join()
            code = process.wait()
        if code:
            raise self.failure(args, code, "".join(output[0] + output[1]))
        return "".join(output[0]).strip()

    def failure(self, args, code, output):
        message = f"Command failed ({code}): {' '.join(map(str, args))}"
        if self.verbose or not self.log:
            message += "\n" + output
        return ReleaseError(message)

    def git(self, *args):
        return self.run("git", *args)


def semver(value):
    value = value.removeprefix("v")
    if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", value):
        raise ReleaseError("Use stable MAJOR.MINOR.PATCH, optionally prefixed with v.")
    return tuple(map(int, value.split(".")))


def project_version(root):
    return tomllib.loads((Path(root) / "pyproject.toml").read_text())["project"][
        "version"
    ]


def write_json(path, value):
    path = Path(path)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def payload(root):
    source = Path(root) / SKILL
    return {
        p.relative_to(source).as_posix(): p.read_bytes()
        for p in sorted(source.rglob("*"))
        if p.is_file()
    }


def skill_manifest(content, version):
    return {
        "format": 1,
        "name": "deltadocs",
        "source": "deltadocs-python",
        "skill_version": version,
        "deltadocs_version": version,
        "hashes": {name: sha256(data).hexdigest() for name, data in content.items()},
    }


def refresh_skill(root, version):
    """Only this repository's reviewed, generated copy may be replaced."""
    root = Path(root)
    target = root / LOCAL_SKILL
    for path in (root / ".agents", root / ".agents/skills", target):
        if path.is_symlink():
            raise ReleaseError(f"Refusing symlink skill destination: {path}")
    if any(p.is_symlink() for p in target.rglob("*")):
        raise ReleaseError("Generated local skill contains symlinks; inspect it first.")
    content = payload(root)
    old = target / MARKER
    if old.exists():
        for name in json.loads(old.read_text())["hashes"]:
            if name not in content:
                path = Path(name)
                if path.is_absolute() or ".." in path.parts:
                    raise ReleaseError("Unsafe path in local skill manifest.")
                (target / path).unlink(missing_ok=True)
    for name, data in content.items():
        path = target / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    write_json(target / MARKER, skill_manifest(content, version))


def check_versions(root):
    root = Path(root)
    version = project_version(root)
    semver(version)
    locked = tomllib.loads((root / "uv.lock").read_text())
    own = [p for p in locked["package"] if p["name"] == "deltadocs"]
    if len(own) != 1 or own[0]["version"] != version:
        raise ReleaseError("Package version and uv.lock disagree.")
    text = (root / SKILL / "SKILL.md").read_text()
    for key in ("version", "deltadocs-version"):
        if not re.search(rf'^  {key}: "{re.escape(version)}"$', text, re.MULTILINE):
            raise ReleaseError(
                f"Skill metadata {key} must equal package version {version}."
            )
    if f"Bundled for DeltaDocs {version} with " not in text:
        raise ReleaseError("Skill compatibility version is stale.")
    content = payload(root)
    local = root / LOCAL_SKILL
    if json.loads((local / MARKER).read_text()) != skill_manifest(content, version):
        raise ReleaseError(
            "Local skill manifest is stale; regenerate the repository copy."
        )
    for name, data in content.items():
        if (local / name).read_bytes() != data:
            raise ReleaseError(f"Local skill differs from bundled source: {name}")
    return version


@contextmanager
def release_lock(directory):
    """An advisory OS lock is released even after an interrupted process."""
    import fcntl

    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / "lock").open("w") as stream:
        try:
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            raise ReleaseError(
                "Another release command is running in this checkout."
            ) from error
        try:
            yield
        finally:
            fcntl.flock(stream, fcntl.LOCK_UN)


def verify_distributions(directory, version):
    directory = Path(directory)
    wheel = list(directory.glob("*.whl"))
    sdist = list(directory.glob("*.tar.gz"))
    if len(wheel) != 1 or len(sdist) != 1:
        raise ReleaseError("Expected exactly one wheel and one source distribution.")
    with zipfile.ZipFile(wheel[0]) as archive:
        names = [
            name for name in archive.namelist() if name.endswith(".dist-info/METADATA")
        ]
        if len(names) != 1:
            raise ReleaseError("Wheel has ambiguous package metadata.")
        metadata = BytesParser().parsebytes(archive.read(names[0]))
    with tarfile.open(sdist[0]) as archive:
        names = [
            m
            for m in archive.getmembers()
            if len(Path(m.name).parts) == 2 and m.name.endswith("/PKG-INFO")
        ]
        if len(names) != 1:
            raise ReleaseError("Source distribution has ambiguous package metadata.")
        stream = archive.extractfile(names[0])
        if stream is None:
            raise ReleaseError("Missing source distribution metadata.")
        with stream:
            source_metadata = BytesParser().parsebytes(stream.read())
    for info in (metadata, source_metadata):
        if info["Name"] != "deltadocs" or info["Version"] != version:
            raise ReleaseError("Distribution package name/version mismatch.")
    return {p.name: digest(p) for p in (wheel[0], sdist[0])}


class GitHub:
    def __init__(self, runner, repository):
        self.runner, self.repository = runner, repository

    def api(self, path, *, method="GET", fields=None):
        args = [
            "gh",
            "api",
            "--hostname",
            "github.com",
            "-X",
            method,
            f"repos/{self.repository}/{path}".rstrip("/"),
        ]
        for key, value in (fields or {}).items():
            args += ["-f", f"{key}={value}"]
        # Inspect the status, not arbitrary stderr text, to distinguish a 404.
        text = self.runner.run(*args, "--include")
        _, _, body = text.partition("\n\n")
        # gh exits nonzero on HTTP errors; use a separate helper for optional GETs.
        return json.loads(body) if body.strip() else None

    def optional(self, path):
        # --silent suppresses the response; query with --include and --jq is not
        # suitable for 404s. Capture the typed HTTP status from gh's response.
        result = subprocess.run(
            [
                "gh",
                "api",
                "--hostname",
                "github.com",
                "--include",
                f"repos/{self.repository}/{path}".rstrip("/"),
            ],
            check=False,
            cwd=self.runner.root,
            text=True,
            capture_output=True,
        )
        headers, _, body = result.stdout.partition("\n\n")
        status = headers.splitlines()[0] if headers else ""
        if re.match(r"HTTP/\S+ 404\b", status):
            return None
        if result.returncode:
            raise ReleaseError(f"GitHub request failed for {path}: {result.stderr}")
        return json.loads(body)

    def release(self, tag):
        release = self.optional(f"releases/tags/{tag}")
        if release is not None:
            return release
        # GitHub's by-tag endpoint only exposes published releases. The list
        # endpoint also exposes drafts to the authenticated maintainer.
        page = 1
        while True:
            releases = self.api(f"releases?per_page=100&page={page}")
            matches = [item for item in releases if item["tag_name"] == tag]
            if len(matches) > 1:
                raise ReleaseError(
                    f"Multiple releases match {tag}; inspect them before continuing."
                )
            if matches:
                return matches[0]
            if len(releases) < 100:
                return None
            page += 1
