English | [Polski](README_PL.md) | [Français](README_FR.md)

# Selenium Grid Docker Tests

Automated browser test executed through **Selenium Remote WebDriver** in a Dockerized Selenium Grid environment with Chromium and noVNC.

The project verifies that DuckDuckGo returns search results for a configurable query. It demonstrates how a Python Selenium client running on the host machine can create and control a browser session inside a Docker container.

## Project objectives

This project demonstrates:

- Selenium Remote WebDriver;
- Selenium Grid running in Docker;
- Chromium execution inside a Linux container;
- reproducible environment configuration with Docker Compose;
- explicit waits with `WebDriverWait`;
- UI element interaction and CSS selectors;
- assertion of search results;
- environment-variable-based configuration;
- browser session monitoring through Selenium Grid UI and noVNC;
- reliable session cleanup with `driver.quit()`;
- technical logging;
- image pinning through a Docker digest.

## Scenario under test

The automated flow:

1. Connects to Selenium Grid at `http://localhost:4444`.
2. Creates a remote Chromium session.
3. Opens DuckDuckGo.
4. Locates the search field.
5. Enters a configurable search query.
6. Submits the search.
7. Waits for search result elements.
8. Counts the returned results.
9. Asserts that at least one result is present.
10. Closes the remote browser session.

Default test data:

```text
Search engine: DuckDuckGo
Search query: Netology
```

## Technology stack

- Python
- Selenium WebDriver
- Selenium Grid
- Chromium
- Docker
- Docker Compose
- noVNC
- Git and GitHub

## Project structure

```text
selenium-grid-docker-tests/
├── docs/
│   └── screenshots/
│       ├── selenium-grid-dashboard.png
│       ├── selenium-grid-ready.png
│       └── successful-test-run.png
├── .gitignore
├── docker-compose.yml
├── requirements.txt
├── test_docker.py
├── README.md
├── README_PL.md
└── README_FR.md
```

### Main files

- `test_docker.py` — remote browser test, logging, waits, assertion, environment-variable configuration, and session cleanup.
- `docker-compose.yml` — Selenium Grid and Chromium container configuration.
- `requirements.txt` — pinned Selenium Python client dependency.
- `docs/screenshots/` — execution evidence from Selenium Grid, readiness verification, and a successful test run.
- `.gitignore` — excludes virtual environments, caches, environment files, IDE data, logs, and macOS metadata.

## Prerequisites

- Docker Desktop;
- Docker Compose;
- Python 3.10 or newer;
- Internet access for DuckDuckGo and Docker image retrieval.

The current Docker image digest was verified on an Apple Silicon Mac using a Linux `aarch64` container.

## Installation

Clone the repository:

```bash
git clone https://github.com/dariamikitaninets-web/selenium-grid-docker-tests.git
cd selenium-grid-docker-tests
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

Install the Python dependency:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Start Selenium Grid

Validate the Compose configuration:

```bash
docker compose config
```

Start the container:

```bash
docker compose up -d
```

Check its status:

```bash
docker compose ps
```

Verify Selenium Grid readiness:

```bash
curl -sS http://localhost:4444/status | python3 -m json.tool
```

The response should contain:

```json
"ready": true
```

## Run the test

Standard execution:

```bash
python test_docker.py
```

Expected log output:

```text
INFO - Connecting to Selenium Grid: http://localhost:4444
INFO - Search query: Netology
INFO - Search results found: 10
INFO - Remote browser session closed
```

The exact result count may change because DuckDuckGo is an external service. The assertion requires at least one result.

## Observe the browser session

Open Selenium Grid UI:

```text
http://localhost:4444/ui/
```

Open noVNC:

```text
http://localhost:7900/?autoconnect=1&resize=scale
```

Run the test with an optional pause before closing the browser:

```bash
PAUSE_BEFORE_QUIT=true python test_docker.py
```

The script will wait for Enter before calling `driver.quit()`.

## Configuration

The test supports the following environment variables.

| Variable | Default | Purpose |
|---|---|---|
| `SELENIUM_HOST` | `localhost` | Host running Selenium Grid |
| `SELENIUM_PORT` | `4444` | Selenium Grid port |
| `SEARCH_URL` | `https://duckduckgo.com/` | Tested search page |
| `SEARCH_QUERY` | `Netology` | Search phrase |
| `PAUSE_BEFORE_QUIT` | `false` | Keep the remote session open until Enter is pressed |

Example with another query:

```bash
SEARCH_QUERY="software testing" python test_docker.py
```

Example with another Selenium host:

```bash
SELENIUM_HOST="192.168.1.10" python test_docker.py
```

## Stop the environment

```bash
docker compose down
```

## Docker configuration

The Compose file exposes:

| Port | Purpose |
|---|---|
| `4444` | Selenium Grid and Remote WebDriver |
| `7900` | noVNC browser preview |

The browser container receives `2 GB` of shared memory to reduce Chromium instability caused by limited `/dev/shm`.

The image is pinned by digest instead of using the mutable `latest` tag. This preserves the exact image verified during project preparation.

## Execution evidence

### Selenium Grid dashboard

![Selenium Grid dashboard](docs/screenshots/selenium-grid-dashboard.png)

### Selenium Grid readiness

![Selenium Grid ready](docs/screenshots/selenium-grid-ready.png)

### Successful automated execution

![Successful test run](docs/screenshots/successful-test-run.png)

## Validation performed

The project was verified with:

- a running Selenium Grid container;
- Grid readiness response containing `"ready": true`;
- a remote Chromium session visible through Grid UI and noVNC;
- repeated successful search execution;
- ten result elements returned during the documented runs;
- automatic session closure;
- optional pause mode;
- configurable search query.

## Skills demonstrated

- containerized browser-test environment preparation;
- Docker Compose configuration;
- Selenium Grid administration;
- Remote WebDriver usage;
- synchronization with explicit waits;
- CSS selector usage;
- assertion design;
- environment-variable configuration;
- technical troubleshooting;
- Docker image inspection and digest pinning;
- execution evidence collection;
- Git remote and fork management.

## Current limitations

- the project currently contains one search scenario;
- it depends on DuckDuckGo availability and page structure;
- the selector `article[data-nrn='result']` may require maintenance if the external UI changes;
- no automated GitHub Actions workflow is included yet;
- Grid readiness is checked manually before execution;
- the pinned digest was verified on Apple Silicon and should be revalidated on other architectures;
- the current execution mode is a standalone Python script rather than a full pytest suite.

## Possible extensions

- Docker healthcheck and automatic readiness waiting;
- pytest conversion with fixtures;
- GitHub Actions execution;
- screenshot and page source collection after failure;
- parametrized search queries;
- negative and empty-query scenarios;
- test reports;
- cross-browser nodes;
- parallel Selenium Grid sessions;
- Page Object Model;
- containerized Python test runner.

## Project origin and contribution

This repository is a fork of the course starter project created by **Anatoly Slabodenyuk**:

```text
https://github.com/AnatolySlabodenyuk/autotest_docker
```

The original source is preserved through the GitHub fork relationship and the `upstream` remote.

Portfolio extensions implemented in this fork include:

- reproducible Docker Compose configuration;
- Selenium image pinning by digest;
- environment-based Selenium host, port, URL, and query configuration;
- English code comments and logging;
- optional noVNC observation mode;
- guaranteed remote-session cleanup;
- increased explicit wait timeout;
- execution evidence;
- expanded `.gitignore`;
- multilingual professional documentation.

## Author

**Daria Mikitaninets**

QA portfolio project focused on Selenium Grid, Dockerized browser automation, Remote WebDriver, and reproducible test environments.



🚀 Autotest Docker

Репозиторий с примером настройки и запуска автотестов с использованием Docker и Selenium.
Цель проекта — показать, как можно создать переносимое тестовое окружение для UI-тестов на Python с помощью контейнеризации.
