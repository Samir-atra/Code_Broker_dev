"""Ruff-based static analysis for Code Broker.

The tool intentionally limits Ruff to the rule families requested by the
Code Broker workflow: F, B, BLE, PERF, and D.
"""

import asyncio
import json
import os
import shutil
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional


RUFF_RULES = ("F", "B", "BLE", "PERF", "D")
CORRECTNESS_RUFF_RULES = ("F", "B", "BLE", "PERF")
STYLE_RUFF_RULES = ("D",)
RUFF_TIMEOUT_SECONDS = 60


def _get_reports_dir() -> Path:
    """Find or create the notebook reports directory."""
    if Path("reports").is_dir():
        return Path("reports")
    if Path("notebooks/reports").is_dir():
        return Path("notebooks/reports")
    reports_dir = Path("reports")
    reports_dir.mkdir(parents=True, exist_ok=True)
    return reports_dir


def _rule_family(code: str, selected_rules: tuple[str, ...]) -> str:
    """Return the configured family for a Ruff diagnostic code."""
    for family in sorted(selected_rules, key=len, reverse=True):
        if code.startswith(family):
            return family
    return "OTHER"


async def get_ruff_score(
    file_path: Optional[str] = None,
    path: Optional[str] = None,
    selected_rules: Optional[tuple[str, ...]] = None,
    report_filename: str = "ruff_report.json",
) -> Dict[str, Any]:
    """Run Ruff with selected configured rule families and return findings.

    Ruff exit code 1 means findings were detected and is treated as a completed
    analysis. Exit codes greater than 1 indicate an execution or usage error.
    The tool never applies fixes.
    """
    rules = tuple(selected_rules or RUFF_RULES)
    unknown_rules = set(rules) - set(RUFF_RULES)
    if unknown_rules:
        return {
            "error": f"Unsupported Ruff rule families: {sorted(unknown_rules)}",
            "allowed_rules": list(RUFF_RULES),
        }

    target_path = file_path if file_path is not None else path
    if not target_path:
        return {"error": "Error: No file or directory path provided."}
    if not os.path.exists(target_path):
        return {"error": f"Error: Target path not found at {target_path}"}
    if not os.path.isdir(target_path) and not target_path.endswith(".py"):
        return {"error": "Error: Target must be a Python file or directory."}

    ruff_bin = shutil.which("ruff")
    if not ruff_bin:
        return {"error": "Ruff is not installed or is not on PATH."}

    absolute_target_path = os.path.abspath(target_path)
    command = [
        ruff_bin,
        "check",
        "--select",
        ",".join(rules),
        "--output-format",
        "json",
        "--no-fix",
        absolute_target_path,
    ]

    try:
        process = await asyncio.create_subprocess_exec(
            *command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        try:
            stdout, stderr = await asyncio.wait_for(
                process.communicate(), timeout=RUFF_TIMEOUT_SECONDS
            )
        except asyncio.TimeoutError:
            process.kill()
            stdout, stderr = await process.communicate()
            return {
                "error": f"Ruff timed out after {RUFF_TIMEOUT_SECONDS} seconds.",
                "selected_rules": list(rules),
                "ruff_output": stdout.decode("utf-8", errors="replace"),
                "ruff_error": stderr.decode("utf-8", errors="replace"),
            }
    except (FileNotFoundError, OSError) as exc:
        return {"error": f"Unable to start Ruff: {exc}"}

    raw_output = stdout.decode("utf-8", errors="replace")
    raw_error = stderr.decode("utf-8", errors="replace")
    exit_code = process.returncode
    if exit_code is None:
        return {"error": "Ruff exited without a return code."}
    if exit_code > 1:
        return {
            "error": f"Ruff failed with exit code {exit_code}.",
            "selected_rules": list(rules),
            "ruff_exit_code": exit_code,
            "ruff_output": raw_output,
            "ruff_error": raw_error,
        }

    try:
        findings: List[Dict[str, Any]] = json.loads(raw_output) if raw_output.strip() else []
    except json.JSONDecodeError as exc:
        return {
            "error": f"Ruff returned invalid JSON: {exc}",
            "selected_rules": list(rules),
            "ruff_exit_code": exit_code,
            "ruff_output": raw_output,
            "ruff_error": raw_error,
        }

    if not isinstance(findings, list):
        findings = []

    rule_counts = Counter(
        _rule_family(str(finding.get("code", "")), rules) for finding in findings
    )
    violation_count = len(findings)
    ruff_score = max(0.0, min(100.0, 100.0 - (violation_count * 5.0)))

    result: Dict[str, Any] = {
        "target": absolute_target_path,
        "selected_rules": list(rules),
        "ruff_exit_code": exit_code,
        "violation_count": violation_count,
        "rule_counts": dict(sorted(rule_counts.items())),
        "ruff_score": ruff_score,
        "findings": findings,
        "ruff_output": raw_output,
        "ruff_error": raw_error,
    }

    report_file_path = _get_reports_dir() / report_filename
    with report_file_path.open("w", encoding="utf-8") as report_file:
        json.dump(result, report_file, indent=2)
        report_file.write("\n")
    result["report_file_path"] = str(report_file_path)
    return result


async def get_ruff_correctness_score(
    file_path: Optional[str] = None,
    path: Optional[str] = None,
) -> Dict[str, Any]:
    """Run Ruff's correctness-oriented F, B, BLE, and PERF rules."""
    return await get_ruff_score(
        file_path=file_path,
        path=path,
        selected_rules=CORRECTNESS_RUFF_RULES,
        report_filename="ruff_correctness_report.json",
    )


async def get_ruff_style_score(
    file_path: Optional[str] = None,
    path: Optional[str] = None,
) -> Dict[str, Any]:
    """Run Ruff's documentation/style D rules only."""
    return await get_ruff_score(
        file_path=file_path,
        path=path,
        selected_rules=STYLE_RUFF_RULES,
        report_filename="ruff_style_report.json",
    )
