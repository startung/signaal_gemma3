# Development Plan

This document tracks the step-by-step roadmap for building signaal-gemma3 using test-driven development.

Each step will follow the TDD cycle: write a failing test → implement → refactor.

---

## Status Key

- ⬜ Not started
- 🟡 In progress
- ✅ Complete

## Progress

| Step | Name | Description | Status |
|------|------|-------------|--------|
| 1 | Stub `handle()` | Implement a minimal `handle()` method so the class is concrete and testable | ✅ |
| 2 | Single-turn ollama call | Send user input to `gemma3:12b-it-qat` via ollama and return the response | ✅ |
| 3 | Per-sender conversation history | Maintain multi-turn chat context per sender, stored to disk in `data_dir` as JSON | ✅ |
| 4 | `help` command | Return a usage string when args is `"help"` | ✅ |
| 5 | `clear` command | Delete the sender's stored history and confirm | ✅ |
| 6 | Ollama unavailable handling | Return a clean error string when ollama isn't reachable | ✅ |
