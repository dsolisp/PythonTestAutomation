# PythonTestAutomation

[![CI](https://github.com/dsolisp/PythonTestAutomation/actions/workflows/ci.yml/badge.svg)](https://github.com/dsolisp/PythonTestAutomation/actions/workflows/ci.yml)
[![Nightly Test Suite](https://github.com/dsolisp/PythonTestAutomation/actions/workflows/nightly.yml/badge.svg)](https://github.com/dsolisp/PythonTestAutomation/actions/workflows/nightly.yml)
[![Gavel](https://github.com/dsolisp/PythonTestAutomation/actions/workflows/gavel-pr-gate.yml/badge.svg)](https://github.com/dsolisp/PythonTestAutomation/actions/workflows/gavel-pr-gate.yml)
[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://python.org)
[![Selenium](https://img.shields.io/badge/Selenium-4-green.svg)](https://selenium.dev)
[![Playwright](https://img.shields.io/badge/Playwright-Python-blueviolet.svg)](https://playwright.dev)
[![Pytest](https://img.shields.io/badge/Pytest-8.x-orange.svg)](https://pytest.org)
[![Tests](https://img.shields.io/badge/Tests-200%2B-brightgreen.svg)](tests/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Enterprise-grade test automation portfolio demonstrating modern QA engineering** 🚀

## Architecture

```mermaid
flowchart TB
  subgraph engines [Dual browser engines]
    Se["Selenium 4<br/>Selenium Manager"]
    PW["Python Playwright"]
  end

  subgraph layers [pytest layers]
    Tests[Tests]
    Pages["Pages / Components"]
    Loc["Locators / Utils"]
  end

  subgraph quality [Quality gates]
    Ruff[ruff check + format]
    Mypy[mypy]
    Imp[import-linter]
    Gavel[Gavel pr-check]
  end

  subgraph report [Reporting]
    JUnit[JUnit XML]
    Suitrun["Suitrun v0.2.0"]
  end

  Tests --> Pages --> Loc
  Tests --> Se
  Tests --> PW
  Ruff --> Tests
  Mypy --> Tests
  Imp --> Tests
  Gavel --> Tests
  Tests --> JUnit --> Suitrun
```

---

## 📚 Learning Resources

| Resource | Description |
|----------|-------------|
| 📖 **[Zero-to-Hero Tutorial](docs/ZERO_TO_HERO.md)** | Complete guide to building this framework from scratch |
| 📋 **[Cheat Sheet](docs/guides/PYTHON_AUTOMATION_CHEAT_SHEET.md)** | Quick reference for pytest, Selenium, Playwright commands |
| 📑 **[Full Documentation](docs/INDEX.md)** | All documentation in one place |

---

## 🎯 What Makes This Project Special

| Feature | Why It Matters |
|---------|----------------|
| **Dual framework** | Selenium drives most UI tests; Playwright (`utils/playwright_factory.py`, sample under `tests/ui/playwright/`) for extension and CI parity |
| **Real CI/CD Integration** | GitHub Actions (`.github/workflows/ci.yml`, `full-tests.yml`, `nightly.yml`) |
| **Retries & flaky handling** | `pytest-rerunfailures` + stdlib backoff in `utils/error_handler.py` |
| **Visual Regression Testing** | Selenium screenshots + Pillow + pixelmatch (`utils/diff_handler.py`), baselines in `baselines/` |
| **Load + perf** | `pytest-benchmark` in `tests/performance/`; Locust file `tests/performance/locustfile.py` for HTTP load demos |
| **Retries & failures** | `SmartErrorHandler.execute_with_retry` (stdlib backoff) + failure screenshots via `conftest` / settings |
| **Clean Architecture** | Page Object Model, modular utilities, clear docstrings |

### Project metrics (approximate; verify locally)
- **Large Python surface** across `pages/`, `tests/`, and `utils/`
- **200+ tests** across unit, web, API, integration, performance, and markers
- **Readable style** — docstrings and straightforward control flow
- **Quality gates** — `ruff`, `mypy`, `bandit` (see `scripts/run_ci_checks.sh` and CI)

## 📋 Prerequisites

- **Python 3.13+** and [uv](https://docs.astral.sh/uv/)
- **Git** for version control
- **Modern web browsers** (Chrome, Firefox, Edge, Safari)
- **4GB+ RAM** recommended for full test suite
- **Internet connection** for Selenium Manager / Playwright browser downloads

## ⚡ Quick Start

```bash
git clone https://github.com/dsolisp/PythonTestAutomation.git
cd PythonTestAutomation
./setup_env.sh && uv run python scripts/run_full_workflow.py
```

That's it! Runs tests, generates reports, and checks for flaky tests automatically.

## ✨ Key Features

### 🧪 Testing Capabilities
- **Web automation**: Selenium + Page Object Model for most UI tests; Playwright factory + smoke test for second stack
- **API Testing**: REST validation with conditional Allure reporting
- **Visual regression**: Pillow + pixelmatch (`utils/diff_handler.py`); baselines under `baselines/`
- **Cross-Browser**: Chrome, Firefox, Edge, Safari support
- **Database Testing**: SQLite integration with test data management
- **Security Testing**: SSL verification and security-focused test markers
- **Load testing**: Locust (`tests/performance/locustfile.py`) plus `pytest-benchmark` in the same folder

### 📊 Intelligence & analytics
- **Retries**: `pytest-rerunfailures` plus stdlib backoff — see [docs/guides/TEST_ANALYTICS.md](docs/guides/TEST_ANALYTICS.md)
- **Workflow output**: `scripts/run_full_workflow.py` writes CSV/JSON under `var/data/results` and reports under `var/reports/`
- **Reporting**: Allure (`allure-pytest`), pytest-html, pytest-json-report where configured
- **Benchmarking**: `pytest-benchmark` under `tests/performance/`

### 🔧 Reliability & performance
- **Retries**: stdlib exponential backoff in `utils/error_handler.py` (`execute_with_retry`)
- **Data Management**: Multi-format support (JSON/YAML/CSV)
- **Parallel Execution**: pytest-xdist support for faster test runs
- **Code Quality**: Integrated ruff, mypy, bandit, and safety tools

### Lighthouse-style vs Google Lighthouse CLI

**Lighthouse-style** here means **axe-selenium-python** (Deque axe) with a **scoring-style** accessibility check — not the same as running Google’s **Lighthouse CLI** in CI. Load and timing story is **Locust** + **pytest-benchmark** + Selenium-driven paint/resource checks under `tests/performance/`.

| Area | Location |
|------|----------|
| Accessibility / “Lighthouse” naming | [`tests/accessibility/test_lighthouse.py`](tests/accessibility/test_lighthouse.py) |
| Performance + load | [`tests/performance/`](tests/performance/) (incl. [`locustfile.py`](tests/performance/locustfile.py)) |

## 🏗️ Project Structure

```
PythonTestAutomation/
├── 🐚 setup_env.sh                  # ⚙️ Auto environment setup
├── 📁 docs/                         # 📚 Documentation index, ADRs, guides
│   ├── INDEX.md                     # Complete documentation index
│   ├── ZERO_TO_HERO.md              # Build-this-framework tutorial
│   ├── adr/                         # Architecture decision records
│   └── guides/                      # Long-form feature guides (cheat sheet, analytics, …)
├── 📁 tests/                        # pytest suites (markers in pytest.ini)
│   ├── unit/
│   ├── integration/
│   ├── accessibility/
│   ├── ui/                          # Selenium UI (practice app, SauceDemo, visual, …)
│   │   ├── playwright/              # Playwright smoke (sync API via factory)
│   │   └── visual/                  # SauceDemo visual regression (baselines/)
│   ├── backend/                     # API / schema helpers
│   └── performance/               # pytest-benchmark + locustfile.py
├── 📁 pages/                        # 📄 Page Object Model (Selenium)
│   ├── base_page.py
│   ├── practice/                    # qa-practice-app flows
│   └── sauce/                       # SauceDemo cart, checkout, inventory, login
├── 📁 utils/                        # 🔧 Framework utilities (see each module)
│   ├── webdriver_factory.py         # Selenium driver lifecycle + cleanup
│   ├── playwright_factory.py        # Playwright browser lifecycle
│   ├── error_handler.py             # Clean errors, screenshots, stdlib retries
│   ├── diff_handler.py              # Pillow + pixelmatch image compare
│   ├── otel.py                      # OpenTelemetry wiring used from conftest
│   ├── test_data_manager.py         # JSON/YAML/CSV test data
│   ├── structured_logger.py         # Structured logging helpers
│   └── sql_connection.py            # SQLite helpers
├── 📁 config/                       # ⚙️ Environment configurations
│   ├── settings.py                  # Core configuration management
│   ├── local.yaml                   # Local development settings
│   ├── ci.yaml                      # CI/CD environment settings
│   └── capabilities.json            # Browser capabilities
├── 📁 locators/                     # 🎯 Element locators (Selenium)
│   ├── components/
│   ├── practice/
│   ├── sauce/
│   └── test_framework_locators.py
├── 📁 scripts/                      # 🛠️ Automation & utility scripts
│   ├── run_full_workflow.py         # 🚀 Complete QA automation pipeline
│   ├── run_tests.py                 # Test runner (by suite type, optional export)
│   ├── run_ci_checks.sh             # Code quality validation
│   ├── run_ci_checks_legacy.sh      # Legacy quality checks
│   └── normalize_results.py         # Data processing utilities
├── 📁 data/                         # 💾 Committed test data & generated configs
│   └── configs/                     # Environment-specific configs (YAML)
├── 📁 var/                          # 📦 Generated outputs (gitignored): reports, logs, screenshots, …
├── 📁 baselines/                    # 📸 Committed visual baselines (SauceDemo UI)
├── 📁 drivers/                      # 🚗 WebDriver executables
├── 📁 downloads/                    # 📥 Downloaded test artifacts
├── 📁 examples/                     # 💡 Usage examples & demos
├── 📁 resources/                    # 📦 Test resources & fixtures
└── (conftest.py, pytest.ini, pyproject.toml, …)
```

*(Committed fixtures live under `data/`; exported run history and reports default to `var/` — see `config/settings.py`.)*

## 🧪 Running Tests

### Unified Workflow (Recommended)
```bash
python scripts/run_full_workflow.py  # Complete pipeline: tests + reporting + analytics
```

### Manual Execution
```bash
# Clean development runs (minimal output)
pytest tests/
pytest tests/ui/playwright/test_playwright_smoke.py -m playwright -v

# Full reporting for CI/CD (detailed output)
pytest tests/ --cov-report=html

# With Allure reporting
pytest tests/ --alluredir=var/allure-results
allure serve var/allure-results

# Visual regression (Selenium + pixelmatch)
pytest tests/ui/visual/test_visual_regression.py -v

# Load testing
locust -f tests/performance/locustfile.py

# Benchmarking
pytest tests/performance/ --benchmark-only

# Parallel execution (4 workers)
pytest tests/ -n 4 --dist=loadfile

# Security-focused tests
pytest -m security tests/

# Database tests
pytest -m database tests/
```

**Note**: Tune reporting flags as needed (see `pytest.ini` and `docs/guides/PYTEST_README.md`).

## 📚 Documentation

| Feature | Tutorial | Description |
|---------|----------|-------------|
| **Local Development** | [🛠️ Local Dev Guide](docs/guides/LOCAL_DEV_GUIDE.md) | Development tools & local setup |
| **Pytest Configuration** | [🧪 Pytest Guide](docs/guides/PYTEST_README.md) | Testing framework setup & options |
| **Analytics** | [📊 Analytics Guide](docs/guides/ANALYTICS_AND_REPORTING.md) | Reports, exports, and workflow output |
| **Test Analytics** | [📈 Analytics Engine](docs/guides/TEST_ANALYTICS.md) | Flaky detection & reliability scoring |
| **API Testing** | [🔗 API Guide](docs/guides/API_TESTING.md) | REST automation with Allure |
| **Playwright** | [🎭 Playwright Guide](docs/guides/PLAYWRIGHT_INTEGRATION.md) | Modern browser automation |
| **Performance** | [⚡ Performance Guide](docs/guides/PERFORMANCE_MONITORING.md) | Load testing & benchmarking |
| **Error Recovery** | [🔄 Recovery Guide](docs/guides/ERROR_RECOVERY_AND_MONITORING.md) | Retries, logging, screenshots (see `utils/error_handler.py`) |
| **Data Management** | [💾 Data Guide](docs/guides/TEST_DATA_MANAGEMENT.md) | Test data & configurations |
| **Recommendations** | [💡 Best Practices](docs/guides/RECOMMENDATIONS.md) | Framework usage patterns |
| **All Docs** | [📖 Index](docs/INDEX.md) | Complete documentation |

## 🛠️ Automation Scripts

| Script | Purpose | Command |
|--------|---------|---------|
| **Full Pipeline** | Complete QA workflow | `python scripts/run_full_workflow.py` |
| **Environment Setup** | Auto-setup venv & deps | `./setup_env.sh` |
| **Result Normalization** | Data processing | `python scripts/normalize_results.py` |
| **Quality Checks** | Code validation | `bash scripts/run_ci_checks.sh` |
| **Test Runner** | Custom test execution | `python scripts/run_tests.py` |

## 🏆 What you get in the repo today

- **Layered tests**: unit, integration, UI (Selenium-heavy + Playwright smoke), accessibility, visual, performance, backend — see `tests/` and `pytest.ini` markers
- **Auth reuse for SauceDemo**: session fixture + `.auth/sauce.json` (see `conftest.py`, ADR-009)
- **Tracing**: OpenTelemetry hooks from `conftest.py` → `utils/otel.py` (minimal attribute contract: [`../shared-docs/docs/OTEL_TEST_RUN_ATTRIBUTES.md`](../shared-docs/docs/OTEL_TEST_RUN_ATTRIBUTES.md) when using the portfolio monorepo)
- **Parallel runs**: `pytest-xdist` (`pytest -n …`)
- **Quality**: `ruff`, `mypy`, `bandit`, `safety` in CI scripts where enabled

## 🚀 CI/CD Integration

CI is defined under `.github/workflows/` (for example `ci.yml` for PR checks, `full-tests.yml` and `nightly.yml` for broader suites). Open those files for the exact jobs, Python version, and commands.

## 💡 Best Practices

1. **Use the unified workflow** - `python scripts/run_full_workflow.py` for complete automation
2. **Check the tutorials** - See `docs/guides/` for feature guides  
3. **Run quality checks** - Use `bash scripts/run_ci_checks.sh` before committing
4. **Monitor analytics** - Review flaky summaries and performance trends
5. **Use appropriate test markers** - Leverage pytest markers for targeted test runs
6. **Enable parallel execution** - Use `pytest -n 4` for faster test runs in CI/CD
7. **Configure environments** - Use `config/local.yaml` for local development

## 🐛 Troubleshooting

### Common Issues & Solutions

**❌ Import Errors**
```bash
# Sync locked dependencies
uv sync --frozen
source .venv/bin/activate
```

**❌ Browser Driver Issues**
```bash
# Install Playwright browsers
uv run playwright install

# Selenium 4 uses built-in Selenium Manager (no webdriver-manager)
```

**❌ Visual regression setup**
```bash
# Pixelmatch + Pillow come from pyproject.toml / uv.lock
uv sync --frozen

# Run visual tests (creates baselines under baselines/ if missing — commit intentionally)
uv run pytest tests/ui/visual/test_visual_regression.py -v
```

**❌ Allure Reporting Issues**
```bash
# Install Allure CLI (macOS)
brew install allure

# Generate and serve report
allure serve var/allure-results
```

**❌ Performance Testing**
```bash
# Locust is declared in pyproject.toml
uv run locust -f tests/performance/locustfile.py
```

**❌ Code Quality Checks**
```bash
# Run all quality checks
bash scripts/run_ci_checks.sh

# Format code
uv run ruff format .

# Check types
uv run mypy .
```

### Environment-Specific Issues

**Local Development**: Use `config/local.yaml` for relaxed timeouts and debug logging
**CI/CD Environment**: Use `config/ci.yaml` for headless browsers and parallel execution
**Performance Issues**: Check system resources - framework requires 4GB+ RAM for full suite

## 🤝 Contributing

1. Fork the repository
2. Run quality checks: `bash scripts/run_ci_checks.sh`
3. Make changes and test: `uv run python scripts/run_full_workflow.py`
4. Follow the established patterns (Page Object Model, hamcrest assertions, etc.)
5. Update documentation if adding new features
6. Submit a pull request

### Development Workflow
```bash
# Set up development environment
./setup_env.sh

# Run tests in watch mode during development
uv run pytest tests/unit/ -v --tb=short

# Check code quality
uv run ruff check . && uv run mypy .

# Run full pipeline before committing
uv run python scripts/run_full_workflow.py
```

---

**Ready to automate your testing?** Start with `python scripts/run_full_workflow.py` 🚀

**Need help?** Check [docs/INDEX.md](docs/INDEX.md) for detailed guides.
