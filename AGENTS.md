# pythonmcp

## Cursor Cloud specific instructions

### Current state

This repository is currently a placeholder: the only tracked file is `README.md`
(title `# pythonmcp`). There is **no application code, no dependency manifest
(`requirements.txt` / `pyproject.toml`), no tests, and no build scripts yet**. As
a result there is nothing to lint, test, build, or run until source code is added.

### Toolchain available in the VM

- Python `3.12` (`python3`), `pip` `24`
- Node `22`

### Dependency install (update script)

The startup update script installs Python dependencies only when a manifest is
present, and is a safe no-op while the repo is empty:

```
if [ -f requirements.txt ]; then python3 -m pip install --user -r requirements.txt; fi
if [ -f requirements-dev.txt ]; then python3 -m pip install --user -r requirements-dev.txt; fi
if [ -f pyproject.toml ]; then python3 -m pip install --user -e .; fi
```

Note: system Python is externally managed (PEP 668), so install with
`python3 -m pip install --user ...` (or a virtualenv) rather than a bare
`pip install`.

### When code is added

Once an MCP server implementation lands, update this section with the actual
run/test/lint commands (e.g. how to start the MCP server and how to run the test
suite).
