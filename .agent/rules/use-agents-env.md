---
trigger: always_on
---

Run workspace commands in the `agents` Conda environment using `conda run`; do not source `conda.sh` or use `conda activate` in a fresh shell.

Examples:

```bash
conda run -n agents python -m pytest
conda run -n agents pylint src
conda run -n agents radon cc -s -a src/issues_example.py
```

For a command chain, run it through the environment's shell:

```bash
conda run -n agents bash -lc 'command-one && command-two'
```