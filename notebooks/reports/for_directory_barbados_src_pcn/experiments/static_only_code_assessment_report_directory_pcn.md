# Code Assessment Report

## 1. Code Description
### Overview
This deterministic baseline reports directly on the configured target using static analysis tools. It does not use a language model to infer code intent.

### Component Breakdown
The assessed target contains 2 source file(s). Tool-specific evidence is listed below.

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
    "code": "F401",
    "end_location": {
      "column": 89,
      "row": 36
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau",
          "end_location": {
            "column": 89,
            "row": 36
          },
          "location": {
            "column": 1,
            "row": 36
          }
        }
      ],
      "message": "Remove unused import: `tensorflow.keras.callbacks.ModelCheckpoint`"
    },
    "location": {
      "column": 74,
      "row": 36
    },
    "message": "`tensorflow.keras.callbacks.ModelCheckpoint` imported but unused",
    "name": "unused-import",
    "noqa_row": 36,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-import"
  },
  {
    "cell": null,
    "code": "B007",
    "end_location": {
      "column": 14,
      "row": 48
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "_label",
          "end_location": {
            "column": 14,
            "row": 48
          },
          "location": {
            "column": 9,
            "row": 48
          }
        }
      ],
      "message": "Rename unused `label` to `_label`"
    },
    "location": {
      "column": 9,
      "row": 48
    },
    "message": "Loop control variable `label` not used within loop body",
    "name": "unused-loop-control-variable",
    "noqa_row": 48,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-loop-control-variable"
  },
  {
    "cell": null,
    "code": "B007",
    "end_location": {
      "column": 17,
      "row": 51
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "_b_id",
          "end_location": {
            "column": 17,
            "row": 51
          },
          "location": {
            "column": 13,
            "row": 51
          }
        }
      ],
      "message": "Rename unused `b_id` to `_b_id`"
    },
    "location": {
      "column": 13,
      "row": 51
    },
    "message": "Loop control variable `b_id` not used within loop body",
    "name": "unused-loop-control-variable",
    "noqa_row": 51,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-loop-control-variable"
  },
  {
    "cell": null,
    "code": "B905",
    "end_location": {
      "column": 51,
      "row": 181
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": ", strict=False",
          "end_location": {
            "column": 50,
            "row": 181
          },
          "location": {
            "column": 50,
            "row": 181
          }
        }
      ],
      "message": "Add explicit value for parameter `strict=`"
    },
    "location": {
      "column": 30,
      "row": 181
    },
    "message": "`zip()` without an explicit `strict=` parameter",
    "name": "zip-without-explicit-strict",
    "noqa_row": 181,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/zip-without-explicit-strict"
  },
  {
    "cell": null,
    "code": "F841",
    "end_location": {
      "column": 12,
      "row": 206
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 15,
            "row": 206
          },
          "location": {
            "column": 5,
            "row": 206
          }
        }
      ],
      "message": "Remove assignment to unused variable `history`"
    },
    "location": {
      "column": 5,
      "row": 206
    },
    "message": "Local variable `history` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 206,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
  },
  {
    "cell": null,
    "code": "B007",
    "end_location": {
      "column": 17,
      "row": 240
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "_b_id",
          "end_location": {
            "column": 17,
            "row": 240
          },
          "location": {
            "column": 13,
            "row": 240
          }
        }
      ],
      "message": "Rename unused `b_id` to `_b_id`"
    },
    "location": {
      "column": 13,
      "row": 240
    },
    "message": "Loop control variable `b_id` not used within loop body",
    "name": "unused-loop-control-variable",
    "noqa_row": 240,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-loop-control-variable"
  },
  {
    "cell": null,
    "code": "B007",
    "end_location": {
      "column": 12,
      "row": 274
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "_idx",
          "end_location": {
            "column": 12,
            "row": 274
          },
          "location": {
            "column": 9,
            "row": 274
          }
        }
      ],
      "message": "Rename unused `idx` to `_idx`"
    },
    "location": {
      "column": 9,
      "row": 274
    },
    "message": "Loop control variable `idx` not used within loop body",
    "name": "unused-loop-control-variable",
    "noqa_row": 274,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-loop-control-variable"
  },
  {
    "cell": null,
    "code": "B007",
    "end_location": {
      "column": 14,
      "row": 109
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/pcn_traffic.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "_label",
          "end_location": {
            "column": 14,
            "row": 109
          },
          "location": {
            "column": 9,
            "row": 109
          }
        }
      ],
      "message": "Rename unused `label` to `_label`"
    },
    "location": {
      "column": 9,
      "row": 109
    },
    "message": "Loop control variable `label` not used within loop body",
    "name": "unused-loop-control-variable",
    "noqa_row": 109,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-loop-control-variable"
  },
  {
    "cell": null,
    "code": "B007",
    "end_location": {
      "column": 17,
      "row": 112
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/pcn_traffic.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "_b_id",
          "end_location": {
            "column": 17,
            "row": 112
          },
          "location": {
            "column": 13,
            "row": 112
          }
        }
      ],
      "message": "Rename unused `b_id` to `_b_id`"
    },
    "location": {
      "column": 13,
      "row": 112
    },
    "message": "Loop control variable `b_id` not used within loop body",
    "name": "unused-loop-control-variable",
    "noqa_row": 112,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-loop-control-variable"
  },
  {
    "cell": null,
    "code": "B905",
    "end_location": {
      "column": 76,
      "row": 143
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/pcn_traffic.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": ", strict=False",
          "end_location": {
            "column": 75,
            "row": 143
          },
          "location": {
            "column": 75,
            "row": 143
          }
        }
      ],
      "message": "Add explicit value for parameter `strict=`"
    },
    "location": {
      "column": 59,
      "row": 143
    },
    "message": "`zip()` without an explicit `strict=` parameter",
    "name": "zip-without-explicit-strict",
    "noqa_row": 143,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/zip-without-explicit-strict"
  },
  {
    "cell": null,
    "code": "B905",
    "end_location": {
      "column": 72,
      "row": 144
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/pcn_traffic.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": ", strict=False",
          "end_location": {
            "column": 71,
            "row": 144
          },
          "location": {
            "column": 71,
            "row": 144
          }
        }
      ],
      "message": "Add explicit value for parameter `strict=`"
    },
    "location": {
      "column": 55,
      "row": 144
    },
    "message": "`zip()` without an explicit `strict=` parameter",
    "name": "zip-without-explicit-strict",
    "noqa_row": 144,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/zip-without-explicit-strict"
  },
  {
    "cell": null,
    "code": "B006",
    "end_location": {
      "column": 61,
      "row": 159
    },
    "filename": "/home/samer/Documents/competitions/Ba
... [truncated]
```

#### ruff_style
```text
[
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 52,
      "row": 42
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 42
    },
    "message": "First line of docstring should be in imperative mood: \"Processes CSV into 3D sequential samples.\"",
    "name": "non-imperative-mood",
    "noqa_row": 42,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 34,
      "row": 159
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 159
    },
    "message": "First line of docstring should be in imperative mood: \"Main training function.\"",
    "name": "non-imperative-mood",
    "noqa_row": 159,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 74,
      "row": 26
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/pcn_traffic.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 26
    },
    "message": "First line of docstring should be in imperative mood: \"Extracts features and labels with enhanced feature engineering.\"",
    "name": "non-imperative-mood",
    "noqa_row": 26,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 51,
      "row": 93
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/pcn_traffic.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 93
    },
    "message": "First line of docstring should be in imperative mood: \"Identifies continuous sequential blocks.\"",
    "name": "non-imperative-mood",
    "noqa_row": 93,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 72,
      "row": 103
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/pcn_traffic.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 103
    },
    "message": "First line of docstring should be in imperative mood: \"Processes CSV into 3D sequential samples - Original approach.\"",
    "name": "non-imperative-mood",
    "noqa_row": 103,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 46,
      "row": 162
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/pcn_traffic.py",
    "fix": null,
    "location": {
      "column": 9,
      "row": 162
    },
    "message": "First line of docstring should be in imperative mood: \"Initializes the PCN classifier.\"",
    "name": "non-imperative-mood",
    "noqa_row": 162,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 59,
      "row": 502
    },
    "filename": "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/pcn_traffic.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 502
    },
    "message": "First line of docstring should be in imperative mood: \"Main execution block for training and inference.\"",
    "name": "non-imperative-mood",
    "noqa_row": 502,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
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
  "generated_at": "2026-12-12T17:57:25Z",
  "metrics": {
    "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 213,
      "nosec": 0,
      "skipped_tests": 0
    },
    "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/pcn_traffic.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 468,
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
      "loc": 681,
      "nosec": 0,
      "skipped_tests": 0
    }
  },
  "results": []
}
```

#### radon_mi
```text
{"/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py": {"mi": 49.131076405196254, "rank": "A"}, "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/pcn_traffic.py": {"mi": 26.01602747874468, "rank": "A"}}

```

#### radon_cc
```text
{"/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py": [{"type": "function", "rank": "B", "lineno": 158, "complexity": 7, "endline": 287, "name": "main", "col_offset": 0, "closures": []}, {"type": "function", "rank": "B", "lineno": 41, "complexity": 6, "endline": 79, "name": "create_raw_sequences", "col_offset": 0, "closures": [{"type": "function", "rank": "A", "lineno": 61, "complexity": 2, "endline": 67, "name": "make_seqs", "col_offset": 12, "closures": []}]}, {"type": "function", "rank": "A", "lineno": 82, "complexity": 1, "endline": 127, "name": "build_model", "col_offset": 0, "closures": []}, {"type": "function", "rank": "A", "lineno": 130, "complexity": 1, "endline": 155, "name": "build_lstm_model", "col_offset": 0, "closures": []}], "/home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/pcn_traffic.py": [{"type": "method", "rank": "C", "lineno": 367, "classname": "PCNClassifier", "complexity": 18, "endline": 476, "name": "fit", "col_offset": 4, "closures": []}, {"type": "function", "rank": "B", "lineno": 501, "complexity": 8, "endline": 623, "name": "main", "col_offset": 0, "closures": []}, {"type": "function", "rank": "B", "lineno": 102, "complexity": 6, "endline": 146, "name": "create_raw_sequences", "col_offset": 0, "closures": [{"type": "function", "rank": "A", "lineno": 122, "complexity": 2, "endline": 128, "name": "make_seqs", "col_offset": 12, "closures": []}]}, {"type": "class", "rank": "A", "lineno": 149, "complexity": 5, "endline": 498, "name": "PCNClassifier", "col_offset": 0, "methods": [{"type": "method", "rank": "A", "lineno": 159, "classname": "PCNClassifier", "complexity": 3, "endline": 215, "name": "__init__", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 217, "classname": "PCNClassifier", "complexity": 1, "endline": 218, "name": "_relu", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 220, "classname": "PCNClassifier", "complexity": 1, "endline": 221, "name": "_relu_deriv", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 223, "classname": "PCNClassifier", "complexity": 1, "endline": 226, "name": "_softmax", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 228, "classname": "PCNClassifier", "complexity": 2, "endline": 244, "name": "_batch_norm", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 246, "classname": "PCNClassifier", "complexity": 5, "endline": 280, "name": "_forward", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 282, "classname": "PCNClassifier", "complexity": 5, "endline": 336, "name": "_backward", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 338, "classname": "PCNClassifier", "complexity": 4, "endline": 365, "name": "_adam_update", "col_offset": 4, "closures": []}, {"type": "method", "rank": "C", "lineno": 367, "classname": "PCNClassifier", "complexity": 18, "endline": 476, "name": "fit", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 478, "classname": "PCNClassifier", "complexity": 2, "endline": 487, "name": "predict", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 489, "classname": "PCNClassifier", "complexity": 2, "endline": 498, "name": "predict_proba", "col_offset": 4, "closures": []}]}, {"type": "method", "rank": "A", "lineno": 246, "classname": "PCNClassifier", "complexity": 5, "endline": 280, "name": "_forward", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 282, "classname": "PCNClassifier", "complexity": 5, "endline": 336, "name": "_backward", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 338, "classname": "PCNClassifier", "complexity": 4, "endline": 365, "name": "_adam_update", "col_offset": 4, "closures": []}, {"type": "function", "rank": "A", "lineno": 25, "complexity": 3, "endline": 89, "name": "get_features_and_labels", "col_offset": 0, "closures": []}, {"type": "method", "rank": "A", "lineno": 159, "classname": "PCNClassifier", "complexity": 3, "endline": 215, "name": "__init__", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 228, "classname": "PCNClassifier", "complexity": 2, "endline": 244, "name": "_batch_norm", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 478, "classname": "PCNClassifier", "complexity": 2, "endline": 487, "name": "predict", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 489, "classname": "PCNClassifier", "complexity": 2, "endline": 498, "name": "predict_proba", "col_offset": 4, "closures": []}, {"type": "function", "rank": "A", "lineno": 92, "complexity": 1, "endline": 99, "name": "identify_blocks", "col_offset": 0, "closures": []}, {"type": "method", "rank": "A", "lineno": 217, "classname": "PCNClassifier", "complexity": 1, "endline": 218, "name": "_relu", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 220, "classname": "PCNClassifier", "complexity": 1, "endline": 221, "name": "_relu_deriv", "col_offset": 4, "closures": []}, {"type": "method", "rank": "A", "lineno": 223, "classname": "PCNClassifier", "complexity": 1, "endline": 226, "name": "_softmax", "col_offset": 4, "closures": []}]}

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
Tool error: Griffe could not complete inspection: Could not resolve alias pcn.keras_traffic.os pointing at os (in /home/samer/Documents/competitions/Barbados_Traffic_Analysis_Challenge_dev/src/pcn/keras_traffic.py:14)
```
