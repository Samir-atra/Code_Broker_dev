# Code Assessment Report

## 1. Code Description
### Overview
This deterministic baseline reports directly on the configured target using static analysis tools. It does not use a language model to infer code intent.

### Component Breakdown
The assessed target contains 6 source file(s). Tool-specific evidence is listed below.

### Functionality Summary
Static analyzers provide reproducible diagnostics but cannot fully establish runtime behavior or developer intent.

## 2. Code Correctness Assessment
### Functionality & Type Safety
Score: Not scored: required analyzer output is unavailable or invalid.. When available, this transparent heuristic uses Ruff correctness findings, Mypy errors, and Bandit severity counts.

### Security
Bandit output is reported below. A missing or unavailable scanner is not treated as evidence that the target is secure.

### Ruff Correctness Findings
Ruff F/B/BLE/PERF findings are reported below without semantic interpretation.

### Resource Efficiency
Radon complexity output is reported below; static complexity is not equivalent to measured runtime performance.

### Test Coverage
Pytest output is reported below when a test target is available.

### Overall Correctness Score
**Not scored: required analyzer output is unavailable or invalid.**

## 3. Code Style Assessment
### Readability
Static style and documentation diagnostics are reported below.

### Maintainability
Radon maintainability and complexity output is reported below.

### Linting
Pylint and Ruff style output is reported below.

### Unused Code
Vulture output is reported below.

### Documentation/API
Griffe output is reported below.

### Best Practices
This baseline cannot reliably judge architectural intent or the practicality of recommendations without semantic reasoning.

### Overall Style Score
**Not scored: required analyzer output is unavailable or invalid.**

## 4. Suggested Improvements
### Functionality & Correctness
Review every non-empty diagnostic below, verify it against the source, and add or update tests for confirmed issues.

### Code Style & Quality
Address confirmed lint, documentation, complexity, and unused-code findings according to project conventions.

### Best Practices
Combine these deterministic results with human review before making architectural changes.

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

Status counts: {'ok': 6, 'error': 3, 'timeout': 0, 'unavailable': 0, 'not_applicable': 1}. A failed, missing, or inapplicable check is not evidence of zero findings.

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

#### mypy
```text


```

#### bandit
```text
{
  "errors": [],
  "generated_at": "2026-12-12T18:00:23Z",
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
{"/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/common_name_distribution.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 13, "complexity": 1, "endline": 46, "name": "plot_common_name_distribution", "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/scientific_name_distribution.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 13, "complexity": 1, "endline": 46, "name": "plot_scientific_name_distribution", "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_name_distribution.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 13, "complexity": 1, "endline": 46, "name": "plot_class_name_distribution", "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/latitude_distribution.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 13, "complexity": 1, "endline": 41, "name": "plot_latitude_distribution", "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/class_distribution.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 13, "complexity": 1, "endline": 47, "name": "plot_class_distribution", "closures": []}], "/home/samer/Documents/competitions/Bird_CLEF_dev/src/analytics/longitude_distribution.py": [{"type": "function", "rank": "A", "col_offset": 0, "lineno": 13, "complexity": 1, "endline": 41, "name": "plot_longitude_distribution", "closures": []}]}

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
