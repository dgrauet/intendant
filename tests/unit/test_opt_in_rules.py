"""Opt-in rules stay out of every output until a repo or a command enables them."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from typer.testing import CliRunner

from intendant.audit.registry import check_known_rules, collect_rules
from intendant.audit.runner import run_audit
from intendant.cli import app
from intendant.core.config import IntendantConfig, load_config
from intendant.core.handbook import Handbook
from intendant.core.paths import docs_root
from intendant.core.repo import Repo
from intendant.core.rule import CheckResult, Rule
from intendant.core.subproject import Subproject
from intendant.mcp_server import server
from intendant.mcp_server.handlers import audit_repo, list_rules, report_portfolio

runner = CliRunner()

SINGLE = '[intendant]\nversion = "1"\nstack = "python"\n'
MULTI = (
    '[intendant]\nversion = "1"\n\n[[subprojects]]\nname = "api"\npath = "api"\nstack = "python"\n'
)


class _OptInRule(Rule):
    id = "OPT001"
    title = "Opt-in"
    severity = "required"
    stacks = ("*",)
    handbook_ref = "x"
    opt_in = True

    def check(self, repo: Repo) -> CheckResult:
        return CheckResult(passing=False)


def _repo(tmp_path: Path, toml: str = SINGLE) -> Path:
    """A governed repo whose macOS job does not accept local runs."""
    root = tmp_path / "repo"
    (root / ".github" / "workflows").mkdir(parents=True)
    (root / "api").mkdir()
    (root / ".intendant.toml").write_text(toml)
    (root / ".github" / "workflows" / "ci.yml").write_text(
        "on:\n  pull_request:\njobs:\n  test:\n    runs-on: macos-15\n"
    )
    return root


def _enabled(toml: str) -> str:
    return toml.replace('version = "1"\n', 'version = "1"\nenable = ["CI007"]\n')


def _ids(output: str) -> dict[str, str]:
    payload = json.loads(output)
    # Multi-subproject reports group their findings: transverse rules come first.
    if "findings" not in payload:
        payload = payload["subprojects"][0]
    return {f["rule_id"]: f["status"] for f in payload["findings"]}


@pytest.mark.parametrize("subprojects", [[], [Subproject(name="api", path="api", stack="python")]])
def test_runner_drops_opt_in_rules_unless_enabled(
    tmp_path: Path, subprojects: list[Subproject]
) -> None:
    (tmp_path / "api").mkdir()
    repo = Repo(path=tmp_path, stacks=("python",))
    base = IntendantConfig(version="1", stack=None, enforcement="advisory", subprojects=subprojects)
    assert run_audit(repo, base, [_OptInRule()]).findings == []
    enabled = base.with_enabled(["OPT001"])
    assert [f.status for f in run_audit(repo, enabled, [_OptInRule()]).findings] == ["fail"]


def test_only_ci007_is_opt_in_today() -> None:
    """Making an existing rule opt-in would silently weaken every governed repo."""
    assert [r.id for r in collect_rules() if r.opt_in] == ["CI007"]


@pytest.mark.parametrize("toml", [SINGLE, MULTI])
def test_audit_does_not_mention_the_rule_by_default(tmp_path: Path, toml: str) -> None:
    root = _repo(tmp_path, toml)
    for fmt in ("json", "md", "human"):
        assert "CI007" not in runner.invoke(app, ["audit", str(root), "--format", fmt]).stdout


@pytest.mark.parametrize("toml", [SINGLE, MULTI])
def test_repo_enables_the_rule(tmp_path: Path, toml: str) -> None:
    root = _repo(tmp_path, _enabled(toml))
    out = runner.invoke(app, ["audit", str(root), "--format", "json"]).stdout
    assert _ids(out)["CI007"] == "fail"


def test_audit_option_enables_the_rule(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    args = ["audit", str(root), "--format", "json", "--enable", "CI007"]
    assert _ids(runner.invoke(app, args).stdout)["CI007"] == "fail"


def test_report_option_enables_the_rule_for_the_whole_scan(tmp_path: Path) -> None:
    _repo(tmp_path)
    args = ["report", str(tmp_path), "--format", "json"]
    assert "CI007" not in runner.invoke(app, args).stdout
    assert "CI007" in runner.invoke(app, [*args, "--enable", "CI007"]).stdout


@pytest.mark.parametrize("command", ["audit", "report"])
def test_unknown_rule_in_the_option_is_refused(tmp_path: Path, command: str) -> None:
    _repo(tmp_path)
    result = runner.invoke(app, [command, str(tmp_path / "repo"), "--enable", "CI999"])
    assert result.exit_code == 2
    assert "CI999" in result.output


def test_check_known_rules() -> None:
    check_known_rules(["CI007", "CI001"])
    with pytest.raises(ValueError, match="CI999"):
        check_known_rules(["CI007", "CI999"])


def test_unknown_rule_in_the_config_is_an_error(tmp_path: Path) -> None:
    """A typo must not leave the rule silently off."""
    root = _repo(tmp_path, SINGLE + 'enable = ["CI999"]\n')
    assert "CI999" in audit_repo(str(root))["error"]


@pytest.mark.parametrize("value", ['"CI007"', "[7]", "true"])
def test_enable_must_be_a_list_of_ids(tmp_path: Path, value: str) -> None:
    root = _repo(tmp_path, SINGLE + f"enable = {value}\n")
    with pytest.raises(ValueError, match="enable"):
        load_config(root)


def test_enabled_rule_can_still_be_exempted(tmp_path: Path) -> None:
    root = _repo(tmp_path, _enabled(SINGLE) + '\n[exemptions]\nCI007 = "frozen project"\n')
    out = runner.invoke(app, ["audit", str(root), "--format", "json"]).stdout
    assert _ids(out)["CI007"] == "exempt"


def test_mcp_enable(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    assert "CI007" not in json.dumps(audit_repo(str(root)))
    assert "CI007" in json.dumps(audit_repo(str(root), enable=["CI007"]))
    assert "CI007" not in json.dumps(report_portfolio(str(tmp_path)))
    assert "CI007" in json.dumps(report_portfolio(str(tmp_path), enable=["CI007"]))
    assert "CI999" in audit_repo(str(root), enable=["CI999"])["error"]
    assert "CI999" in report_portfolio(str(tmp_path), enable=["CI999"])["error"]


def test_mcp_server_tools_pass_enable_on(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    assert "CI007" in json.dumps(server.audit_repo(str(root), enable=["CI007"]))
    assert "CI007" in json.dumps(server.report_portfolio(str(tmp_path), enable=["CI007"]))


def test_rule_lists_flag_opt_in_rules() -> None:
    flags = {r["id"]: r["opt_in"] for r in list_rules()["rules"]}
    assert flags["CI007"] is True
    assert flags["CI006"] is False
    assert "opt-in" in runner.invoke(app, ["explain", "--all"], env={"COLUMNS": "200"}).stdout


def test_handbook_says_how_to_enable_opt_in_rules() -> None:
    handbook = Handbook(docs_root())
    for rule in collect_rules():
        if rule.opt_in:
            section = handbook.get_rule(rule.id)
            assert section is not None
            assert section.severity == rule.severity
            assert f'enable = ["{rule.id}"]' in section.body
