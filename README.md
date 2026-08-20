# Selenium Business Workflow Automation

[![CI](https://github.com/Project-KARNAN/selenium-business-workflow-automation/actions/workflows/ci.yml/badge.svg)](https://github.com/Project-KARNAN/selenium-business-workflow-automation/actions/workflows/ci.yml)
[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Selenium](https://img.shields.io/badge/Selenium-4-43B02A?logo=selenium&logoColor=white)](https://www.selenium.dev/)

A safe, portfolio-ready demonstration of resilient browser automation for repetitive business-dashboard workflows.

![Demo dashboard preview](docs/demo-preview.svg)

## Why this project exists

Business teams often spend time opening dashboards, applying the same filters, and preparing routine reports. This project demonstrates how Selenium can automate that workflow reliably without storing real credentials or touching a production system.

The included dashboard is a local simulation. All users, metrics, and workflow steps are fictional.

## What it demonstrates

- Explicit waits instead of fragile fixed delays
- Page-object separation for maintainable automation
- A local demo server with no external account dependency
- Safe placeholder login with no password collection
- Dashboard navigation, regional filtering, and report generation
- Diagnostic screenshots and structured console logging
- Environment-based configuration
- Unit tests, linting, and GitHub Actions CI

## Workflow

```text
Start local demo -> Open browser -> Enter demo identity -> Load dashboard
-> Open Growth Overview -> Apply region filter -> Generate report -> Save evidence
```

## Quick start

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m browser_workflow.run
```

The default run uses headless Chrome. To watch the workflow:

```powershell
$env:WORKFLOW_HEADLESS="false"
python -m browser_workflow.run
```

Successful runs save `artifacts/workflow-complete.png`.

## Configuration

Copy `.env.example` values into your environment if you want to override defaults.

| Variable | Default | Purpose |
|---|---:|---|
| `WORKFLOW_HEADLESS` | `true` | Run Chrome without opening a visible window |
| `WORKFLOW_TIMEOUT` | `15` | Maximum explicit-wait duration in seconds |
| `WORKFLOW_REGION` | `South` | Demo dashboard region to select |
| `WORKFLOW_ARTIFACT_DIR` | `artifacts` | Screenshot output folder |

## Project structure

```text
browser_workflow/
  config.py       # validated environment configuration
  demo_server.py  # isolated local HTTP server
  pages.py        # page objects and workflow actions
  run.py          # command-line entry point
demo/
  index.html      # fictional business dashboard
tests/
  test_config.py  # deterministic unit tests
```

## Quality checks

```powershell
python -m unittest discover -s tests -v
ruff check .
ruff format --check .
```

## Safety and privacy

- No real username, password, cookie, token, customer record, or employer data is included.
- The demo runs only on `127.0.0.1` by default.
- The project does not bypass CAPTCHA, MFA, access controls, or website protections.
- Use browser automation only on systems you own or are explicitly authorized to test.

## Possible extensions

- CSV-driven workflow inputs
- Scheduled execution and email-free report handoff
- Visual regression checks
- Containerized Chrome execution
- Playwright comparison implementation

## License

MIT

