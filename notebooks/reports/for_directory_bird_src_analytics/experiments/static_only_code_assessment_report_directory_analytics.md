# Code Assessment Report (Static Diagnostics Baseline)

## 2. Code Correctness Assessment
### Security
```text
{
  "errors": [],
  "generated_at": "2026-12-17T15:40:25Z",
  "metrics": {
    "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 41,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 41,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 41,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/latitude_distribution.py": {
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
    "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/longitude_distribution.py": {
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
    "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 41,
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
      "loc": 236,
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
    "code": "F841",
    "end_location": {
      "column": 7,
      "row": 32
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 10,
            "row": 32
          },
          "location": {
            "column": 5,
            "row": 32
          }
        }
      ],
      "message": "Remove assignment to unused variable `ax`"
    },
    "location": {
      "column": 5,
      "row": 32
    },
    "message": "Local variable `ax` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 32,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
  },
  {
    "cell": null,
    "code": "F841",
    "end_location": {
      "column": 7,
      "row": 31
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 10,
            "row": 31
          },
          "location": {
            "column": 5,
            "row": 31
          }
        }
      ],
      "message": "Remove assignment to unused variable `ax`"
    },
    "location": {
      "column": 5,
      "row": 31
    },
    "message": "Local variable `ax` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 31,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
  },
  {
    "cell": null,
    "code": "F841",
    "end_location": {
      "column": 7,
      "row": 31
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 10,
            "row": 31
          },
          "location": {
            "column": 5,
            "row": 31
          }
        }
      ],
      "message": "Remove assignment to unused variable `ax`"
    },
    "location": {
      "column": 5,
      "row": 31
    },
    "message": "Local variable `ax` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 31,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
  },
  {
    "cell": null,
    "code": "F841",
    "end_location": {
      "column": 7,
      "row": 31
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 10,
            "row": 31
          },
          "location": {
            "column": 5,
            "row": 31
          }
        }
      ],
      "message": "Remove assignment to unused variable `ax`"
    },
    "location": {
      "column": 5,
      "row": 31
    },
    "message": "Local variable `ax` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 31,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
  }
]
```

### Resource Efficiency
```text
{"/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py": [{"type": "function", "rank": "A", "complexity": 1, "name": "plot_common_name_distribution", "lineno": 13, "col_offset": 0, "endline": 46, "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py": [{"type": "function", "rank": "A", "complexity": 1, "name": "plot_scientific_name_distribution", "lineno": 13, "col_offset": 0, "endline": 46, "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py": [{"type": "function", "rank": "A", "complexity": 1, "name": "plot_class_name_distribution", "lineno": 13, "col_offset": 0, "endline": 46, "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/latitude_distribution.py": [{"type": "function", "rank": "A", "complexity": 1, "name": "plot_latitude_distribution", "lineno": 13, "col_offset": 0, "endline": 41, "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py": [{"type": "function", "rank": "A", "complexity": 1, "name": "plot_class_distribution", "lineno": 13, "col_offset": 0, "endline": 47, "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/longitude_distribution.py": [{"type": "function", "rank": "A", "complexity": 1, "name": "plot_longitude_distribution", "lineno": 13, "col_offset": 0, "endline": 41, "closures": []}]}

```

## 3. Code Style Assessment
### Maintainability
```text
{"/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py": {"mi": 87.63587702195409, "rank": "A"}, "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py": {"mi": 87.63587702195409, "rank": "A"}, "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py": {"mi": 87.63587702195409, "rank": "A"}, "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/latitude_distribution.py": {"mi": 87.40978056307257, "rank": "A"}, "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py": {"mi": 87.22905684477679, "rank": "A"}, "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/longitude_distribution.py": {"mi": 87.40978056307257, "rank": "A"}}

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
      "row": 19
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 14
    },
    "message": "First line of docstring should be in imperative mood: \"Reads training metadata and saves a bar chart of class counts.\"",
    "name": "non-imperative-mood",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 16
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 19
          },
          "location": {
            "column": 1,
            "row": 19
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 16
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 19
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 14
    },
    "message": "First line of docstring should be in imperative mood: \"Reads training metadata and saves a bar chart of class name counts.\"",
    "name": "non-imperative-mood",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 16
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 19
          },
          "location": {
            "column": 1,
            "row": 19
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 16
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 19
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 14
    },
    "message": "First line of docstring should be in imperative mood: \"Reads training metadata and saves a bar chart of all common name counts.\"",
    "name": "non-imperative-mood",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 16
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 19
          },
          "location": {
            "column": 1,
            "row": 19
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 16
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 19
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/latitude_distribution.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 14
    },
    "message": "First line of docstring should be in imperative mood: \"Reads training metadata and saves a histogram of latitude coordinates.\"",
    "name": "non-imperative-mood",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 16
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/latitude_distribution.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 19
          },
          "location": {
            "column": 1,
            "row": 19
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 16
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 19
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/longitude_distribution.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 14
    },
    "message": "First line of docstring should be in imperative mood: \"Reads training metadata and saves a histogram of longitude coordinates.\"",
    "name": "non-imperative-mood",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 16
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/longitude_distribution.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 19
          },
          "location": {
            "column": 1,
            "row": 19
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 16
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 19
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 14
    },
    "message": "First line of docstring should be in imperative mood: \"Reads training metadata and saves a bar chart of all scientific name counts.\"",
    "name": "non-imperative-mood",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 16
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 19
          },
          "location": {
            "column": 1,
            "row": 19
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 16
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 19,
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
    "code": "F841",
    "end_location": {
      "column": 7,
      "row": 32
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 10,
            "row": 32
          },
          "location": {
            "column": 5,
            "row": 32
          }
        }
      ],
      "message": "Remove assignment to unused variable `ax`"
    },
    "location": {
      "column": 5,
      "row": 32
    },
    "message": "Local variable `ax` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 32,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
  },
  {
    "cell": null,
    "code": "F841",
    "end_location": {
      "column": 7,
      "row": 31
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 10,
            "row": 31
          },
          "location": {
            "column": 5,
            "row": 31
          }
        }
      ],
      "message": "Remove assignment to unused variable `ax`"
    },
    "location": {
      "column": 5,
      "row": 31
    },
    "message": "Local variable `ax` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 31,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
  },
  {
    "cell": null,
    "code": "F841",
    "end_location": {
      "column": 7,
      "row": 31
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 10,
            "row": 31
          },
          "location": {
            "column": 5,
            "row": 31
          }
        }
      ],
      "message": "Remove assignment to unused variable `ax`"
    },
    "location": {
      "column": 5,
      "row": 31
    },
    "message": "Local variable `ax` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 31,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
  },
  {
    "cell": null,
    "code": "F841",
    "end_location": {
      "column": 7,
      "row": 31
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 10,
            "row": 31
          },
          "location": {
            "column": 5,
            "row": 31
          }
        }
      ],
      "message": "Remove assignment to unused variable `ax`"
    },
    "location": {
      "column": 5,
      "row": 31
    },
    "message": "Local variable `ax` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 31,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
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
      "row": 19
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 14
    },
    "message": "First line of docstring should be in imperative mood: \"Reads training metadata and saves a bar chart of class counts.\"",
    "name": "non-imperative-mood",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 16
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 19
          },
          "location": {
            "column": 1,
            "row": 19
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 16
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 19
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 14
    },
    "message": "First line of docstring should be in imperative mood: \"Reads training metadata and saves a bar chart of class name counts.\"",
    "name": "non-imperative-mood",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 16
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 19
          },
          "location": {
            "column": 1,
            "row": 19
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 16
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 19
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 14
    },
    "message": "First line of docstring should be in imperative mood: \"Reads training metadata and saves a bar chart of all common name counts.\"",
    "name": "non-imperative-mood",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 16
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 19
          },
          "location": {
            "column": 1,
            "row": 19
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 16
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 19
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/latitude_distribution.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 14
    },
    "message": "First line of docstring should be in imperative mood: \"Reads training metadata and saves a histogram of latitude coordinates.\"",
    "name": "non-imperative-mood",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 16
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/latitude_distribution.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 19
          },
          "location": {
            "column": 1,
            "row": 19
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 16
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 19
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/longitude_distribution.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 14
    },
    "message": "First line of docstring should be in imperative mood: \"Reads training metadata and saves a histogram of longitude coordinates.\"",
    "name": "non-imperative-mood",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 16
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/longitude_distribution.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 19
          },
          "location": {
            "column": 1,
            "row": 19
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 16
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 19
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 14
    },
    "message": "First line of docstring should be in imperative mood: \"Reads training metadata and saves a bar chart of all scientific name counts.\"",
    "name": "non-imperative-mood",
    "noqa_row": 19,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 9,
      "row": 16
    },
    "filename": "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 19
          },
          "location": {
            "column": 1,
            "row": 19
          }
        }
      ],
      "message": "Add blank line after \"Args\""
    },
    "location": {
      "column": 5,
      "row": 16
    },
    "message": "Missing blank line after last section (\"Args\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 19,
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
  "generated_at": "2026-12-17T15:40:25Z",
  "metrics": {
    "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 41,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 41,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 41,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/latitude_distribution.py": {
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
    "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/longitude_distribution.py": {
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
    "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 41,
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
      "loc": 236,
      "nosec": 0,
      "skipped_tests": 0
    }
  },
  "results": []
}
```

#### radon_mi
```text
{"/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py": {"mi": 87.63587702195409, "rank": "A"}, "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py": {"mi": 87.63587702195409, "rank": "A"}, "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py": {"mi": 87.63587702195409, "rank": "A"}, "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/latitude_distribution.py": {"mi": 87.40978056307257, "rank": "A"}, "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py": {"mi": 87.22905684477679, "rank": "A"}, "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/longitude_distribution.py": {"mi": 87.40978056307257, "rank": "A"}}

```

#### radon_cc
```text
{"/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py": [{"type": "function", "rank": "A", "complexity": 1, "name": "plot_common_name_distribution", "lineno": 13, "col_offset": 0, "endline": 46, "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py": [{"type": "function", "rank": "A", "complexity": 1, "name": "plot_scientific_name_distribution", "lineno": 13, "col_offset": 0, "endline": 46, "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py": [{"type": "function", "rank": "A", "complexity": 1, "name": "plot_class_name_distribution", "lineno": 13, "col_offset": 0, "endline": 46, "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/latitude_distribution.py": [{"type": "function", "rank": "A", "complexity": 1, "name": "plot_latitude_distribution", "lineno": 13, "col_offset": 0, "endline": 41, "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py": [{"type": "function", "rank": "A", "complexity": 1, "name": "plot_class_distribution", "lineno": 13, "col_offset": 0, "endline": 47, "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/longitude_distribution.py": [{"type": "function", "rank": "A", "complexity": 1, "name": "plot_longitude_distribution", "lineno": 13, "col_offset": 0, "endline": 41, "closures": []}]}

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
Tool error: Griffe could not complete inspection: Could not resolve alias analytics.common_name_distribution.pl pointing at polars (in /home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py:8)
```
