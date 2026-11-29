# agent-memory-mini
[![CI](https://github.com/Xylos-Labs/agent-memory-mini/actions/workflows/ci.yml/badge.svg)](https://github.com/Xylos-Labs/agent-memory-mini/actions/workflows/ci.yml)

Tiny file-based session memory for coding agents: remember, recall, list, summarise. No server, no API key, no GPU, no embeddings.

Built by [Xylos Labs](https://github.com/Xylos-Labs) as an open-source, reproducible project. The store is one JSONL file, one record per line, so you can read it, grep it, and back it up like any other file.

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

# Save a note
python -m agent_memory remember "fixed login bug" --tags bug,auth
# {"id": "a1b2c3d4", "timestamp": "...", "session": "default",
#  "text": "fixed login bug", "tags": ["auth", "bug"]}

# Find it later by keyword (text + tags, best match first)
python -m agent_memory recall "login bug"

# Newest notes, or filtered
python -m agent_memory list --limit 10
python -m agent_memory list --tag bug

# Counts only, no invented content
python -m agent_memory summary --days 7

# Delete by id (or unique prefix)
python -m agent_memory forget a1b2c3d4
```

## How it works

**Store.** Default `.agent-memory/memory.jsonl` in the current directory. Override with `--store PATH` or `AGENT_MEMORY_STORE`. Each record has `id`, `timestamp`, `session`, `text`, `tags`.

**Recall.** Keyword search only: score is how many query words appear in the text or tags, ties break newest first. No embeddings, no LLM, so results are explainable and offline.

**Summary.** Counts by tag and by session for the last N days, plus the 5 newest notes. It never invents content.

## Project layout

```
src/agent_memory/   package: store (JSONL), search (keyword), summary (counts), CLI
tests/              pytest: store, search, CLI subprocess
```

## Licence

Code: MIT (see [LICENSE](LICENSE)).
