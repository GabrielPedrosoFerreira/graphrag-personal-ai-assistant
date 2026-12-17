# CLAUDE.md

## Project overview
`graphrag-personal-ai-assistant` is a personal AI agent with long-term memory built on GraphRAG (Graph Retrieval-Augmented Generation).
It links work tasks, notes, contacts, appointments and personal projects in a knowledge graph, answers questions with cited sources,
and drafts actions (schedule, verify, contact) that only run after human approval.

The repository uses a **fictional persona with synthetic data only**. Real personal or employer data must never be added.

## Tech stack
- Python 3.12, managed with `uv`
- Neo4j 5 (graph + vector index) via Docker Compose, accessed with `neo4j-graphrag`
- LangGraph (agent workflow and human-in-the-loop interrupts)
- FastAPI (REST API with OpenAPI/Swagger)
- MCP (Model Context Protocol) server using the official Python SDK
- LLM-agnostic: Ollama (local default), Claude or OpenAI
- Quality: `ruff` (lint + format), `mypy` (strict), `pytest`

## Architecture
Single Python package, organized by responsibility. Keep it simple: no extra layers until a real need appears.

```
src/personal_assistant/
  ingestion/     # load synthetic sources, extract entities and relations with the LLM
  graph/         # Neo4j schema, writes and queries
  retrieval/     # vector RAG and GraphRAG retrievers
  agent/         # LangGraph workflow and action-drafting tools
  api/           # FastAPI routes (/ingest, /ask, /actions)
  mcp_server/    # MCP tools exposing the memory to external agents
  evaluation/    # vector RAG vs GraphRAG benchmark
data/synthetic/  # fictional persona dataset (JSON/Markdown)
tests/
```

Core domain terms: `Persona`, `Task`, `Note`, `Contact`, `Appointment`, `Project`, `Source`, `ActionDraft`.

## Commands
- Install: `uv sync`
- Start Neo4j: `docker compose up -d`
- Ingest synthetic data: `uv run python -m personal_assistant.ingestion`
- Run API: `uv run fastapi dev src/personal_assistant/api/main.py`
- Run MCP server: `uv run python -m personal_assistant.mcp_server`
- Tests: `uv run pytest --cov`
- Lint/format/types: `uv run ruff check . && uv run ruff format --check . && uv run mypy src`
- Benchmark: `uv run python -m personal_assistant.evaluation`

## Coding conventions
- Follow PEP 8 and PEP 484 type hints on every public function.
- Names come from the domain (`draft_appointment`, `find_related_contacts`), never generic (`helper`, `manager`, `utils`).
- Single Responsibility Principle (SRP) per module and function; avoid duplication, but do not abstract before the second real use.
- Use `async`/`await` end to end for I/O (Neo4j, LLM, HTTP); never block the event loop.
- Configuration via `pydantic-settings` read from environment variables.

## Business rules
- Every answer cites its sources (node type and id). No source, no claim: answer "I don't know".
- The graph suggests, the source confirms: a retrieved fact is shown together with the record it came from.
- Actions are drafts. The agent never sends a message or books an appointment without explicit human approval.

## Testing
- Test-Driven Development (TDD) for retrieval and agent rules.
- Minimum coverage: 80%.
- Prefer real dependencies (Neo4j in Docker for integration tests, a fake LLM with deterministic outputs) over heavy mocking.
- Benchmark results in the README must come from a real run of the evaluation module. Never invent numbers.

## Git workflow
- Default branch: `main`, protected; changes go through pull requests with green CI.
- Branches: `feature/<short-description>`, `fix/<short-description>`, `docs/<short-description>`.
- Commits: `TYPE: short imperative description` with types FEAT, FIX, REFACTOR, DOCS, TEST, CHORE, BUILD, CI.
  Example: `FEAT: add appointment draft tool`.

## Security rules
- Never commit secrets, API keys, tokens, passwords or connection strings. Use a local `.env` (ignored by Git).
- Keep `.env.example` updated with variable names only, never values.
- Never add real personal data (LGPD/GDPR); the dataset is synthetic.
- Personal notes go in `CLAUDE.local.md`, which is ignored by Git.

## Language rule
All repository content (code, comments, docs, commits, branches, issues, PRs) is written in English.
