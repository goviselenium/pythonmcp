# pythonmcp

## Cursor Cloud specific instructions

### What's here

Python project set up for browser automation with **Playwright** (`playwright==1.61.0`,
Python sync/async API). There is no MCP server implementation yet; the runnable
proof-of-life is `examples/hello_playwright.py`, which launches headless Chromium,
navigates to a page, and saves a screenshot.

### Toolchain

- Python `3.12` (`python3`), `pip` `24`
- Node `22`

### Install / run

- Python deps: installed on startup from `requirements.txt` (see update script below).
- Playwright browser binary: `python3 -m playwright install chromium` (downloads to
  `~/.cache/ms-playwright`).
- Run the demo: `python3 examples/hello_playwright.py`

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
- Always launch with `headless=True` — there is no display server for headed mode by
  default (an `xvfb` wrapper is installed if needed).

### Update script (startup)

```
if [ -f requirements.txt ]; then python3 -m pip install --user -r requirements.txt; fi
if [ -f requirements-dev.txt ]; then python3 -m pip install --user -r requirements-dev.txt; fi
if [ -f pyproject.toml ]; then python3 -m pip install --user -e .; fi
if python3 -c "import playwright" 2>/dev/null; then python3 -m playwright install chromium; fi
```
