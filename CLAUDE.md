# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
uv sync              # install/sync dependencies
uv run pytest        # run all tests
uv run pytest tests/test_template_app.py::test_name  # run a single test
uv run python cli.py # interactive REPL for manual testing
```

## Architecture

This is a [signaalbot](https://github.com/startung/signaalbot) plugin that provides access to a locally hosted Gemma3 model via [ollama](https://ollama.com).

**Plugin interface:** `CommandApp` (defined in `app_interface.py`) is the abstract base class that all signaalbot apps must implement. It requires:
- `name` property (str)
- `description` property (str)
- `handle(args: str, sender: str = "") -> Iterator[str]` method — a generator yielding one line at a time

**Key distinction:** `app_interface.py` is a local copy for standalone development and testing only. In production, signaalbot provides it via `signal_bot.app_interface`. The import at the top of `gemma3_app.py` must be switched between dev and prod:
- Dev: `from app_interface import CommandApp`
- Prod: `from signal_bot.app_interface import CommandApp`

**`cli.py`** is a simple interactive REPL that instantiates `Gemma3App` and calls `handle()` in a loop — useful for local testing without a running signaalbot instance.

**Development workflow:** PLAN.md tracks the TDD roadmap (write failing test → implement → refactor).
