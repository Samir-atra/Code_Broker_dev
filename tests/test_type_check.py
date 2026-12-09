"""Unit tests for the Mypy static type-checking tool module."""

import asyncio
from pathlib import Path

from src.tools import type_check


class FakeProcess:
    """Mock async subprocess for testing timeout and exit-code behavior."""

    def __init__(self, returncode: int, stdout: bytes = b"", stderr: bytes = b""):
        """Initializes the fake subprocess with exit code and stream bytes."""
        self.returncode = returncode
        self.stdout = stdout
        self.stderr = stderr
        self.killed = False

    async def communicate(self):
        """Returns configured stdout and stderr streams."""
        return self.stdout, self.stderr

    def kill(self):
        """Marks the process as killed."""
        self.killed = True
        self.returncode = -9


def test_type_check_nonexistent_path():
    """Tests that providing a nonexistent path returns an error."""
    result = asyncio.run(
        type_check.get_type_check_score("/path/to/nonexistent_file.py")
    )
    assert "error" in result
    assert "Target path not found" in result["error"]


def test_type_check_non_python_file(tmp_path):
    """Tests that a non-Python file returns a proper error message."""
    test_file = tmp_path / "notes.txt"
    test_file.write_text("just some text", encoding="utf-8")

    result = asyncio.run(type_check.get_type_check_score(str(test_file)))
    assert "error" in result
    assert "Not a Python file" in result["error"]


def test_type_check_clean_python_file(monkeypatch, tmp_path):
    """Tests type-checking a cleanly typed Python file returns 100.0."""
    report_dir = tmp_path / "reports"
    report_dir.mkdir()
    monkeypatch.setattr(type_check, "_get_reports_dir", lambda: report_dir)

    test_file = tmp_path / "clean_typed.py"
    test_file.write_text(
        "def add(a: int, b: int) -> int:\n    return a + b\n",
        encoding="utf-8",
    )

    result = asyncio.run(type_check.get_type_check_score(str(test_file)))
    assert "error" not in result
    assert result["type_check_score"] == 100.0
    assert result["total_errors"] == 0
    assert result["mypy_exit_code"] == 0
    assert Path(result["report_file"]).exists()


def test_type_check_detects_type_errors(monkeypatch, tmp_path):
    """Tests type-checking code with an intentional return type mismatch."""
    report_dir = tmp_path / "reports"
    report_dir.mkdir()
    monkeypatch.setattr(type_check, "_get_reports_dir", lambda: report_dir)

    test_file = tmp_path / "bad_typed.py"
    test_file.write_text(
        'def add(a: int, b: int) -> int:\n    return "not an int"\n',
        encoding="utf-8",
    )

    result = asyncio.run(type_check.get_type_check_score(str(test_file)))
    assert "error" not in result
    assert result["total_errors"] >= 1
    assert result["type_check_score"] < 100.0
    assert result["mypy_exit_code"] == 1
    assert len(result["findings_summary"]) >= 1
    assert "return-value" in result["findings_summary"][0]


def test_type_check_directory(monkeypatch, tmp_path):
    """Tests type-checking a directory containing Python files."""
    report_dir = tmp_path / "reports"
    report_dir.mkdir()
    monkeypatch.setattr(type_check, "_get_reports_dir", lambda: report_dir)

    pkg_dir = tmp_path / "pkg"
    pkg_dir.mkdir()
    (pkg_dir / "ok.py").write_text(
        "def greet(name: str) -> str:\n    return f'Hello {name}'\n",
        encoding="utf-8",
    )

    result = asyncio.run(type_check.get_type_check_score(str(pkg_dir)))
    assert "error" not in result
    assert result["type_check_score"] == 100.0
    assert result["total_errors"] == 0


def test_type_check_timeout_kills_process_and_returns_error(monkeypatch, tmp_path):
    """Tests that a Mypy timeout kills the subprocess and returns an error."""
    source = tmp_path / "sample.py"
    source.write_text("x: int = 1\n", encoding="utf-8")
    report_dir = tmp_path / "reports"
    report_dir.mkdir()
    process = FakeProcess(0)
    original_communicate = process.communicate

    async def slow_communicate():
        if not process.killed:
            await asyncio.sleep(0.1)
        return await original_communicate()

    process.communicate = slow_communicate

    async def start_process(*args, **kwargs):
        return process

    monkeypatch.setattr(type_check.asyncio, "create_subprocess_exec", start_process)
    monkeypatch.setattr(type_check, "_get_reports_dir", lambda: report_dir)
    monkeypatch.setattr(type_check, "MYPY_TIMEOUT_SECONDS", 0.01)

    result = asyncio.run(type_check.get_type_check_score(str(source)))
    assert result["error"] == "Mypy timed out after 0.01 seconds."
    assert process.killed
