# -*- coding: utf-8 -*-
"""Regressions for the headless CLI findings from the review of the P-022 change."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

import pytest
from PySide6.QtCore import QSettings

import SoftwareCenter as sc
import softwarecenter_cli as cli

ROOT = Path(__file__).resolve().parents[1]

# Runs the CLI in a fresh interpreter that never constructs a QApplication and
# whose launch primitives fail, so no real program is started on any platform.
_FAILING_LAUNCH = """
import subprocess, sys
import SoftwareCenter as sc
import softwarecenter_cli as cli
from PySide6.QtWidgets import QApplication

def _fail(*args, **kwargs):
    raise OSError("simulated launch failure")

subprocess.Popen = _fail
sc._startfile_in_dir = _fail
rc = cli.cli_main(sys.argv[1:])
assert QApplication.instance() is None, "headless CLI constructed a QApplication"
sys.exit(rc)
"""


def _run_python(code: str, args: list[str]) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "QT_QPA_PLATFORM": "offscreen"}
    return subprocess.run(
        [sys.executable, "-c", code, *args],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=30,
        check=False,
    )


def test_headless_launch_failure_returns_json_error_without_qt_widgets(tmp_path: Path):
    target = tmp_path / "tool.bat"
    target.write_text("@echo off\n", encoding="utf-8")
    ini_path = tmp_path / "launch.ini"

    res = _run_python(_FAILING_LAUNCH, ["--json", "--settings-file", str(ini_path), "launch", str(target)])

    assert res.returncode == 1, res.stderr
    payload = json.loads(res.stdout)
    assert payload["ok"] is False
    assert payload["exit_code"] == 1
    assert "simulated launch failure" in payload["error"]


def test_launch_target_raises_instead_of_opening_a_dialog(tmp_path: Path):
    target = tmp_path / "tool.bat"
    target.write_text("@echo off\n", encoding="utf-8")

    with (
        patch.object(sc.subprocess, "Popen", side_effect=OSError("boom")),
        patch.object(sc, "_startfile_in_dir", side_effect=OSError("boom")),
        patch.object(sc.QMessageBox, "critical") as critical,
        patch.object(sc.QMessageBox, "warning") as warning,
    ):
        with pytest.raises(OSError, match="boom"):
            sc.launch_target(str(target), use_qt=False)
        with pytest.raises(FileNotFoundError):
            sc.launch_target(str(tmp_path / "missing.exe"), use_qt=False)

    critical.assert_not_called()
    warning.assert_not_called()


def test_launch_target_headless_url_does_not_touch_qt_and_reports_missing_browser():
    with (
        patch.object(sc.QDesktopServices, "openUrl") as open_url,
        patch("webbrowser.open", return_value=False),pytest.raises(OSError)
    ):
        sc.launch_target("https://example.org", use_qt=False)
    open_url.assert_not_called()

    with patch.object(sc.QDesktopServices, "openUrl") as open_url, patch("webbrowser.open", return_value=True):
        sc.launch_target("https://example.org", use_qt=False)
    open_url.assert_not_called()


def test_open_file_still_reports_launch_failure_in_a_message_box(tmp_path: Path):
    target = tmp_path / "tool.bat"
    target.write_text("@echo off\n", encoding="utf-8")

    with (
        patch.object(sc.subprocess, "Popen", side_effect=OSError("boom")),
        patch.object(sc, "_startfile_in_dir", side_effect=OSError("boom")),
        patch.object(sc.QMessageBox, "critical") as critical,
    ):
        sc.open_file(str(target))

    critical.assert_called_once()
    assert "boom" in critical.call_args.args[2]


def test_invalid_arguments_with_json_flag_emit_json_on_stdout(tmp_path: Path, capsys):
    ini_path = tmp_path / "args.ini"

    rc = cli.cli_main(["--json", "--settings-file", str(ini_path), "boards", "no-such-action"])

    captured = capsys.readouterr()
    assert rc == 2
    payload = json.loads(captured.out)
    assert payload["ok"] is False
    assert payload["exit_code"] == 2
    assert "usage" in captured.err.lower()


def test_invalid_arguments_without_json_flag_keep_stdout_empty(tmp_path: Path, capsys):
    rc = cli.cli_main(["--settings-file", str(tmp_path / "args.ini"), "boards", "no-such-action"])

    assert rc == 2
    assert capsys.readouterr().out == ""


def _current_board_name(ini_path: Path) -> str:
    settings = QSettings(str(ini_path), QSettings.IniFormat)
    state = cli._load_state(settings)
    return state["tabs"][state["current_tab"]]["name"]


def test_closing_a_board_left_of_the_selection_keeps_the_selected_board(tmp_path: Path):
    ini_path = tmp_path / "tabs.ini"
    base = ["--json", "--settings-file", str(ini_path), "boards"]
    for name in ("Alpha", "Beta", "Gamma"):
        assert cli.cli_main([*base, "create", name]) == 0
    assert _current_board_name(ini_path) == "Gamma"

    assert cli.cli_main([*base, "close", "Alpha"]) == 0
    assert _current_board_name(ini_path) == "Gamma"

    # Closing the selected last tab moves the selection to the new last tab.
    assert cli.cli_main([*base, "close", "Gamma"]) == 0
    assert _current_board_name(ini_path) == "Beta"
