"""CI transverse rules."""

from __future__ import annotations

import re
from pathlib import Path

from intendant.core.repo import Repo
from intendant.core.rule import CheckResult, Rule


class CI001CIWorkflow(Rule):
    id = "CI001"
    title = ".github/workflows/ contains at least one CI workflow"
    severity = "required"
    stacks = ("*",)
    handbook_ref = "docs/handbook/03-ci.md#ci001"
    template_ref = "templates/github/ci.yml"

    def check(self, repo: Repo) -> CheckResult:
        wf_dir = repo.path / ".github" / "workflows"
        if not wf_dir.is_dir():
            return CheckResult(
                passing=False,
                evidence=".github/workflows/ directory not found",
            )
        workflows = list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml"))
        if not workflows:
            return CheckResult(
                passing=False,
                evidence=".github/workflows/ exists but contains no workflow YAML files",
            )
        return CheckResult(passing=True)


class CI003CommitMessageValidation(Rule):
    id = "CI003"
    title = "CI validates commit messages (conventional commits)"
    severity = "required"
    stacks = ("*",)
    handbook_ref = "docs/handbook/03-ci.md#ci003"
    adr_ref = "0004-conventional-commits-strict"

    def check(self, repo: Repo) -> CheckResult:
        wf_dir = repo.path / ".github" / "workflows"
        if not wf_dir.is_dir():
            return CheckResult(
                passing=True,
                skipped=True,
                evidence="no .github/workflows/ directory (covered by CI001)",
            )
        contents = "\n".join(p.read_text(errors="replace") for p in wf_dir.glob("*.yml"))
        contents += "\n".join(p.read_text(errors="replace") for p in wf_dir.glob("*.yaml"))
        markers = ("cz check", "commitizen-action", "commitlint", "wagoid/commitlint")
        if any(m in contents for m in markers):
            return CheckResult(passing=True, evidence="commit-message validation step found in CI")
        return CheckResult(
            passing=False,
            evidence="no commit-message validation step found in any CI workflow",
        )


# Markers that configure caching by their mere presence — either dedicated
# cache actions or setup-* actions whose cache is on by default. Each is
# documented; we only list ones that genuinely cache without an extra input.
_CACHE_MARKERS = (
    "enable-cache",  # astral-sh/setup-uv, oven-sh/setup-bun, … with caching turned on
    "actions/cache",  # the canonical low-level GitHub Actions cache
    "actions/setup-go",  # Go module + build cache (on by default since v4)
    "gradle/actions/setup-gradle",  # caches the Gradle user home by default
    "Swatinem/rust-cache",  # the de-facto standard cargo registry + target cache
    "mozilla-actions/sccache-action",  # sccache shared compilation cache
)

# Setup actions such as actions/setup-python, setup-node, setup-java and
# setup-dotnet only cache when given an explicit `cache:` input — their bare
# presence is NOT a cache signal. Match an actual `cache:` mapping key whose
# value is non-empty and not a disabled sentinel (false / none / null / ~ /
# no / off / 0 / empty), so `cache: pip` counts but `cache: false` does not.
_CACHE_INPUT_RE = re.compile(
    r"""^[ \t]*cache:[ \t]*
        (?!
            (?:false|none|null|no|off|0|~)\s*(?:\#.*)?$  # cache: false / none / ~ / …
            |['"]{2}\s*(?:\#.*)?$                        # cache: '' or ""
            |\s*(?:\#.*)?$                               # cache: (empty / block follows)
        )
        \S
    """,
    re.MULTILINE | re.VERBOSE,
)


class CI004CacheConfigured(Rule):
    id = "CI004"
    title = (
        "at least one workflow configures caching"
        " (enable-cache / actions/cache / a non-disabled cache: input)"
    )
    severity = "recommended"
    stacks = ("*",)
    handbook_ref = "docs/handbook/03-ci.md#ci004"

    def check(self, repo: Repo) -> CheckResult:
        wf_dir = repo.path / ".github" / "workflows"
        if not wf_dir.is_dir():
            return CheckResult(passing=True, evidence="no .github/workflows/ directory — skip")
        workflows = list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml"))
        for wf in workflows:
            text = wf.read_text()
            if any(marker in text for marker in _CACHE_MARKERS) or _CACHE_INPUT_RE.search(text):
                return CheckResult(passing=True)
        return CheckResult(
            passing=False,
            evidence=(
                "no workflow configures caching (looked for enable-cache, actions/cache,"
                " setup-go / setup-gradle, Swatinem/rust-cache, sccache, or a non-disabled"
                " cache: input)"
            ),
        )


# `uses:` reference — capture everything up to whitespace or an inline comment.
_USES_RE = re.compile(r"^\s*-?\s*uses:\s*[\"']?([^\s\"'#]+)", re.MULTILINE)
_FULL_SHA_RE = re.compile(r"^[0-9a-f]{40}$")


class CI005ActionsPinnedToSHA(Rule):
    id = "CI005"
    title = "GitHub Actions pinned to full commit SHAs"
    severity = "required"
    stacks = ("*",)
    handbook_ref = "docs/handbook/03-ci.md#ci005"

    def check(self, repo: Repo) -> CheckResult:
        wf_dir = repo.path / ".github" / "workflows"
        if not wf_dir.is_dir():
            return CheckResult(
                passing=True,
                skipped=True,
                evidence="no .github/workflows/ directory (covered by CI001)",
            )
        offenders: list[str] = []
        workflows = sorted(wf_dir.glob("*.yml")) + sorted(wf_dir.glob("*.yaml"))
        for wf in workflows:
            text = wf.read_text(errors="replace")
            for ref in _USES_RE.findall(text):
                # Local composite actions and docker images are out of scope:
                # they are not fetched from a mutable git tag.
                if ref.startswith(("./", "docker://")):
                    continue
                _, _, version = ref.rpartition("@")
                if not _FULL_SHA_RE.match(version):
                    offenders.append(f"{wf.name}: {ref}")
        if offenders:
            return CheckResult(
                passing=False,
                evidence=(
                    f"{len(offenders)} action ref(s) not pinned to a commit SHA: "
                    f"{offenders[:5]} (pin with `uses: owner/repo@<sha>  # vX.Y.Z`)"
                ),
            )
        return CheckResult(passing=True, evidence="all action refs pinned to commit SHAs")


# A job that runs on a macOS runner, directly or through an `os:` matrix entry.
_MACOS_JOB_RE = re.compile(r"^\s*(?:runs-on|os):.*\bmacos", re.MULTILINE | re.IGNORECASE)
_EDITED_TRIGGER_RE = re.compile(r"^\s*types:.*\bedited\b", re.MULTILINE)
# Workflows triggered by pushes or pull requests (release-only or scheduled workflows are
# out of scope), and path filters that already restrict when a workflow runs.
_PUSH_OR_PR_TRIGGER_RE = re.compile(
    r"^\s*(?:pull_request|push)\s*:|^on:.*\b(?:pull_request|push)\b", re.MULTILINE
)
_PATHS_FILTER_RE = re.compile(r"^\s*paths(?:-ignore)?\s*:", re.MULTILINE)


def _macos_workflows(repo: Repo) -> list[Path]:
    """Workflows with macOS jobs that run on every push or pull request."""
    wf_dir = repo.path / ".github" / "workflows"
    found: list[Path] = []
    for wf in sorted(wf_dir.glob("*.yml")) + sorted(wf_dir.glob("*.yaml")):
        text = wf.read_text(errors="replace")
        if (
            _MACOS_JOB_RE.search(text)
            and _PUSH_OR_PR_TRIGGER_RE.search(text)
            and not _PATHS_FILTER_RE.search(text)
        ):
            found.append(wf)
    return found


class CI006MacOSJobsGated(Rule):
    id = "CI006"
    title = (
        "macOS CI jobs run only where they add signal (plan gate, concurrency, no re-run on edits)"
    )
    severity = "recommended"
    stacks = ("*",)
    handbook_ref = "docs/handbook/03-ci.md#ci006"
    template_ref = "templates/swift/.github/workflows/ci.yml.template"

    def check(self, repo: Repo) -> CheckResult:
        wf_dir = repo.path / ".github" / "workflows"
        if not wf_dir.is_dir():
            return CheckResult(
                passing=True,
                skipped=True,
                evidence="no .github/workflows/ directory (covered by CI001)",
            )
        problems: list[str] = []
        workflows = _macos_workflows(repo)
        for wf in workflows:
            text = wf.read_text(errors="replace")
            missing: list[str] = []
            if "needs.plan.outputs" not in text:
                missing.append("a plan job gating the macOS jobs (needs.plan.outputs.run_tests)")
            if not re.search(r"^concurrency:", text, re.MULTILINE):
                missing.append("a top-level concurrency group")
            if _EDITED_TRIGGER_RE.search(text):
                missing.append(
                    "drop the `edited` trigger (PR title/body edits re-run the macOS jobs)"
                )
            if missing:
                problems.append(f"{wf.name}: {'; '.join(missing)}")
        if not workflows:
            return CheckResult(passing=True, skipped=True, evidence="no macOS jobs in CI")
        if problems:
            return CheckResult(
                passing=False,
                evidence=(
                    f"macOS jobs not gated: {problems} (see the swift template and"
                    " .github/scripts/ci-plan.sh)"
                ),
            )
        return CheckResult(
            passing=True,
            evidence="macOS jobs gated by a plan job, with a concurrency group",
        )


_PLAN_SCRIPT_RE = re.compile(r"\.github/scripts/[\w.-]+")


def _without_comments(text: str) -> str:
    """Drop full-line `#` comments, in YAML and shell alike."""
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("#"))


class CI007OwnerLocalMacOSRun(Rule):
    id = "CI007"
    title = "macOS CI jobs accept a local run attested by the repository owner"
    severity = "recommended"
    stacks = ("*",)
    handbook_ref = "docs/handbook/03-ci.md#ci007"
    opt_in = True

    def check(self, repo: Repo) -> CheckResult:
        workflows = _macos_workflows(repo)
        if not workflows:
            return CheckResult(passing=True, skipped=True, evidence="no macOS jobs in CI")
        problems: list[str] = []
        for wf in workflows:
            text = _without_comments(wf.read_text(errors="replace"))
            scripts = [repo.path / ref for ref in sorted(set(_PLAN_SCRIPT_RE.findall(text)))]
            plan = "\n".join(
                [text]
                + [_without_comments(s.read_text(errors="replace")) for s in scripts if s.is_file()]
            )
            missing: list[str] = []
            if "needs.plan.outputs" not in text:
                missing.append("a plan job gating the macOS jobs (see CI006)")
            if not re.search(r"^\s*statuses:\s*(?:read|write)\b", text, re.MULTILINE):
                missing.append("the `statuses: read` permission")
            if "github.repository_owner" not in text:
                missing.append("`github.repository_owner` passed to the plan script")
            if "GH_TOKEN" not in text:
                missing.append("`GH_TOKEN` passed to the plan script")
            if "local/macos (" not in plan:
                missing.append("a plan script that reads the `local/macos (<entry>)` statuses")
            elif "creator.login" not in plan:
                missing.append("a check that the status author is the repository owner")
            if missing:
                problems.append(f"{wf.name}: {'; '.join(missing)}")
        if problems:
            return CheckResult(
                passing=False,
                evidence=f"local macOS runs not accepted, missing: {problems}",
            )
        return CheckResult(
            passing=True, evidence="macOS jobs accept a local run attested by the repository owner"
        )
