# Code Assessment Report (Static Diagnostics Baseline)

## 2. Code Correctness Assessment
### Security
```text
{
  "errors": [],
  "generated_at": "2026-12-16T23:03:06Z",
  "metrics": {
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 80,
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
      "loc": 80,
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
    "code": "F401",
    "end_location": {
      "column": 85,
      "row": 6
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 1,
            "row": 7
          },
          "location": {
            "column": 1,
            "row": 6
          }
        }
      ],
      "message": "Remove unused import: `google.adk.tools.mcp_tool.mcp_session_manager.StreamableHTTPServerParams`"
    },
    "location": {
      "column": 59,
      "row": 6
    },
    "message": "`google.adk.tools.mcp_tool.mcp_session_manager.StreamableHTTPServerParams` imported but unused",
    "name": "unused-import",
    "noqa_row": 6,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-import"
  },
  {
    "cell": null,
    "code": "F401",
    "end_location": {
      "column": 61,
      "row": 7
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 1,
            "row": 8
          },
          "location": {
            "column": 1,
            "row": 7
          }
        }
      ],
      "message": "Remove unused import: `google.adk.tools.mcp_tool.mcp_toolset.MCPToolset`"
    },
    "location": {
      "column": 51,
      "row": 7
    },
    "message": "`google.adk.tools.mcp_tool.mcp_toolset.MCPToolset` imported but unused",
    "name": "unused-import",
    "noqa_row": 7,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-import"
  },
  {
    "cell": null,
    "code": "F841",
    "end_location": {
      "column": 22,
      "row": 96
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 25,
            "row": 96
          },
          "location": {
            "column": 9,
            "row": 96
          }
        }
      ],
      "message": "Remove assignment to unused variable `response_text`"
    },
    "location": {
      "column": 9,
      "row": 96
    },
    "message": "Local variable `response_text` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 96,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
  },
  {
    "cell": null,
    "code": "BLE001",
    "end_location": {
      "column": 21,
      "row": 103
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": null,
    "location": {
      "column": 12,
      "row": 103
    },
    "message": "Do not catch blind exception: `Exception`",
    "name": "blind-except",
    "noqa_row": 103,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/blind-except"
  }
]
```

### Resource Efficiency
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py": [{"type": "function", "rank": "A", "name": "initialize_adk_model", "lineno": 25, "col_offset": 0, "endline": 65, "complexity": 3, "closures": []}, {"type": "function", "rank": "A", "name": "main", "lineno": 85, "col_offset": 0, "endline": 104, "complexity": 3, "closures": []}, {"type": "function", "rank": "A", "name": "generate_adk_response", "lineno": 68, "col_offset": 0, "endline": 82, "complexity": 1, "closures": []}]}

```

## 3. Code Style Assessment
### Maintainability
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py": {"mi": 79.1268636345854, "rank": "A"}}

```

### Linting
**Pylint**
```text
************* Module llm_adk_agent_module
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:35:0: C0301: Line too long (123/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:39:0: C0301: Line too long (105/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:43:0: C0301: Line too long (127/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:45:143: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:45:0: C0301: Line too long (143/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:64:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:81:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:96:0: C0301: Line too long (186/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:1:0: C0114: Missing module docstring (missing-module-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:85:0: C0116: Missing function or method docstring (missing-function-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:103:11: W0718: Catching too general exception Exception (broad-exception-caught)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:96:8: W0612: Unused variable 'response_text' (unused-variable)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:8:0: C0411: standard import "asyncio" should be placed before third party imports "dotenv.load_dotenv", "google.adk.agents.LlmAgent", "google.adk.runners.InMemoryRunner", "google.adk.tools.FunctionTool", "google.adk.tools.mcp_tool.mcp_session_manager.StreamableHTTPServerParams", "google.adk.tools.mcp_tool.mcp_toolset.MCPToolset" (wrong-import-order)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:6:0: W0611: Unused StreamableHTTPServerParams imported from google.adk.tools.mcp_tool.mcp_session_manager (unused-import)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:7:0: W0611: Unused MCPToolset imported from google.adk.tools.mcp_tool.mcp_toolset (unused-import)

------------------------------------------------------------------
Your code has been rated at 7.00/10 (previous run: 7.00/10, +0.00)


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
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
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
      "column": 66,
      "row": 26
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 26
    },
    "message": "First line of docstring should be in imperative mood: \"Initializes the Google ADK LLM agent with Gemini model.\"",
    "name": "non-imperative-mood",
    "noqa_row": 26,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D212",
    "end_location": {
      "column": 8,
      "row": 77
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 5,
            "row": 70
          },
          "location": {
            "column": 8,
            "row": 69
          }
        }
      ],
      "message": "Remove whitespace after opening quotes"
    },
    "location": {
      "column": 5,
      "row": 69
    },
    "message": "Multi-line docstring summary should start at the first line",
    "name": "multi-line-summary-first-line",
    "noqa_row": 77,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/multi-line-summary-first-line"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 77
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 69
    },
    "message": "First line of docstring should be in imperative mood: \"Generates a response from the Google ADK LLM agent based on the given prompt.\"",
    "name": "non-imperative-mood",
    "noqa_row": 77,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 12,
      "row": 75
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 77
          },
          "location": {
            "column": 1,
            "row": 77
          }
        }
      ],
      "message": "Add blank line after \"Returns\""
    },
    "location": {
      "column": 5,
      "row": 75
    },
    "message": "Missing blank line after last section (\"Returns\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 77,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D103",
    "end_location": {
      "column": 15,
      "row": 85
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": null,
    "location": {
      "column": 11,
      "row": 85
    },
    "message": "Missing docstring in public function",
    "name": "undocumented-public-function",
    "noqa_row": 85,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-function"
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
    "code": "F401",
    "end_location": {
      "column": 85,
      "row": 6
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 1,
            "row": 7
          },
          "location": {
            "column": 1,
            "row": 6
          }
        }
      ],
      "message": "Remove unused import: `google.adk.tools.mcp_tool.mcp_session_manager.StreamableHTTPServerParams`"
    },
    "location": {
      "column": 59,
      "row": 6
    },
    "message": "`google.adk.tools.mcp_tool.mcp_session_manager.StreamableHTTPServerParams` imported but unused",
    "name": "unused-import",
    "noqa_row": 6,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-import"
  },
  {
    "cell": null,
    "code": "F401",
    "end_location": {
      "column": 61,
      "row": 7
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 1,
            "row": 8
          },
          "location": {
            "column": 1,
            "row": 7
          }
        }
      ],
      "message": "Remove unused import: `google.adk.tools.mcp_tool.mcp_toolset.MCPToolset`"
    },
    "location": {
      "column": 51,
      "row": 7
    },
    "message": "`google.adk.tools.mcp_tool.mcp_toolset.MCPToolset` imported but unused",
    "name": "unused-import",
    "noqa_row": 7,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-import"
  },
  {
    "cell": null,
    "code": "F841",
    "end_location": {
      "column": 22,
      "row": 96
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": {
      "applicability": "unsafe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 25,
            "row": 96
          },
          "location": {
            "column": 9,
            "row": 96
          }
        }
      ],
      "message": "Remove assignment to unused variable `response_text`"
    },
    "location": {
      "column": 9,
      "row": 96
    },
    "message": "Local variable `response_text` is assigned to but never used",
    "name": "unused-variable",
    "noqa_row": 96,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/unused-variable"
  },
  {
    "cell": null,
    "code": "BLE001",
    "end_location": {
      "column": 21,
      "row": 103
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": null,
    "location": {
      "column": 12,
      "row": 103
    },
    "message": "Do not catch blind exception: `Exception`",
    "name": "blind-except",
    "noqa_row": 103,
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
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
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
      "column": 66,
      "row": 26
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 26
    },
    "message": "First line of docstring should be in imperative mood: \"Initializes the Google ADK LLM agent with Gemini model.\"",
    "name": "non-imperative-mood",
    "noqa_row": 26,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D212",
    "end_location": {
      "column": 8,
      "row": 77
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "",
          "end_location": {
            "column": 5,
            "row": 70
          },
          "location": {
            "column": 8,
            "row": 69
          }
        }
      ],
      "message": "Remove whitespace after opening quotes"
    },
    "location": {
      "column": 5,
      "row": 69
    },
    "message": "Multi-line docstring summary should start at the first line",
    "name": "multi-line-summary-first-line",
    "noqa_row": 77,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/multi-line-summary-first-line"
  },
  {
    "cell": null,
    "code": "D401",
    "end_location": {
      "column": 8,
      "row": 77
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": null,
    "location": {
      "column": 5,
      "row": 69
    },
    "message": "First line of docstring should be in imperative mood: \"Generates a response from the Google ADK LLM agent based on the given prompt.\"",
    "name": "non-imperative-mood",
    "noqa_row": 77,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/non-imperative-mood"
  },
  {
    "cell": null,
    "code": "D413",
    "end_location": {
      "column": 12,
      "row": 75
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": {
      "applicability": "safe",
      "edits": [
        {
          "content": "\n    ",
          "end_location": {
            "column": 5,
            "row": 77
          },
          "location": {
            "column": 1,
            "row": 77
          }
        }
      ],
      "message": "Add blank line after \"Returns\""
    },
    "location": {
      "column": 5,
      "row": 75
    },
    "message": "Missing blank line after last section (\"Returns\")",
    "name": "missing-blank-line-after-last-section",
    "noqa_row": 77,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/missing-blank-line-after-last-section"
  },
  {
    "cell": null,
    "code": "D103",
    "end_location": {
      "column": 15,
      "row": 85
    },
    "filename": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py",
    "fix": null,
    "location": {
      "column": 11,
      "row": 85
    },
    "message": "Missing docstring in public function",
    "name": "undocumented-public-function",
    "noqa_row": 85,
    "severity": "error",
    "url": "https://docs.astral.sh/ruff/rules/undocumented-public-function"
  }
]
```

#### pylint
```text
************* Module llm_adk_agent_module
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:35:0: C0301: Line too long (123/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:39:0: C0301: Line too long (105/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:43:0: C0301: Line too long (127/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:45:143: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:45:0: C0301: Line too long (143/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:64:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:81:0: C0303: Trailing whitespace (trailing-whitespace)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:96:0: C0301: Line too long (186/100) (line-too-long)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:1:0: C0114: Missing module docstring (missing-module-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:85:0: C0116: Missing function or method docstring (missing-function-docstring)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:103:11: W0718: Catching too general exception Exception (broad-exception-caught)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:96:8: W0612: Unused variable 'response_text' (unused-variable)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:8:0: C0411: standard import "asyncio" should be placed before third party imports "dotenv.load_dotenv", "google.adk.agents.LlmAgent", "google.adk.runners.InMemoryRunner", "google.adk.tools.FunctionTool", "google.adk.tools.mcp_tool.mcp_session_manager.StreamableHTTPServerParams", "google.adk.tools.mcp_tool.mcp_toolset.MCPToolset" (wrong-import-order)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:6:0: W0611: Unused StreamableHTTPServerParams imported from google.adk.tools.mcp_tool.mcp_session_manager (unused-import)
/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:7:0: W0611: Unused MCPToolset imported from google.adk.tools.mcp_tool.mcp_toolset (unused-import)

------------------------------------------------------------------
Your code has been rated at 7.00/10 (previous run: 7.00/10, +0.00)


```

#### mypy
```text
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/tools/lint_code.py", "line": 34, "column": 45, "end_line": 34, "end_column": 49, "message": "Incompatible default for parameter \"file_path\" (default has type \"None\", parameter has type \"str\")", "hint": "PEP 484 prohibits implicit Optional. Accordingly, mypy has changed its default to no_implicit_optional=True\nUse https://github.com/hauntsaninja/no_implicit_optional to automatically upgrade your codebase", "code": "assignment", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/tools/lint_code.py", "line": 34, "column": 63, "end_line": 34, "end_column": 67, "message": "Incompatible default for parameter \"path\" (default has type \"None\", parameter has type \"str\")", "hint": null, "code": "assignment", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/tools/read_github_repository.py", "line": 9, "column": 4, "end_line": 9, "end_column": 57, "message": "Name \"read_directory_files\" already defined (possibly by an import)", "hint": null, "code": "no-redef", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py", "line": 17, "column": 4, "end_line": 17, "end_column": 68, "message": "Name \"read_file\" already defined (possibly by an import)", "hint": null, "code": "no-redef", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py", "line": 17, "column": 4, "end_line": 17, "end_column": 68, "message": "Name \"read_directory_files\" already defined (possibly by an import)", "hint": null, "code": "no-redef", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py", "line": 18, "column": 4, "end_line": 18, "end_column": 95, "message": "Name \"read_github_repository\" already defined (possibly by an import)", "hint": null, "code": "no-redef", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py", "line": 18, "column": 4, "end_line": 18, "end_column": 95, "message": "Name \"cleanup_temp_directory\" already defined (possibly by an import)", "hint": null, "code": "no-redef", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py", "line": 19, "column": 4, "end_line": 19, "end_column": 53, "message": "Name \"get_linting_score\" already defined (possibly by an import)", "hint": null, "code": "no-redef", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py", "line": 20, "column": 4, "end_line": 20, "end_column": 58, "message": "Name \"get_security_score\" already defined (possibly by an import)", "hint": null, "code": "no-redef", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py", "line": 21, "column": 4, "end_line": 21, "end_column": 65, "message": "Name \"get_complexity_score\" already defined (possibly by an import)", "hint": null, "code": "no-redef", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py", "line": 22, "column": 4, "end_line": 22, "end_column": 54, "message": "Name \"get_test_score\" already defined (possibly by an import)", "hint": null, "code": "no-redef", "severity": "error"}
{"file": "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py", "line": 82, "column": 11, "end_line": 82, "end_column": 19, "message": "Incompatible return value type (got \"list[Event]\", expected \"str\")", "hint": null, "code": "return-value", "severity": "error"}

```

#### bandit
```text
{
  "errors": [],
  "generated_at": "2026-12-16T23:03:06Z",
  "metrics": {
    "/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py": {
      "CONFIDENCE.HIGH": 0,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 0,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 80,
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
      "loc": 80,
      "nosec": 0,
      "skipped_tests": 0
    }
  },
  "results": []
}
```

#### radon_mi
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py": {"mi": 79.1268636345854, "rank": "A"}}

```

#### radon_cc
```text
{"/home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py": [{"type": "function", "rank": "A", "name": "initialize_adk_model", "lineno": 25, "col_offset": 0, "endline": 65, "complexity": 3, "closures": []}, {"type": "function", "rank": "A", "name": "main", "lineno": 85, "col_offset": 0, "endline": 104, "complexity": 3, "closures": []}, {"type": "function", "rank": "A", "name": "generate_adk_response", "lineno": 68, "col_offset": 0, "endline": 82, "complexity": 1, "closures": []}]}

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
Tool error: Griffe could not complete inspection: Could not resolve alias llm_adk_agent_module.os pointing at os (in /home/samer/Documents/studies/5-Day AI Agents Intensive kaggle/capstone_project/Code_Broker_dev/src/llm_adk_agent_module.py:1)
```
