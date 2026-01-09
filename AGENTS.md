# Repository Guidelines

## Project Structure & Module Organization

- Source code lives at `/root/vision_one`.
- Core modules: `config.py` (env loading and base URL), `client.py` (HTTP helper).
- Scripts live in `/root/vision_one/scripts` and are runnable with `-m`.
- Local configuration is stored in `.env` (ignored by `.gitignore`).
- Virtual environment lives in `.venv` (local only).

## Build, Test, and Development Commands

- Create venv: `python3 -m venv /root/vision_one/.venv`
- Install deps: `/root/vision_one/.venv/bin/python -m pip install -r /root/vision_one/requirements.txt`
- Run endpoint list: `cd /root/vision_one && ./.venv/bin/python -m scripts.get_endpoint_list`

There is no build step; scripts run directly from the venv interpreter.

## Coding Style & Naming Conventions

- Python 3.12, 4-space indentation.
- Use snake_case for files and functions (e.g., `get_endpoint_list.py`).
- Keep scripts small and focused on a single API call.
- Avoid hardcoding secrets; load config via `config.py`.
- No formatter or linter is configured yet.

## Testing Guidelines

- No tests are currently implemented.
- If adding tests, keep them under `/root/vision_one/tests` and prefer `pytest`.
- Name tests `test_*.py` and keep fixtures minimal.

## Commit & Pull Request Guidelines

- This repository is not a Git checkout, so no commit history or conventions exist.
- If using version control, keep commits small and descriptive (e.g., "Add endpoint list script").
- PRs should include: purpose, how to run/verify, and any API parameters added.

## Security & Configuration Tips

- Store the API key in `/root/vision_one/.env` as `VISION_ONE_API_KEY`.
- Do not commit `.env` or output containing secrets.
- The base URL can be overridden via `VISION_ONE_BASE_URL`.
