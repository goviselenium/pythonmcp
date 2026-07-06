# pythonmcp

## Cursor Cloud specific instructions

### What's here

Two Playwright setups share this repo:

1. **Python** (`playwright==1.61.0`, `requirements.txt`) — proof-of-life demo at
   `examples/hello_playwright.py` (launches headless Chromium, navigates, screenshots).
2. **Node Playwright Test** (`@playwright/test`, `package.json`) with the **agent loop**
   scaffolding created by `npx playwright init-agents --loop=vscode`:
   - `seed.spec.ts` — starting-point spec.
   - `specs/` — test-plan directory.
   - `.github/agents/playwright-test-{planner,generator,healer}.agent.md` — agent defs.
   - `.vscode/mcp.json` — points VS Code at the `playwright run-test-mcp-server` MCP server.
   - `.github/workflows/copilot-setup-steps.yml` — Copilot coding-agent setup.

### Toolchain

- Python `3.12` (`python3`), `pip` `24`
- Node `22`, npm `10`

### Install / run

- Python deps: installed on startup from `requirements.txt`.
- Node deps: `npm ci` (installs `@playwright/test`).
- Playwright browsers: `python3 -m playwright install chromium` (Python) and
  `npx playwright install chromium` (Node); both cache in `~/.cache/ms-playwright`.
- Run the Python demo: `python3 examples/hello_playwright.py`
- Run the Node tests: `npm test` (i.e. `npx playwright test`); run one file with
  `npx playwright test seed.spec.ts`.
- Start the test MCP server (for the agent loop): `npx playwright run-test-mcp-server`
  (stdio; add `--headless` when there is no display).

### Non-obvious gotchas

- System Python is externally managed (PEP 668). Install with
  `python3 -m pip install --user ...` (or a virtualenv), not a bare `pip install`.
  User installs land in `~/.local`; `~/.local/bin` is not on `PATH`, so invoke the
  CLI as `python3 -m playwright ...`.
- Chromium needs OS libraries (libnss3, libgbm1, fonts, etc.). These are provided by
  `playwright install-deps chromium`, which requires root. Because the package lives
  in the user site, run it as:
  `sudo PYTHONPATH=/home/ubuntu/.local/lib/python3.12/site-packages python3 -m playwright install-deps chromium`.
  This is a one-off system-dependency step (baked into the VM image), NOT part of the
  startup update script. If Chromium fails to launch on a fresh VM with a missing-
  library error, re-run that command.
- Always run headless — there is no display server for headed mode by default (Python:
  `headless=True`; Node MCP server: pass `--headless`). An `xvfb` wrapper is installed
  if a headed run is ever needed.
- The Node `run-test-mcp-server` is a stdio server: launching it directly in a terminal
  will block waiting for an MCP client — that is expected, not a hang.

### Update script (startup)

```
if [ -f requirements.txt ]; then python3 -m pip install --user -r requirements.txt; fi
if [ -f requirements-dev.txt ]; then python3 -m pip install --user -r requirements-dev.txt; fi
if [ -f pyproject.toml ]; then python3 -m pip install --user -e .; fi
if python3 -c "import playwright" 2>/dev/null; then python3 -m playwright install chromium; fi
if [ -f package-lock.json ]; then npm ci; elif [ -f package.json ]; then npm install; fi
if [ -d node_modules/@playwright/test ]; then npx playwright install chromium; fi
```
