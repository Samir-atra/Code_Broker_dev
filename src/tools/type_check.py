"""Static type-checking tool module for Python code quality assessment.

This module provides utility functions to run Mypy static type analysis on
target Python files or directories, save the complete type-check output to a
report file, and compute a calibrated type-safety score.
"""

import asyncio
import json
import os
from pathlib import Path
import shutil
from typing import Any, Dict, List, Optional

MYPY_TIMEOUT_SECONDS = 60


def _get_reports_dir() -> Path:
    """Finds or creates the appropriate reports directory.

    Returns:
        Path: The Path object pointing to the reports directory.
    """
    if Path("reports").is_dir():
        return Path("reports")
    if Path("notebooks/reports").is_dir():
        return Path("notebooks/reports")
    reports_dir = Path("reports")
    reports_dir.mkdir(parents=True, exist_ok=True)
    return reports_dir


async def get_type_check_score(
    file_path: Optional[str] = None,
    path: Optional[str] = None,
) -> Dict[str, Any]:
    """Runs Mypy on a Python file or directory and returns type-safety metrics.

    Args:
        file_path: The path to the Python file or directory to type-check.
        path: Optional alias for file_path for backwards compatibility.

    Returns:
        A dictionary containing the type-check score (0.0 to 100.0), error and
        note counts, Mypy exit code, structured findings summary, report file
        path, and any errors.
    """
    target_path = file_path if file_path is not None else path
    if not target_path:
        return {"error": "Error: No file or directory path provided."}

    if not os.path.exists(target_path):
        return {"error": f"Error: Target path not found at {target_path}"}

    is_dir = os.path.isdir(target_path)
    if not is_dir and not target_path.endswith(".py"):
        return {"error": "Error: Not a Python file."}

    try:
        absolute_target_path = os.path.abspath(target_path)
        mypy_bin = shutil.which("mypy") or "mypy"

        # Use JSON Lines output for deterministic parsing, ignore missing
        # third-party stubs, and disable import following / incremental cache
        # to keep memory and disk usage low.
        cmd = [
            mypy_bin,
            "--output",
            "json",
            "--no-color-output",
            "--show-error-codes",
            "--ignore-missing-imports",
            "--follow-imports=silent",
            "--no-incremental",
            absolute_target_path,
        ]

        try:
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )
        except (FileNotFoundError, OSError) as exc:
            return {"error": f"Unable to start Mypy: {exc}"}

        timed_out = False
        try:
            stdout, stderr = await asyncio.wait_for(
                process.communicate(), timeout=MYPY_TIMEOUT_SECONDS
            )
        except asyncio.TimeoutError:
            process.kill()
            stdout, stderr = await process.communicate()
            timed_out = True

        raw_output = stdout.decode("utf-8", errors="replace")
        raw_error = stderr.decode("utf-8", errors="replace")

        if timed_out:
            return {
                "error": f"Mypy timed out after {MYPY_TIMEOUT_SECONDS} seconds.",
                "mypy_output": raw_output,
                "mypy_error": raw_error,
            }

        mypy_exit_code = process.returncode
        if mypy_exit_code is None:
            return {"error": "Mypy exited without a return code."}

        # Mypy returns 0 for no errors, 1 for type errors, and >1 for fatal/usage
        # errors (such as invalid flags or internal crashes).
        if mypy_exit_code > 1:
            return {
                "error": f"Mypy failed with exit code {mypy_exit_code}.",
                "mypy_exit_code": mypy_exit_code,
                "mypy_output": raw_output,
                "mypy_error": raw_error,
            }

        parsed_entries: List[Dict[str, Any]] = []
        for line in raw_output.splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            try:
                entry = json.loads(stripped)
                if isinstance(entry, dict):
                    parsed_entries.append(entry)
            except json.JSONDecodeError:
                continue

        error_entries = [
            entry for entry in parsed_entries if entry.get("severity") == "error"
        ]
        note_entries = [
            entry for entry in parsed_entries if entry.get("severity") == "note"
        ]

        error_count = len(error_entries)
        note_count = len(note_entries)

        # Save human-readable report to the reports directory.
        reports_dir = _get_reports_dir()
        report_file_path = reports_dir / "mypy_report.txt"
        report_lines = [f"--- Mypy Type-Check Report for {target_path} ---"]
        if not parsed_entries:
            report_lines.append("Success: no issues found.")
        else:
            for entry in parsed_entries:
                file_name = Path(entry.get("file", target_path)).name
                line_num = entry.get("line", 0)
                severity = entry.get("severity", "error")
                code = entry.get("code") or "misc"
                message = entry.get("message", "")
                report_lines.append(
                    f"{file_name}:{line_num}: {severity}: {message} [{code}]"
                )
        if raw_error:
            report_lines.append(f"\n--- Mypy Stderr ---\n{raw_error}")

        with open(report_file_path, "w", encoding="utf-8") as report_file:
            report_file.write("\n".join(report_lines) + "\n")

        # Compute calibrated type-check score out of 100.0 (10 pts penalty per error).
        type_check_score = max(0.0, min(100.0, 100.0 - (error_count * 10.0)))

        # Summarize top 10 error findings for concise LLM context.
        findings = []
        for entry in error_entries[:10]:
            file_name = Path(entry.get("file", "")).name
            line_num = entry.get("line", 0)
            code = entry.get("code") or "misc"
            message = entry.get("message", "")
            findings.append(f"[{code}] {message} ({file_name}:{line_num})")

        return {
            "type_check_score": round(type_check_score, 2),
            "total_errors": error_count,
            "total_notes": note_count,
            "mypy_exit_code": mypy_exit_code,
            "findings_summary": findings,
            "report_file": str(report_file_path),
        }

    except Exception as exc:
        return {"error": f"An unexpected error occurred during type checking: {exc}"}
