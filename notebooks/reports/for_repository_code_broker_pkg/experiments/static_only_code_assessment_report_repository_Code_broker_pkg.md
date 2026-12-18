# Code Assessment Report (Static Diagnostics Baseline)

## 2. Code Correctness Assessment
### Security
```text
{
  "errors": [],
  "generated_at": "2026-12-17T22:41:25Z",
  "metrics": {
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 27,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/__init__.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 0,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 92,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 21,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 60,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 36,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 63,
      "nosec": 0,
      "skipped_tests": 0
    },
    "_totals": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 299,
      "nosec": 0,
      "skipped_tests": 0
    }
  },
  "results": []
}
```

### Ruff Correctness Findings
```text
[
  {
    "cell": null,
    "code": "BLE001",
    "end_location": {
      "column": 21,
      "row": 29
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py",
    "fix": null,
    "location": {
      "column": 12,
      "row": 29
    },
    "message": "Do not catch blind exception: `Exception`",
    "name": "blind-except",
    "noqa_row": 29,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blind-except"
  },
  {
    "cell": null,
    "code": "F841",
    "end_location": {
      "column": 16,
      "row": 27
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 19,
            "row": 27
          },
          "location": {
            "column": 9,
            "row": 27
          }
        }
      ],
      "message": "Remove assignment to unused variable `session`"
    },
    "location": {
      "column": 9,
      "row": 27
    },
    "message": "Local variable `session` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 27,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
  },
  {
    "cell": null,
    "code": "F541",
    "end_location": {
      "column": 44,
      "row": 40
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\"🌐 Opening report in browser...\"",
          "end_location": {
            "column": 44,
            "row": 40
          },
          "location": {
            "column": 11,
            "row": 40
          }
        }
      ],
      "message": "Remove extraneous `f` prefix"
    },
    "location": {
      "column": 11,
      "row": 40
    },
    "message": "f-string without any placeholders",
    "name": "f-string-missing-placeholders",
    "noqa_row": 40,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/f-string-missing-placeholders"
  },
  {
    "cell": null,
    "code": "BLE001",
    "end_location": {
      "column": 21,
      "row": 15
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py",
    "fix": null,
    "location": {
      "column": 12,
      "row": 15
    },
    "message": "Do not catch blind exception: `Exception`",
    "name": "blind-except",
    "noqa_row": 15,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blind-except"
  },
  {
    "cell": null,
    "code": "BLE001",
    "end_location": {
      "column": 21,
      "row": 55
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py",
    "fix": null,
    "location": {
      "column": 12,
      "row": 55
    },
    "message": "Do not catch blind exception: `Exception`",
    "name": "blind-except",
    "noqa_row": 55,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blind-except"
  },
  {
    "cell": null,
    "code": "BLE001",
    "end_location": {
      "column": 21,
      "row": 67
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py",
    "fix": null,
    "location": {
      "column": 12,
      "row": 67
    },
    "message": "Do not catch blind exception: `Exception`",
    "name": "blind-except",
    "noqa_row": 67,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blind-except"
  }
]
```

### Resource Efficiency
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py": [{"type": "function", "rank": "A", "name": "open_donation_page", "complexity": 2, "endline": 31, "lineno": 4, "col_offset": 0, "closures": []}], "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py": [{"type": "function", "rank": "B", "name": "read_github_repository", "complexity": 6, "endline": 58, "lineno": 32, "col_offset": 0, "closures": []}, {"type": "function", "rank": "A", "name": "read_directory_files", "complexity": 5, "endline": 30, "lineno": 18, "col_offset": 0, "closures": []}, {"type": "function", "rank": "A", "name": "read_file", "complexity": 3, "endline": 16, "lineno": 8, "col_offset": 0, "closures": []}, {"type": "function", "rank": "A", "name": "cleanup_temp_directory", "complexity": 3, "endline": 68, "lineno": 60, "col_offset": 0, "closures": []}, {"type": "function", "rank": "A", "name": "get_linting_score", "complexity": 1, "endline": 75, "lineno": 70, "col_offset": 0, "closures": []}], "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py": [{"type": "function", "rank": "A", "name": "display_report_in_browser", "complexity": 1, "endline": 42, "lineno": 4, "col_offset": 0, "closures": []}], "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py": [{"type": "function", "rank": "A", "name": "initialize_adk_model", "complexity": 4, "endline": 19, "lineno": 5, "col_offset": 0, "closures": []}], "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py": [{"type": "function", "rank": "B", "name": "assess_code", "complexity": 10, "endline": 64, "lineno": 12, "col_offset": 0, "closures": []}, {"type": "function", "rank": "A", "name": "main", "complexity": 2, "endline": 73, "lineno": 66, "col_offset": 0, "closures": []}]}

```

## 3. Code Style Assessment
### Maintainability
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py": {"mi": 87.90069784358332, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py": {"mi": 61.763449149969425, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py": {"mi": 100.0, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py": {"mi": 70.12255641434336, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/__init__.py": {"mi": 100.0, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py": {"mi": 83.58134051591627, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py": {"mi": 60.067543415845805, "rank": "A"}}

```

### Linting
**Pylint**
```text
************* Module donate_script
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:11:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:19:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:22:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:25:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:1:0: C0114: Missing module docstring (missing-module-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:29:11: W0718: Catching too general exception Exception (broad-exception-caught)
************* Module src.code_broker.tools
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:22:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:75:0: C0304: Final newline missing (missing-final-newline)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:1:0: C0114: Missing module docstring (missing-module-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:15:11: W0718: Catching too general exception Exception (broad-exception-caught)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:55:11: W0718: Catching too general exception Exception (broad-exception-caught)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:67:11: W0718: Catching too general exception Exception (broad-exception-caught)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:75:4: W0107: Unnecessary pass statement (unnecessary-pass)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:70:28: W0613: Unused argument 'path' (unused-argument)
************* Module src.code_broker.agents
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py:116:0: C0304: Final newline missing (missing-final-newline)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py:1:0: C0114: Missing module docstring (missing-module-docstring)
************* Module src.code_broker.report
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:6:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:30:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:34:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:37:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:41:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:42:0: C0304: Final newline missing (missing-final-newline)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:1:0: C0114: Missing module docstring (missing-module-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:40:10: W1309: Using an f-string that does not have any interpolated variables (f-string-without-interpolation)
************* Module src.code_broker.config
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py:10:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py:15:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py:18:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py:27:0: C0304: Final newline missing (missing-final-newline)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py:1:0: C0114: Missing module docstring (missing-module-docstring)
************* Module src.code_broker.main
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:14:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:40:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:46:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:50:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:71:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:76:0: C0304: Final newline missing (missing-final-newline)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:1:0: C0114: Missing module docstring (missing-module-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:30:4: W0702: No exception type(s) specified (bare-except)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:27:8: W0612: Unused variable 'session' (unused-variable)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:66:0: C0116: Missing function or method docstring (missing-function-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:67:4: C0415: Import outside toplevel (sys) (import-outside-toplevel)

------------------------------------------------------------------
Your code has been rated at 7.42/10 (previous run: 7.42/10, +0.00)


```

**Ruff Style**
```text
[
  {
    "cell": null,
    "code": "D100",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py",
    "fix": null,
    "location": {
      "column": 1,
      "row": 1
    },
    "message": "Missing docstring in public module",
    "name": "undocumented-public-module",
    "noqa_row": 1,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-module"
  },
  {
    "cell": null,
    "code": "D212",
    "end_location": {
      "column": 8,
      "row": 7
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 5,
            "row": 6
          },
          "location": {
            "column": 8,
            "row": 5
          }
        }
      ],
      "message": "Remove whitespace after opening quotes"
    },
    "location": {
      "column": 5,
      "row": 5
    },
    "message": "Multi-line docstring summary should start at the first line",
    "name": "multi-line-summary-first-line",
    "noqa_row": 7,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/multi-line-summary-first-line"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 7
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 5
    },
    "message": "First line of docstring should be in imperative mood: \"Opens the default web browser to the PayPal donation page for Code Broker.\"",
    "name": "non-imperative-mood",
    "noqa_row": 7,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D200",
    "end_location": {
      "column": 8,
      "row": 7
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "\"\"\"Opens the default web browser to the PayPal donation page for Code Broker.\"\"\"",
          "end_location": {
            "column": 8,
            "row": 7
          },
          "location": {
            "column": 5,
            "row": 5
          }
        }
      ],
      "message": "Reformat to one line"
    },
    "location": {
      "column": 5,
      "row": 5
    },
    "message": "One-line docstring should fit on one line",
    "name": "unnecessary-multiline-docstring",
    "noqa_row": 7,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unnecessary-multiline-docstring"
  },
  {
    "cell": null,
    "code": "D104",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/__init__.py",
    "fix": null,
    "location": {
      "column": 1,
      "row": 1
    },
    "message": "Missing docstring in public package",
    "name": "undocumented-public-package",
    "noqa_row": 1,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-package"
  },
  {
    "cell": null,
    "code": "D100",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py",
    "fix": null,
    "location": {
      "column": 1,
      "row": 1
    },
    "message": "Missing docstring in public module",
    "name": "undocumented-public-module",
    "noqa_row": 1,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-module"
  },
  {
    "cell": null,
    "code": "D100",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py",
    "fix": null,
    "location": {
      "column": 1,
      "row": 1
    },
    "message": "Missing docstring in public module",
    "name": "undocumented-public-module",
    "noqa_row": 1,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-module"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 80,
      "row": 6
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 6
    },
    "message": "First line of docstring should be in imperative mood: \"Initializes the Google ADK environment with required API credentials.\"",
    "name": "non-imperative-mood",
    "noqa_row": 6,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D100",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py",
    "fix": null,
    "location": {
      "column": 1,
      "row": 1
    },
    "message": "Missing docstring in public module",
    "name": "undocumented-public-module",
    "noqa_row": 1,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-module"
  },
  {
    "cell": null,
    "code": "D202",
    "end_location": {
      "column": 64,
      "row": 13
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 5,
            "row": 14
          },
          "location": {
            "column": 64,
            "row": 13
          }
        }
      ],
      "message": "Remove blank line(s) after function docstring"
    },
    "location": {
      "column": 5,
      "row": 13
    },
    "message": "No blank lines allowed after function docstring (found 1)",
    "name": "blank-line-after-function",
    "noqa_row": 13,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blank-line-after-function"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 64,
      "row": 13
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 13
    },
    "message": "First line of docstring should be in imperative mood: \"Main execution function for code assessment workflow.\"",
    "name": "non-imperative-mood",
    "noqa_row": 13,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D103",
    "end_location": {
      "column": 9,
      "row": 66
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 66
    },
    "message": "Missing docstring in public function",
    "name": "undocumented-public-function",
    "noqa_row": 66,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-function"
  },
  {
    "cell": null,
    "code": "D100",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py",
    "fix": null,
    "location": {
      "column": 1,
      "row": 1
    },
    "message": "Missing docstring in public module",
    "name": "undocumented-public-module",
    "noqa_row": 1,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-module"
  },
  {
    "cell": null,
    "code": "D202",
    "end_location": {
      "column": 72,
      "row": 5
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 5,
            "row": 6
          },
          "location": {
            "column": 72,
            "row": 5
          }
        }
      ],
      "message": "Remove blank line(s) after function docstring"
    },
    "location": {
      "column": 5,
      "row": 5
    },
    "message": "No blank lines allowed after function docstring (found 1)",
    "name": "blank-line-after-function",
    "noqa_row": 5,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blank-line-after-function"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 72,
      "row": 5
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 5
    },
    "message": "First line of docstring should be in imperative mood: \"Converts markdow
... [truncated]
```

## Static Diagnostics
### Tool execution summary
| Tool | Status | Exit code |
|---|---|---:|
| ruff_correctness | ok | 1 |
| ruff_style | ok | 1 |
| pylint | ok | 20 |
| mypy | ok | 1 |
| bandit | ok | 0 |
| radon_mi | ok | 0 |
| radon_cc | ok | 0 |
| vulture | error | 3 |
| pytest | not_applicable | None |
| griffe | error | n/a |

Status counts: {'ok': 7, 'error': 2, 'timeout': 0, 'unavailable': 0, 'not_applicable': 1}.

#### ruff_correctness
```text
[
  {
    "cell": null,
    "code": "BLE001",
    "end_location": {
      "column": 21,
      "row": 29
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py",
    "fix": null,
    "location": {
      "column": 12,
      "row": 29
    },
    "message": "Do not catch blind exception: `Exception`",
    "name": "blind-except",
    "noqa_row": 29,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blind-except"
  },
  {
    "cell": null,
    "code": "F841",
    "end_location": {
      "column": 16,
      "row": 27
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 19,
            "row": 27
          },
          "location": {
            "column": 9,
            "row": 27
          }
        }
      ],
      "message": "Remove assignment to unused variable `session`"
    },
    "location": {
      "column": 9,
      "row": 27
    },
    "message": "Local variable `session` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 27,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
  },
  {
    "cell": null,
    "code": "F541",
    "end_location": {
      "column": 44,
      "row": 40
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\"🌐 Opening report in browser...\"",
          "end_location": {
            "column": 44,
            "row": 40
          },
          "location": {
            "column": 11,
            "row": 40
          }
        }
      ],
      "message": "Remove extraneous `f` prefix"
    },
    "location": {
      "column": 11,
      "row": 40
    },
    "message": "f-string without any placeholders",
    "name": "f-string-missing-placeholders",
    "noqa_row": 40,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/f-string-missing-placeholders"
  },
  {
    "cell": null,
    "code": "BLE001",
    "end_location": {
      "column": 21,
      "row": 15
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py",
    "fix": null,
    "location": {
      "column": 12,
      "row": 15
    },
    "message": "Do not catch blind exception: `Exception`",
    "name": "blind-except",
    "noqa_row": 15,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blind-except"
  },
  {
    "cell": null,
    "code": "BLE001",
    "end_location": {
      "column": 21,
      "row": 55
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py",
    "fix": null,
    "location": {
      "column": 12,
      "row": 55
    },
    "message": "Do not catch blind exception: `Exception`",
    "name": "blind-except",
    "noqa_row": 55,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blind-except"
  },
  {
    "cell": null,
    "code": "BLE001",
    "end_location": {
      "column": 21,
      "row": 67
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py",
    "fix": null,
    "location": {
      "column": 12,
      "row": 67
    },
    "message": "Do not catch blind exception: `Exception`",
    "name": "blind-except",
    "noqa_row": 67,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blind-except"
  }
]
```

#### ruff_style
```text
[
  {
    "cell": null,
    "code": "D100",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py",
    "fix": null,
    "location": {
      "column": 1,
      "row": 1
    },
    "message": "Missing docstring in public module",
    "name": "undocumented-public-module",
    "noqa_row": 1,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-module"
  },
  {
    "cell": null,
    "code": "D212",
    "end_location": {
      "column": 8,
      "row": 7
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 5,
            "row": 6
          },
          "location": {
            "column": 8,
            "row": 5
          }
        }
      ],
      "message": "Remove whitespace after opening quotes"
    },
    "location": {
      "column": 5,
      "row": 5
    },
    "message": "Multi-line docstring summary should start at the first line",
    "name": "multi-line-summary-first-line",
    "noqa_row": 7,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/multi-line-summary-first-line"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 7
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 5
    },
    "message": "First line of docstring should be in imperative mood: \"Opens the default web browser to the PayPal donation page for Code Broker.\"",
    "name": "non-imperative-mood",
    "noqa_row": 7,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D200",
    "end_location": {
      "column": 8,
      "row": 7
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "\"\"\"Opens the default web browser to the PayPal donation page for Code Broker.\"\"\"",
          "end_location": {
            "column": 8,
            "row": 7
          },
          "location": {
            "column": 5,
            "row": 5
          }
        }
      ],
      "message": "Reformat to one line"
    },
    "location": {
      "column": 5,
      "row": 5
    },
    "message": "One-line docstring should fit on one line",
    "name": "unnecessary-multiline-docstring",
    "noqa_row": 7,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unnecessary-multiline-docstring"
  },
  {
    "cell": null,
    "code": "D104",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/__init__.py",
    "fix": null,
    "location": {
      "column": 1,
      "row": 1
    },
    "message": "Missing docstring in public package",
    "name": "undocumented-public-package",
    "noqa_row": 1,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-package"
  },
  {
    "cell": null,
    "code": "D100",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py",
    "fix": null,
    "location": {
      "column": 1,
      "row": 1
    },
    "message": "Missing docstring in public module",
    "name": "undocumented-public-module",
    "noqa_row": 1,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-module"
  },
  {
    "cell": null,
    "code": "D100",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py",
    "fix": null,
    "location": {
      "column": 1,
      "row": 1
    },
    "message": "Missing docstring in public module",
    "name": "undocumented-public-module",
    "noqa_row": 1,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-module"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 80,
      "row": 6
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 6
    },
    "message": "First line of docstring should be in imperative mood: \"Initializes the Google ADK environment with required API credentials.\"",
    "name": "non-imperative-mood",
    "noqa_row": 6,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D100",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py",
    "fix": null,
    "location": {
      "column": 1,
      "row": 1
    },
    "message": "Missing docstring in public module",
    "name": "undocumented-public-module",
    "noqa_row": 1,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-module"
  },
  {
    "cell": null,
    "code": "D202",
    "end_location": {
      "column": 64,
      "row": 13
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 5,
            "row": 14
          },
          "location": {
            "column": 64,
            "row": 13
          }
        }
      ],
      "message": "Remove blank line(s) after function docstring"
    },
    "location": {
      "column": 5,
      "row": 13
    },
    "message": "No blank lines allowed after function docstring (found 1)",
    "name": "blank-line-after-function",
    "noqa_row": 13,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blank-line-after-function"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 64,
      "row": 13
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 13
    },
    "message": "First line of docstring should be in imperative mood: \"Main execution function for code assessment workflow.\"",
    "name": "non-imperative-mood",
    "noqa_row": 13,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D103",
    "end_location": {
      "column": 9,
      "row": 66
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 66
    },
    "message": "Missing docstring in public function",
    "name": "undocumented-public-function",
    "noqa_row": 66,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-function"
  },
  {
    "cell": null,
    "code": "D100",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py",
    "fix": null,
    "location": {
      "column": 1,
      "row": 1
    },
    "message": "Missing docstring in public module",
    "name": "undocumented-public-module",
    "noqa_row": 1,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-module"
  },
  {
    "cell": null,
    "code": "D202",
    "end_location": {
      "column": 72,
      "row": 5
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 5,
            "row": 6
          },
          "location": {
            "column": 72,
            "row": 5
          }
        }
      ],
      "message": "Remove blank line(s) after function docstring"
    },
    "location": {
      "column": 5,
      "row": 5
    },
    "message": "No blank lines allowed after function docstring (found 1)",
    "name": "blank-line-after-function",
    "noqa_row": 5,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blank-line-after-function"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 72,
      "row": 5
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 5
    },
    "message": "First line of docstring should be in imperative mood: \"Converts markdow
... [truncated]
```

#### pylint
```text
************* Module donate_script
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:11:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:19:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:22:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:25:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:1:0: C0114: Missing module docstring (missing-module-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:29:11: W0718: Catching too general exception Exception (broad-exception-caught)
************* Module src.code_broker.tools
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:22:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:75:0: C0304: Final newline missing (missing-final-newline)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:1:0: C0114: Missing module docstring (missing-module-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:15:11: W0718: Catching too general exception Exception (broad-exception-caught)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:55:11: W0718: Catching too general exception Exception (broad-exception-caught)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:67:11: W0718: Catching too general exception Exception (broad-exception-caught)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:75:4: W0107: Unnecessary pass statement (unnecessary-pass)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py:70:28: W0613: Unused argument 'path' (unused-argument)
************* Module src.code_broker.agents
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py:116:0: C0304: Final newline missing (missing-final-newline)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py:1:0: C0114: Missing module docstring (missing-module-docstring)
************* Module src.code_broker.report
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:6:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:30:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:34:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:37:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:41:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:42:0: C0304: Final newline missing (missing-final-newline)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:1:0: C0114: Missing module docstring (missing-module-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py:40:10: W1309: Using an f-string that does not have any interpolated variables (f-string-without-interpolation)
************* Module src.code_broker.config
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py:10:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py:15:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py:18:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py:27:0: C0304: Final newline missing (missing-final-newline)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py:1:0: C0114: Missing module docstring (missing-module-docstring)
************* Module src.code_broker.main
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:14:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:40:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:46:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:50:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:71:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:76:0: C0304: Final newline missing (missing-final-newline)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:1:0: C0114: Missing module docstring (missing-module-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:30:4: W0702: No exception type(s) specified (bare-except)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:27:8: W0612: Unused variable 'session' (unused-variable)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:66:0: C0116: Missing function or method docstring (missing-function-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py:67:4: C0415: Import outside toplevel (sys) (import-outside-toplevel)

------------------------------------------------------------------
Your code has been rated at 7.42/10 (previous run: 7.42/10, +0.00)


```

#### mypy
```text
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py", "line": 70, "column": 0, "end_line": 75, "end_column": 8, "message": "Missing return statement", "hint": null, "code": "empty-body", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py", "line": 35, "column": 10, "end_line": 35, "end_column": 22, "message": "Argument \"tools\" to \"LlmAgent\" has incompatible type \"list[FunctionTool]\"; expected \"list[Callable[..., Any] | BaseTool | BaseToolset]\"", "hint": "\"list\" is invariant -- see https://mypy.readthedocs.io/en/stable/common_issues.html#variance\nConsider using \"Sequence\" instead, which is covariant", "code": "arg-type", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py", "line": 53, "column": 10, "end_line": 53, "end_column": 22, "message": "Argument \"tools\" to \"LlmAgent\" has incompatible type \"list[FunctionTool]\"; expected \"list[Callable[..., Any] | BaseTool | BaseToolset]\"", "hint": "\"list\" is invariant -- see https://mypy.readthedocs.io/en/stable/common_issues.html#variance\nConsider using \"Sequence\" instead, which is covariant", "code": "arg-type", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py", "line": 69, "column": 10, "end_line": 69, "end_column": 22, "message": "Argument \"tools\" to \"LlmAgent\" has incompatible type \"list[FunctionTool]\"; expected \"list[Callable[..., Any] | BaseTool | BaseToolset]\"", "hint": "\"list\" is invariant -- see https://mypy.readthedocs.io/en/stable/common_issues.html#variance\nConsider using \"Sequence\" instead, which is covariant", "code": "arg-type", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py", "line": 57, "column": 46, "end_line": 57, "end_column": 65, "message": "Item \"None\" of \"list[Part] | None\" has no attribute \"__iter__\" (not iterable)", "hint": null, "code": "union-attr", "severity": "error"}

```

#### bandit
```text
{
  "errors": [],
  "generated_at": "2026-12-17T22:41:25Z",
  "metrics": {
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 27,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/__init__.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 0,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 92,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 21,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 60,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 36,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 63,
      "nosec": 0,
      "skipped_tests": 0
    },
    "_totals": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 299,
      "nosec": 0,
      "skipped_tests": 0
    }
  },
  "results": []
}
```

#### radon_mi
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py": {"mi": 87.90069784358332, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py": {"mi": 61.763449149969425, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/agents.py": {"mi": 100.0, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py": {"mi": 70.12255641434336, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/__init__.py": {"mi": 100.0, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py": {"mi": 83.58134051591627, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py": {"mi": 60.067543415845805, "rank": "A"}}

```

#### radon_cc
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py": [{"type": "function", "rank": "A", "name": "open_donation_page", "complexity": 2, "endline": 31, "lineno": 4, "col_offset": 0, "closures": []}], "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/tools.py": [{"type": "function", "rank": "B", "name": "read_github_repository", "complexity": 6, "endline": 58, "lineno": 32, "col_offset": 0, "closures": []}, {"type": "function", "rank": "A", "name": "read_directory_files", "complexity": 5, "endline": 30, "lineno": 18, "col_offset": 0, "closures": []}, {"type": "function", "rank": "A", "name": "read_file", "complexity": 3, "endline": 16, "lineno": 8, "col_offset": 0, "closures": []}, {"type": "function", "rank": "A", "name": "cleanup_temp_directory", "complexity": 3, "endline": 68, "lineno": 60, "col_offset": 0, "closures": []}, {"type": "function", "rank": "A", "name": "get_linting_score", "complexity": 1, "endline": 75, "lineno": 70, "col_offset": 0, "closures": []}], "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/report.py": [{"type": "function", "rank": "A", "name": "display_report_in_browser", "complexity": 1, "endline": 42, "lineno": 4, "col_offset": 0, "closures": []}], "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/config.py": [{"type": "function", "rank": "A", "name": "initialize_adk_model", "complexity": 4, "endline": 19, "lineno": 5, "col_offset": 0, "closures": []}], "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/src/code_broker/main.py": [{"type": "function", "rank": "B", "name": "assess_code", "complexity": 10, "endline": 64, "lineno": 12, "col_offset": 0, "closures": []}, {"type": "function", "rank": "A", "name": "main", "complexity": 2, "endline": 73, "lineno": 66, "col_offset": 0, "closures": []}]}

```

#### vulture
```text
Tool error: unknown error
```

#### pytest
```text
Unavailable: No test_*.py files found under the target root.
```

#### griffe
```text
Tool error: Griffe could not complete inspection: Could not resolve alias Code_broker_pkg.donate_script.webbrowser pointing at webbrowser (in /home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/Code_broker_pkg/donate_script.py:1)
```
