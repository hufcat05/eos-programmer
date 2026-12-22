"""The Claude Code plugin packaging — the one-command install.

A venue owner installs with one command and never sees a venv, so nothing
catches a manifest that drifted from the package: a version that disagrees,
a launch command pyproject no longer declares, a skill directory the plugin
loader will not find. These tests are that check.
"""

from __future__ import annotations

import json
import tomllib
from pathlib import Path
from typing import Any

import pytest

import eos_mcp
from eos_mcp.config import EosSettings

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_NAME = "eos-programmer"


def _json(rel: str) -> dict[str, Any]:
    data: dict[str, Any] = json.loads((ROOT / rel).read_text(encoding="utf-8"))
    return data


def _pyproject() -> dict[str, Any]:
    return tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))


def test_plugin_manifest_identity_matches_the_package() -> None:
    plugin = _json(".claude-plugin/plugin.json")
    project = _pyproject()["project"]
    assert plugin["name"] == PLUGIN_NAME == project["name"]
    assert plugin["version"] == project["version"] == eos_mcp.__version__
    assert plugin["license"] == "MIT"


def test_marketplace_lists_this_repo_as_the_plugin() -> None:
    market = _json(".claude-plugin/marketplace.json")
    assert market["owner"]["name"]
    [entry] = market["plugins"]
    assert entry["name"] == PLUGIN_NAME
    # A relative source must start with "./"; this repo IS the plugin.
    assert entry["source"] == "./"


def test_plugin_launch_command_is_a_declared_console_script() -> None:
    """The plugin starts the server with `uv run --project <root> <script>`;
    the script must be one pyproject really installs."""
    server = _json(".claude-plugin/plugin.json")["mcpServers"][PLUGIN_NAME]
    scripts = _pyproject()["project"]["scripts"]
    assert server["command"] == "uv"
    assert "${CLAUDE_PLUGIN_ROOT}" in server["args"]
    assert server["args"][-1] in scripts
    assert scripts[server["args"][-1]] == "eos_mcp.transports.stdio_main:main"


def test_legacy_commands_survive_the_rename() -> None:
    """Existing `claude mcp add ... eos-mcp-stdio` registrations keep working."""
    scripts = _pyproject()["project"]["scripts"]
    assert scripts["eos-mcp-stdio"] == scripts["eos-programmer"]
    assert scripts["eos-mcp-http"] == scripts["eos-programmer-http"]
    assert not any(name.startswith("standby") for name in scripts)


def test_plugin_settings_map_onto_real_settings_fields() -> None:
    plugin = _json(".claude-plugin/plugin.json")
    env = plugin["mcpServers"][PLUGIN_NAME]["env"]
    for var, template in env.items():
        field = var.removeprefix("EOS_MCP_").lower()
        assert field in EosSettings.model_fields, var
        key = template.removeprefix("${user_config.").removesuffix("}")
        option = plugin["userConfig"][key]
        assert option["default"] == EosSettings.model_fields[field].default


def test_skills_sit_where_the_plugin_loader_looks() -> None:
    names = sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md"))
    assert names == ["eos-control", "eos-effects", "eos-onboard", "eos-syntax"]


def test_no_project_scoped_mcp_json_at_the_repo_root() -> None:
    """The server is declared inside plugin.json on purpose. A root .mcp.json
    would ALSO be read as a project-scoped server by anyone developing in this
    repo, where ${CLAUDE_PLUGIN_ROOT} does not exist."""
    assert not (ROOT / ".mcp.json").exists()


@pytest.mark.parametrize("var", ["EOS_MCP_CONSOLE_HOST", "EOS_MCP_CONSOLE_PORT"])
def test_empty_plugin_setting_falls_back_to_the_default(
    var: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    """An unconfigured plugin option can reach the server as an empty
    variable; that must mean 'use the default', not a startup crash."""
    monkeypatch.setenv(var, "")
    settings = EosSettings(_env_file=None)
    assert settings.console_host == "127.0.0.1"
    assert settings.console_port == 9000


def test_plugin_setting_overrides_the_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("EOS_MCP_CONSOLE_HOST", "10.101.1.50")
    monkeypatch.setenv("EOS_MCP_CONSOLE_PORT", "3032")
    settings = EosSettings(_env_file=None)
    assert (settings.console_host, settings.console_port) == ("10.101.1.50", 3032)


def test_registry_manifest_matches_the_package() -> None:
    """server.json is what the official MCP Registry lists. It must name the
    package PyPI really serves, at the version this tree builds, and the
    README must carry the ownership marker the registry looks for."""
    server = _json("server.json")
    project = _pyproject()["project"]
    assert server["version"] == project["version"]
    assert len(server["description"]) <= 100  # registry limit
    [package] = server["packages"]
    assert package["registryType"] == "pypi"
    assert package["identifier"] == project["name"]
    assert package["version"] == project["version"]
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"<!-- mcp-name: {server['name']} -->" in readme
    for var in package["environmentVariables"]:
        field = var["name"].removeprefix("EOS_MCP_").lower()
        assert field in EosSettings.model_fields, var["name"]


def test_plugin_icon_is_the_brand_artwork() -> None:
    """The plugin icon is a 512 px PNG render of assets/icon.svg, kept in step."""
    plugin_icon = (ROOT / ".claude-plugin" / "icon.png").read_bytes()
    assert (ROOT / "assets" / "icon.svg").is_file()
    assert plugin_icon == (ROOT / "assets" / "icon.png").read_bytes()
    assert plugin_icon[:8] == b"\x89PNG\r\n\x1a\n"
    width = int.from_bytes(plugin_icon[16:20], "big")
    height = int.from_bytes(plugin_icon[20:24], "big")
    assert (width, height) == (512, 512)
