# Code Assessment Report (Static Diagnostics Baseline)

## 2. Code Correctness Assessment
### Security
```text
{
  "errors": [],
  "generated_at": "2026-12-17T21:33:40Z",
  "metrics": {
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py": {
      "CONFIDENCE.HIGH": 2,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 1,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 1,
      "SEVERITY.LOW": 2,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 59,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/__init__.py": {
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
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 26,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/pylinter.py": {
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
    "_totals": {
      "CONFIDENCE.HIGH": 2,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 1,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 1,
      "SEVERITY.LOW": 2,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 85,
      "nosec": 0,
      "skipped_tests": 0
    }
  },
  "results": [
    {
      "code": "3 import os\n4 import subprocess\n5 from flask import Flask, jsonify, request\n",
      "col_offset": 0,
      "end_col_offset": 17,
      "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 78,
        "link": "https://cwe.mitre.org/data/definitions/78.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Consider possible security implications associated with the subprocess module.",
      "line_number": 4,
      "line_range": [
        4
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess",
      "test_id": "B404",
      "test_name": "blacklist"
    },
    {
      "code": "51             tool_script_path = os.path.join(script_dir, \"tools\", \"csv_reader.py\")\n52             result = subprocess.run(\n53                 [sys.executable, tool_script_path, filepath],\n54                 capture_output=True,\n55                 text=True,\n56                 check=True\n57             )\n58             # Assuming your csv_reader.py script prints a JSON string\n",
      "col_offset": 21,
      "end_col_offset": 13,
      "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 78,
        "link": "https://cwe.mitre.org/data/definitions/78.html"
      },
      "issue_severity": "LOW",
      "issue_text": "subprocess call - check for execution of untrusted input.",
      "line_number": 52,
      "line_range": [
        52,
        53,
        54,
        55,
        56,
        57
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html",
      "test_id": "B603",
      "test_name": "subprocess_without_shell_equals_true"
    },
    {
      "code": "74     # You can change the port here if needed.\n75     app.run(port=5000, debug=True)\n",
      "col_offset": 4,
      "end_col_offset": 34,
      "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 94,
        "link": "https://cwe.mitre.org/data/definitions/94.html"
      },
      "issue_severity": "HIGH",
      "issue_text": "A Flask app appears to be run with debug=True, which exposes the Werkzeug debugger and allows the execution of arbitrary code.",
      "line_number": 75,
      "line_range": [
        75
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b201_flask_debug_true.html",
      "test_id": "B201",
      "test_name": "flask_debug_true"
    }
  ]
}
```

### Ruff Correctness Findings
```text
[
  {
    "cell": null,
    "code": "PERF402",
    "end_location": {
      "column": 33,
      "row": 20
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py",
    "fix": null,
    "location": {
      "column": 17,
      "row": 20
    },
    "message": "Use `list` or `list.copy` to create a copy of a list",
    "name": "manual-list-copy",
    "noqa_row": 20,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/manual-list-copy"
  },
  {
    "cell": null,
    "code": "BLE001",
    "end_location": {
      "column": 21,
      "row": 29
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py",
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
  }
]
```

### Resource Efficiency
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py": [{"type": "function", "rank": "B", "lineno": 34, "col_offset": 0, "endline": 71, "name": "call_tool", "complexity": 6, "closures": []}, {"type": "function", "rank": "A", "lineno": 29, "col_offset": 0, "endline": 31, "name": "list_tools", "complexity": 1, "closures": []}], "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py": [{"type": "function", "rank": "A", "lineno": 5, "col_offset": 0, "endline": 31, "name": "read_csv_to_json", "complexity": 4, "closures": []}]}

```

## 3. Code Style Assessment
### Maintainability
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py": {"mi": 74.77015704376385, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/pylinter.py": {"mi": 100.0, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py": {"mi": 89.69836126792914, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/__init__.py": {"mi": 100.0, "rank": "A"}}

```

### Linting
**Pylint**
```text
************* Module my_mcp_server.app
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py:65:0: C0301: Line too long (133/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py:67:0: C0301: Line too long (105/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py:69:0: C0301: Line too long (105/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py:75:0: C0304: Final newline missing (missing-final-newline)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py:1:0: C0114: Missing module docstring (missing-module-docstring)
************* Module my_mcp_server.tools.csv_reader
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py:17:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py:24:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py:1:0: C0114: Missing module docstring (missing-module-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py:29:11: W0718: Catching too general exception Exception (broad-exception-caught)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py:14:13: W1514: Using open without explicitly specifying an encoding (unspecified-encoding)

------------------------------------------------------------------
Your code has been rated at 8.18/10 (previous run: 8.18/10, +0.00)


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
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py",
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
    "code": "D104",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/__init__.py",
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
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py",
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
      "row": 11
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 5,
            "row": 7
          },
          "location": {
            "column": 8,
            "row": 6
          }
        }
      ],
      "message": "Remove whitespace after opening quotes"
    },
    "location": {
      "column": 5,
      "row": 6
    },
    "message": "Multi-line docstring summary should start at the first line",
    "name": "multi-line-summary-first-line",
    "noqa_row": 11,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/multi-line-summary-first-line"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 11
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 6
    },
    "message": "First line of docstring should be in imperative mood: \"Reads a CSV file and returns its contents as a JSON array of rows.\"",
    "name": "non-imperative-mood",
    "noqa_row": 11,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 9
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 11
          },
          "location": {
            "column": 1,
            "row": 11
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 9
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 11,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D100",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/pylinter.py",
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
  }
]
```

## Static Diagnostics
### Tool execution summary
| Tool | Status | Exit code |
|---|---|---:|
| ruff_correctness | ok | 1 |
| ruff_style | ok | 1 |
| pylint | ok | 20 |
| mypy | ok | 0 |
| bandit | ok | 1 |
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
    "code": "PERF402",
    "end_location": {
      "column": 33,
      "row": 20
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py",
    "fix": null,
    "location": {
      "column": 17,
      "row": 20
    },
    "message": "Use `list` or `list.copy` to create a copy of a list",
    "name": "manual-list-copy",
    "noqa_row": 20,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/manual-list-copy"
  },
  {
    "cell": null,
    "code": "BLE001",
    "end_location": {
      "column": 21,
      "row": 29
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py",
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
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py",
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
    "code": "D104",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/__init__.py",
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
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py",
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
      "row": 11
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 5,
            "row": 7
          },
          "location": {
            "column": 8,
            "row": 6
          }
        }
      ],
      "message": "Remove whitespace after opening quotes"
    },
    "location": {
      "column": 5,
      "row": 6
    },
    "message": "Multi-line docstring summary should start at the first line",
    "name": "multi-line-summary-first-line",
    "noqa_row": 11,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/multi-line-summary-first-line"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 11
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 6
    },
    "message": "First line of docstring should be in imperative mood: \"Reads a CSV file and returns its contents as a JSON array of rows.\"",
    "name": "non-imperative-mood",
    "noqa_row": 11,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 9
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 11
          },
          "location": {
            "column": 1,
            "row": 11
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 9
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 11,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D100",
    "end_location": {
      "column": 1,
      "row": 1
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/pylinter.py",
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
  }
]
```

#### pylint
```text
************* Module my_mcp_server.app
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py:65:0: C0301: Line too long (133/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py:67:0: C0301: Line too long (105/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py:69:0: C0301: Line too long (105/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py:75:0: C0304: Final newline missing (missing-final-newline)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py:1:0: C0114: Missing module docstring (missing-module-docstring)
************* Module my_mcp_server.tools.csv_reader
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py:17:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py:24:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py:1:0: C0114: Missing module docstring (missing-module-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py:29:11: W0718: Catching too general exception Exception (broad-exception-caught)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py:14:13: W1514: Using open without explicitly specifying an encoding (unspecified-encoding)

------------------------------------------------------------------
Your code has been rated at 8.18/10 (previous run: 8.18/10, +0.00)


```

#### bandit
```text
{
  "errors": [],
  "generated_at": "2026-12-17T21:33:40Z",
  "metrics": {
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py": {
      "CONFIDENCE.HIGH": 2,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 1,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 1,
      "SEVERITY.LOW": 2,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 59,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/__init__.py": {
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
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 26,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/pylinter.py": {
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
    "_totals": {
      "CONFIDENCE.HIGH": 2,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 1,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 1,
      "SEVERITY.LOW": 2,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 85,
      "nosec": 0,
      "skipped_tests": 0
    }
  },
  "results": [
    {
      "code": "3 import os\n4 import subprocess\n5 from flask import Flask, jsonify, request\n",
      "col_offset": 0,
      "end_col_offset": 17,
      "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 78,
        "link": "https://cwe.mitre.org/data/definitions/78.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Consider possible security implications associated with the subprocess module.",
      "line_number": 4,
      "line_range": [
        4
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess",
      "test_id": "B404",
      "test_name": "blacklist"
    },
    {
      "code": "51             tool_script_path = os.path.join(script_dir, \"tools\", \"csv_reader.py\")\n52             result = subprocess.run(\n53                 [sys.executable, tool_script_path, filepath],\n54                 capture_output=True,\n55                 text=True,\n56                 check=True\n57             )\n58             # Assuming your csv_reader.py script prints a JSON string\n",
      "col_offset": 21,
      "end_col_offset": 13,
      "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 78,
        "link": "https://cwe.mitre.org/data/definitions/78.html"
      },
      "issue_severity": "LOW",
      "issue_text": "subprocess call - check for execution of untrusted input.",
      "line_number": 52,
      "line_range": [
        52,
        53,
        54,
        55,
        56,
        57
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html",
      "test_id": "B603",
      "test_name": "subprocess_without_shell_equals_true"
    },
    {
      "code": "74     # You can change the port here if needed.\n75     app.run(port=5000, debug=True)\n",
      "col_offset": 4,
      "end_col_offset": 34,
      "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 94,
        "link": "https://cwe.mitre.org/data/definitions/94.html"
      },
      "issue_severity": "HIGH",
      "issue_text": "A Flask app appears to be run with debug=True, which exposes the Werkzeug debugger and allows the execution of arbitrary code.",
      "line_number": 75,
      "line_range": [
        75
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b201_flask_debug_true.html",
      "test_id": "B201",
      "test_name": "flask_debug_true"
    }
  ]
}
```

#### radon_mi
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py": {"mi": 74.77015704376385, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/pylinter.py": {"mi": 100.0, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py": {"mi": 89.69836126792914, "rank": "A"}, "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/__init__.py": {"mi": 100.0, "rank": "A"}}

```

#### radon_cc
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py": [{"type": "function", "rank": "B", "lineno": 34, "col_offset": 0, "endline": 71, "name": "call_tool", "complexity": 6, "closures": []}, {"type": "function", "rank": "A", "lineno": 29, "col_offset": 0, "endline": 31, "name": "list_tools", "complexity": 1, "closures": []}], "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/tools/csv_reader.py": [{"type": "function", "rank": "A", "lineno": 5, "col_offset": 0, "endline": 31, "name": "read_csv_to_json", "complexity": 4, "closures": []}]}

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
Tool error: Griffe could not complete inspection: Could not resolve alias MCP_server.my_mcp_server.app.sys pointing at sys (in /home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/data/MCP_server/my_mcp_server/app.py:1)
```
