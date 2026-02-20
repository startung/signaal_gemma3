# Changelog

All notable changes to this project will be documented in this file.

## [unreleased] - YYYY-MM-DD

### Added
- Stub `handle()` method on `Gemma3App` making the class concrete
- `pytest` dev dependency
- Single-turn ollama integration via `ollama.Client`; `handle()` now sends user input to `gemma3:12b-it-qat` and returns the response
- `ollama_host` constructor parameter (defaults to `http://localhost:11434`)
- Per-sender conversation history stored as JSON in `data_dir/gemma3/{sender}.json`; full chat context is sent to ollama on each call
- Streaming responses from ollama: `handle()` is now a generator yielding one line at a time; blank lines are suppressed
- `help` command (case-insensitive): returns usage without calling ollama
- `clear` command (case-insensitive): deletes the sender's history file and confirms; safe to call with no existing history
- Ollama unavailable handling: yields a user-friendly error message on `httpx.ConnectError`; history is not saved on failure
