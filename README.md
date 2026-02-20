# 📋 signaal-template

A Gemma3 app plugin for [signaalbot](https://github.com/startung/signaalbot) - chat with a locally hosted instance of Gemma3.

## 🧠 What is this?

signaal-gemma3 is a command app that plugs into signaalbot. It allow access to a locally hosted (ollama) version of gemma3:12b-it-qat

## 📦 Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (recommended for dependency management)
- A running [signaalbot](https://github.com/startung/signaalbot) instance
- A running [ollama](https://ollama.com) instance

## 🚀 Getting Started

### Clone the repo

```bash
git clone https://github.com/startung/signaal_gemma3.git
cd signaal_gemma3
```

### Setup uv to manage dependencies

```bash
uv sync 
```

### Run tests

```bash
uv run pytest
```

### Interactive CLI

For local testing without signaalbot:

```bash
uv run python cli.py
```

## 🏗️ Architecture

This project implements the `CommandApp` interface from signaalbot:

| File | Purpose |
|---|---|
| `gemma3_app.py` | Main app — extends `CommandApp` with the Gemma3 functionailty |
| `app_interface.py` | Local copy of the abstract base class for development |

When deployed, `app_interface.py` is provided by signaalbot itself — the local copy is only used for standalone development and testing.

## 📝 License

See [LICENSE](LICENSE) for details.
