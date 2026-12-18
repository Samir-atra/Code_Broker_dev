# Code Assessment Report (Static Diagnostics Baseline)

## 2. Code Correctness Assessment
### Security
```text
{
  "errors": [],
  "generated_at": "2026-12-17T12:54:47Z",
  "metrics": {
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py": {
      "CONFIDENCE.HIGH": 2,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 1,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 1,
      "SEVERITY.LOW": 1,
      "SEVERITY.MEDIUM": 1,
      "SEVERITY.UNDEFINED": 0,
      "loc": 71,
      "nosec": 0,
      "skipped_tests": 0
    },
    "_totals": {
      "CONFIDENCE.HIGH": 2,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 1,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 1,
      "SEVERITY.LOW": 1,
      "SEVERITY.MEDIUM": 1,
      "SEVERITY.UNDEFINED": 0,
      "loc": 71,
      "nosec": 0,
      "skipped_tests": 0
    }
  },
  "results": [
    {
      "code": "11     \"\"\"Demonstrate why credentials should not be embedded in source.\"\"\"\n12     password = \"example-only-not-a-real-secret\"\n13     return password\n",
      "col_offset": 15,
      "end_col_offset": 47,
      "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'example-only-not-a-real-secret'",
      "line_number": 12,
      "line_range": [
        12
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "17     \"\"\"Demonstrate a weak digest; do not use it for security decisions.\"\"\"\n18     return hashlib.md5(b\"fixed demonstration value\").hexdigest()\n19 \n",
      "col_offset": 11,
      "end_col_offset": 52,
      "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 327,
        "link": "https://cwe.mitre.org/data/definitions/327.html"
      },
      "issue_severity": "HIGH",
      "issue_text": "Use of weak MD5 hash for security. Consider usedforsecurity=False",
      "line_number": 18,
      "line_range": [
        18
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b324_hashlib.html",
      "test_id": "B324",
      "test_name": "hashlib"
    },
    {
      "code": "22     \"\"\"Demonstrate eval on a fixed expression, not on external input.\"\"\"\n23     return eval(\"1 + 1\")\n24 \n",
      "col_offset": 11,
      "end_col_offset": 24,
      "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 78,
        "link": "https://cwe.mitre.org/data/definitions/78.html"
      },
      "issue_severity": "MEDIUM",
      "issue_text": "Use of possibly insecure function - consider using safer ast.literal_eval.",
      "line_number": 23,
      "line_range": [
        23
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_calls.html#b307-eval",
      "test_id": "B307",
      "test_name": "blacklist"
    }
  ]
}
```

### Ruff Correctness Findings
```text
[]
```

### Resource Efficiency
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py": [{"type": "function", "rank": "D", "lineno": 26, "name": "classify_value", "col_offset": 0, "endline": 81, "complexity": 27, "closures": []}, {"type": "function", "rank": "A", "lineno": 10, "name": "use_placeholder_password", "col_offset": 0, "endline": 13, "complexity": 1, "closures": []}, {"type": "function", "rank": "A", "lineno": 16, "name": "use_weak_digest", "col_offset": 0, "endline": 18, "complexity": 1, "closures": []}, {"type": "function", "rank": "A", "lineno": 21, "name": "evaluate_fixed_expression", "col_offset": 0, "endline": 23, "complexity": 1, "closures": []}]}

```

## 3. Code Style Assessment
### Maintainability
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py": {"mi": 52.01609601614499, "rank": "A"}}

```

### Linting
**Ruff Style**
```text
[]
```

## Static Diagnostics
### Tool execution summary
| Tool | Status | Exit code |
|---|---|---:|
| ruff_correctness | ok | 0 |
| ruff_style | ok | 0 |
| pylint | error | 12 |
| mypy | ok | 0 |
| bandit | ok | 1 |
| radon_mi | ok | 0 |
| radon_cc | ok | 0 |
| vulture | error | 3 |
| pytest | not_applicable | None |
| griffe | error | n/a |

Status counts: {'ok': 6, 'error': 3, 'timeout': 0, 'unavailable': 0, 'not_applicable': 1}.

#### ruff_correctness
```text
[]
```

#### ruff_style
```text
[]
```

#### pylint
```text
Tool error: unknown error
```

#### bandit
```text
{
  "errors": [],
  "generated_at": "2026-12-17T12:54:47Z",
  "metrics": {
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py": {
      "CONFIDENCE.HIGH": 2,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 1,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 1,
      "SEVERITY.LOW": 1,
      "SEVERITY.MEDIUM": 1,
      "SEVERITY.UNDEFINED": 0,
      "loc": 71,
      "nosec": 0,
      "skipped_tests": 0
    },
    "_totals": {
      "CONFIDENCE.HIGH": 2,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 1,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 1,
      "SEVERITY.LOW": 1,
      "SEVERITY.MEDIUM": 1,
      "SEVERITY.UNDEFINED": 0,
      "loc": 71,
      "nosec": 0,
      "skipped_tests": 0
    }
  },
  "results": [
    {
      "code": "11     \"\"\"Demonstrate why credentials should not be embedded in source.\"\"\"\n12     password = \"example-only-not-a-real-secret\"\n13     return password\n",
      "col_offset": 15,
      "end_col_offset": 47,
      "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'example-only-not-a-real-secret'",
      "line_number": 12,
      "line_range": [
        12
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "17     \"\"\"Demonstrate a weak digest; do not use it for security decisions.\"\"\"\n18     return hashlib.md5(b\"fixed demonstration value\").hexdigest()\n19 \n",
      "col_offset": 11,
      "end_col_offset": 52,
      "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 327,
        "link": "https://cwe.mitre.org/data/definitions/327.html"
      },
      "issue_severity": "HIGH",
      "issue_text": "Use of weak MD5 hash for security. Consider usedforsecurity=False",
      "line_number": 18,
      "line_range": [
        18
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b324_hashlib.html",
      "test_id": "B324",
      "test_name": "hashlib"
    },
    {
      "code": "22     \"\"\"Demonstrate eval on a fixed expression, not on external input.\"\"\"\n23     return eval(\"1 + 1\")\n24 \n",
      "col_offset": 11,
      "end_col_offset": 24,
      "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 78,
        "link": "https://cwe.mitre.org/data/definitions/78.html"
      },
      "issue_severity": "MEDIUM",
      "issue_text": "Use of possibly insecure function - consider using safer ast.literal_eval.",
      "line_number": 23,
      "line_range": [
        23
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_calls.html#b307-eval",
      "test_id": "B307",
      "test_name": "blacklist"
    }
  ]
}
```

#### radon_mi
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py": {"mi": 52.01609601614499, "rank": "A"}}

```

#### radon_cc
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py": [{"type": "function", "rank": "D", "lineno": 26, "name": "classify_value", "col_offset": 0, "endline": 81, "complexity": 27, "closures": []}, {"type": "function", "rank": "A", "lineno": 10, "name": "use_placeholder_password", "col_offset": 0, "endline": 13, "complexity": 1, "closures": []}, {"type": "function", "rank": "A", "lineno": 16, "name": "use_weak_digest", "col_offset": 0, "endline": 18, "complexity": 1, "closures": []}, {"type": "function", "rank": "A", "lineno": 21, "name": "evaluate_fixed_expression", "col_offset": 0, "endline": 23, "complexity": 1, "closures": []}]}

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
Tool error: Griffe could not complete inspection: Could not resolve alias issues_example.hashlib pointing at hashlib (in /home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/issues_example.py:7)
```
