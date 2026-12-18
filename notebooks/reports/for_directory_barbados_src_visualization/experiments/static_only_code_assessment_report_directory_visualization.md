# Code Assessment Report (Static Diagnostics Baseline)

## 2. Code Correctness Assessment
### Security
```text
{
  "errors": [],
  "generated_at": "2026-12-17T20:23:28Z",
  "metrics": {
    "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/date_congestion.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 74,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/time_congestion.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 71,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion.py": {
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
    "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 73,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_line.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 62,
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
      "loc": 340,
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
    "code": "B007",
    "end_location": {
      "column": 21,
      "row": 66
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "_label",
          "end_location": {
            "column": 21,
            "row": 66
          },
          "location": {
            "column": 16,
            "row": 66
          }
        }
      ],
      "message": "Rename unused `label` to `_label`"
    },
    "location": {
      "column": 16,
      "row": 66
    },
    "message": "Loop control variable `label` not used within loop body",
    "name": "unused-loop-control-variable",
    "noqa_row": 66,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-loop-control-variable"
  },
  {
    "cell": null,
    "code": "B905",
    "end_location": {
      "column": 77,
      "row": 66
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": ", strict=False",
          "end_location": {
            "column": 76,
            "row": 66
          },
          "location": {
            "column": 76,
            "row": 66
          }
        }
      ],
      "message": "Add explicit value for parameter `strict=`"
    },
    "location": {
      "column": 25,
      "row": 66
    },
    "message": "`zip()` without an explicit `strict=` parameter",
    "name": "zip-without-explicit-strict",
    "noqa_row": 66,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/zip-without-explicit-strict"
  }
]
```

### Resource Efficiency
```text
{"/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 8, "name": "visualize_downsampled_congestion", "complexity": 4, "endline": 103, "closures": []}], "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_line.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 7, "name": "visualize_full_range_congestion", "complexity": 3, "endline": 83, "closures": []}], "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/date_congestion.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 14, "name": "generate_date_congestion_plot", "complexity": 2, "endline": 93, "closures": []}, {"type": "function", "rank": "A", "col_offset": 0, "lineno": 96, "name": "main", "complexity": 2, "endline": 108, "closures": []}], "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 12, "name": "visualize_congestion", "complexity": 2, "endline": 79, "closures": []}], "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/time_congestion.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 94, "name": "main", "complexity": 2, "endline": 106, "closures": []}, {"type": "function", "rank": "A", "col_offset": 0, "lineno": 14, "name": "generate_time_congestion_plot", "complexity": 1, "endline": 91, "closures": []}]}

```

## 3. Code Style Assessment
### Maintainability
```text
{"/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py": {"mi": 74.12783445924144, "rank": "A"}, "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_line.py": {"mi": 75.90910164794055, "rank": "A"}, "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/date_congestion.py": {"mi": 87.75460809337339, "rank": "A"}, "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion.py": {"mi": 79.75076206170901, "rank": "A"}, "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/time_congestion.py": {"mi": 82.84214274878977, "rank": "A"}}

```

### Linting
**Ruff Style**
```text
[
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 20
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/date_congestion.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 15
    },
    "message": "First line of docstring should be in imperative mood: \"Generates a plot of entrance congestion rate against date.\"",
    "name": "non-imperative-mood",
    "noqa_row": 20,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 17
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/date_congestion.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 20
          },
          "location": {
            "column": 1,
            "row": 20
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 17
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 20,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 73,
      "row": 97
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/date_congestion.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 97
    },
    "message": "First line of docstring should be in imperative mood: \"Main entry point for the date-congestion visualization script.\"",
    "name": "non-imperative-mood",
    "noqa_row": 97,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 20
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/time_congestion.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 15
    },
    "message": "First line of docstring should be in imperative mood: \"Generates a plot of entrance congestion rate against video time.\"",
    "name": "non-imperative-mood",
    "noqa_row": 20,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 17
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/time_congestion.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 20
          },
          "location": {
            "column": 1,
            "row": 20
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 17
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 20,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 57,
      "row": 95
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/time_congestion.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 95
    },
    "message": "First line of docstring should be in imperative mood: \"Main entry point for the visualization script.\"",
    "name": "non-imperative-mood",
    "noqa_row": 95,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 18
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 13
    },
    "message": "First line of docstring should be in imperative mood: \"Generates congestion plots for each day in the dataset.\"",
    "name": "non-imperative-mood",
    "noqa_row": 18,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 15
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 18
          },
          "location": {
            "column": 1,
            "row": 18
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 15
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 18,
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
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py",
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
      "column": 8,
      "row": 15
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 9
    },
    "message": "First line of docstring should be in imperative mood: \"Generates downsampled line plots (average of N elements).\"",
    "name": "non-imperative-mood",
    "noqa_row": 15,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 11
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 15
          },
          "location": {
            "column": 1,
            "row": 15
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 11
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 15,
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
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_line.py",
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
      "column": 8,
      "row": 13
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_line.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 8
    },
    "message": "First line of docstring should be in imperative mood: \"Generates continuous line plots for the full range of data.\"",
    "name": "non-imperative-mood",
    "noqa_row": 13,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 10
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_line.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 13
          },
          "location": {
            "column": 1,
            "row": 13
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 10
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 13,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  }
]
```

## Static Diagnostics
### Tool execution summary
| Tool | Status | Exit code |
|---|---|---:|
| ruff_correctness | ok | 1 |
| ruff_style | ok | 1 |
| pylint | error | 30 |
| mypy | ok | 0 |
| bandit | ok | 0 |
| radon_mi | ok | 0 |
| radon_cc | ok | 0 |
| vulture | error | 3 |
| pytest | not_applicable | None |
| griffe | error | n/a |

Status counts: {'ok': 6, 'error': 3, 'timeout': 0, 'unavailable': 0, 'not_applicable': 1}.

#### ruff_correctness
```text
[
  {
    "cell": null,
    "code": "B007",
    "end_location": {
      "column": 21,
      "row": 66
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "_label",
          "end_location": {
            "column": 21,
            "row": 66
          },
          "location": {
            "column": 16,
            "row": 66
          }
        }
      ],
      "message": "Rename unused `label` to `_label`"
    },
    "location": {
      "column": 16,
      "row": 66
    },
    "message": "Loop control variable `label` not used within loop body",
    "name": "unused-loop-control-variable",
    "noqa_row": 66,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-loop-control-variable"
  },
  {
    "cell": null,
    "code": "B905",
    "end_location": {
      "column": 77,
      "row": 66
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": ", strict=False",
          "end_location": {
            "column": 76,
            "row": 66
          },
          "location": {
            "column": 76,
            "row": 66
          }
        }
      ],
      "message": "Add explicit value for parameter `strict=`"
    },
    "location": {
      "column": 25,
      "row": 66
    },
    "message": "`zip()` without an explicit `strict=` parameter",
    "name": "zip-without-explicit-strict",
    "noqa_row": 66,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/zip-without-explicit-strict"
  }
]
```

#### ruff_style
```text
[
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 20
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/date_congestion.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 15
    },
    "message": "First line of docstring should be in imperative mood: \"Generates a plot of entrance congestion rate against date.\"",
    "name": "non-imperative-mood",
    "noqa_row": 20,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 17
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/date_congestion.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 20
          },
          "location": {
            "column": 1,
            "row": 20
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 17
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 20,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 73,
      "row": 97
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/date_congestion.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 97
    },
    "message": "First line of docstring should be in imperative mood: \"Main entry point for the date-congestion visualization script.\"",
    "name": "non-imperative-mood",
    "noqa_row": 97,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 20
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/time_congestion.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 15
    },
    "message": "First line of docstring should be in imperative mood: \"Generates a plot of entrance congestion rate against video time.\"",
    "name": "non-imperative-mood",
    "noqa_row": 20,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 17
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/time_congestion.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 20
          },
          "location": {
            "column": 1,
            "row": 20
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 17
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 20,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 57,
      "row": 95
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/time_congestion.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 95
    },
    "message": "First line of docstring should be in imperative mood: \"Main entry point for the visualization script.\"",
    "name": "non-imperative-mood",
    "noqa_row": 95,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 18
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 13
    },
    "message": "First line of docstring should be in imperative mood: \"Generates congestion plots for each day in the dataset.\"",
    "name": "non-imperative-mood",
    "noqa_row": 18,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 15
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 18
          },
          "location": {
            "column": 1,
            "row": 18
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 15
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 18,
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
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py",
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
      "column": 8,
      "row": 15
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 9
    },
    "message": "First line of docstring should be in imperative mood: \"Generates downsampled line plots (average of N elements).\"",
    "name": "non-imperative-mood",
    "noqa_row": 15,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 11
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 15
          },
          "location": {
            "column": 1,
            "row": 15
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 11
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 15,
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
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_line.py",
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
      "column": 8,
      "row": 13
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_line.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 8
    },
    "message": "First line of docstring should be in imperative mood: \"Generates continuous line plots for the full range of data.\"",
    "name": "non-imperative-mood",
    "noqa_row": 13,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 10
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_line.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 13
          },
          "location": {
            "column": 1,
            "row": 13
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 10
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 13,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  }
]
```

#### pylint
```text
Tool error: unknown error
```

#### bandit
```text
{
  "errors": [],
  "generated_at": "2026-12-17T20:23:28Z",
  "metrics": {
    "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/date_congestion.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 74,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/time_congestion.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 71,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion.py": {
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
    "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 73,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_line.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 62,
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
      "loc": 340,
      "nosec": 0,
      "skipped_tests": 0
    }
  },
  "results": []
}
```

#### radon_mi
```text
{"/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py": {"mi": 74.12783445924144, "rank": "A"}, "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_line.py": {"mi": 75.90910164794055, "rank": "A"}, "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/date_congestion.py": {"mi": 87.75460809337339, "rank": "A"}, "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion.py": {"mi": 79.75076206170901, "rank": "A"}, "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/time_congestion.py": {"mi": 82.84214274878977, "rank": "A"}}

```

#### radon_cc
```text
{"/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 8, "name": "visualize_downsampled_congestion", "complexity": 4, "endline": 103, "closures": []}], "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_line.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 7, "name": "visualize_full_range_congestion", "complexity": 3, "endline": 83, "closures": []}], "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/date_congestion.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 14, "name": "generate_date_congestion_plot", "complexity": 2, "endline": 93, "closures": []}, {"type": "function", "rank": "A", "col_offset": 0, "lineno": 96, "name": "main", "complexity": 2, "endline": 108, "closures": []}], "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 12, "name": "visualize_congestion", "complexity": 2, "endline": 79, "closures": []}], "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/time_congestion.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 94, "name": "main", "complexity": 2, "endline": 106, "closures": []}, {"type": "function", "rank": "A", "col_offset": 0, "lineno": 14, "name": "generate_time_congestion_plot", "complexity": 1, "endline": 91, "closures": []}]}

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
Tool error: Griffe could not complete inspection: Could not resolve alias visualization.visualize_congestion_downsampled.os pointing at os (in /home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/visualization/visualize_congestion_downsampled.py:2)
```
