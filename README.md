# GraphRAG Personal AI Assistant

[![CI](https://github.com/GabrielPedrosoFerreira/graphrag-personal-ai-assistant/actions/workflows/ci.yml/badge.svg)](https://github.com/GabrielPedrosoFerreira/graphrag-personal-ai-assistant/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
![License](https://img.shields.io/badge/license-MIT-green)

**A personal AI agent with long-term memory built on GraphRAG (Graph Retrieval-Augmented Generation).**
It connects work tasks, notes, contacts, appointments and personal projects in a Neo4j knowledge graph,
answers questions with cited sources, and drafts real-world actions (schedule, verify, contact) that only run after human approval.

> **Status:** early development (v0.1). The sections below describe the v1 scope; features are checked off in the [Roadmap](#roadmap) as they ship.

---

## Why I built this

**Situation.** As a software engineer, my day mixes work demands (tasks, bugs, technical decisions, documentation) with personal ones
(booking an appointment, confirming a piece of information, reaching out to someone, moving side projects forward).
That context lives in different places, and a plain chatbot forgets it or answers without saying where the answer came from.

**Task.** Build an assistant that remembers how these pieces connect, answers with traceable sources,
and helps me act on them, without ever acting on my behalf without approval and without sending private data to third parties.

**Action.** Instead of plain vector search, the assistant stores memory as a knowledge graph and retrieves connected facts
before calling the Large Language Model (LLM). Agents built with LangGraph use that memory to draft actions, and a
Model Context Protocol (MCP) server lets external AI clients query the same memory.

**Result.** The [benchmark](#results) compares vector Retrieval-Augmented Generation (RAG) against GraphRAG on the same synthetic dataset.

## How it works

```mermaid
flowchart LR
    subgraph Sources["Synthetic sources"]
        T[Work tasks]
        N[Notes]
        C[Contacts]
        A[Appointments]
        P[Projects]
    end
    Sources --> I[Ingestion<br/>LLM entity and relation extraction]
    I --> G[(Neo4j<br/>knowledge graph + vector index)]
    G --> R[GraphRAG retriever]
    R --> AG[LangGraph agent]
    AG --> D[Action drafts]
    D --> H{Human approval}
    R --> API[FastAPI REST API]
    R --> MCP[MCP server]
```

1. **Ingestion:** an LLM extracts entities (`Contact`, `Appointment`, `Task`, `Project`, `Note`) and their relations.
2. **Memory:** Neo4j stores the graph and the embeddings in one place.
3. **Retrieval:** GraphRAG combines vector similarity with graph traversal, so multi-hop questions such as
   *"Which doctor did I see last time, when was it and how do I reach them?"* are answered from connected facts.
4. **Agent:** a LangGraph workflow drafts actions and pauses for human-in-the-loop approval.
5. **Interfaces:** a REST API (OpenAPI/Swagger) and an MCP server for clients such as Claude.

## Key features (v1 scope)

- **Cited answers:** every answer lists the graph nodes it came from; no source, no claim.
- **Human-in-the-loop:** the agent drafts appointments and messages; nothing is sent without explicit approval.
- **Privacy-first, local-first:** runs fully local with Ollama and Neo4j in Docker; the repository uses only a fictional persona with synthetic data.
- **LLM-agnostic:** Ollama (default, no paid key), Claude or OpenAI.
- **MCP server:** exposes the memory as tools to AI agents and coding assistants.
- **Measured, not assumed:** a reproducible vector RAG vs GraphRAG benchmark.

## Results

| Metric | Vector RAG | GraphRAG |
|---|---|---|
| Correct source in first result | _pending_ | _pending_ |
| Correct answers (multi-hop questions) | _pending_ | _pending_ |

Numbers are filled only from a real run of `uv run python -m personal_assistant.evaluation`.

Related research that motivated this project:
- Xu et al., *Retrieval-Augmented Generation with Knowledge Graphs for Customer Service Question Answering*, SIGIR 2024.
- Microsoft Research, *From Local to Global: A Graph RAG Approach to Query-Focused Summarization*, 2024.

## Tech stack

Python 3.12 · uv · Neo4j · neo4j-graphrag · LangGraph · FastAPI · MCP Python SDK · Ollama / Claude / OpenAI · pytest · ruff · mypy · Docker Compose · GitHub Actions

### Prerequisites
- Python 3.12+ and [uv](https://docs.astral.sh/uv/)
- Docker
- Optional: [Ollama](https://ollama.com/) for a fully local LLM

## Getting started

```bash
git clone https://github.com/GabrielPedrosoFerreira/graphrag-personal-ai-assistant.git
cd graphrag-personal-ai-assistant
cp .env.example .env        # fill in your local values
uv sync
uv run pre-commit install   # secret scanning with gitleaks before each commit
docker compose up -d        # starts Neo4j
```

## Environment variables

| Name | Purpose |
|---|---|
| `LLM_PROVIDER` | `ollama`, `anthropic` or `openai` |
| `LLM_MODEL` | Model name for the selected provider |
| `OLLAMA_BASE_URL` | Local Ollama endpoint |
| `ANTHROPIC_API_KEY` | Only when using Claude |
| `OPENAI_API_KEY` | Only when using OpenAI |
| `NEO4J_URI` | Neo4j connection URI |
| `NEO4J_USERNAME` | Neo4j user |
| `NEO4J_PASSWORD` | Neo4j password |

Values live only in your local `.env`, which is ignored by Git.

## Running tests

```bash
uv run pytest                 # tests with coverage (minimum 80%)
uv run ruff check . && uv run ruff format --check .
uv run mypy
```

## Project structure

```
src/personal_assistant/   # application package (ingestion, graph, retrieval, agent, api, mcp_server, evaluation)
tests/                    # unit and integration tests
data/synthetic/           # fictional persona dataset
.github/                  # CI, Dependabot, issue and PR templates
```

## Commit and branch conventions

- Commits: `TYPE: short imperative description` with `FEAT`, `FIX`, `REFACTOR`, `DOCS`, `TEST`, `CHORE`, `BUILD`, `CI`.
- Branches: `feature/...`, `fix/...`, `docs/...`; `main` is protected and requires a pull request with green Continuous Integration (CI).

## Roadmap

- [ ] Synthetic persona dataset
- [ ] Ingestion pipeline with LLM entity and relation extraction
- [ ] GraphRAG and vector RAG retrievers with cited answers
- [ ] LangGraph agent with `draft_appointment`, `draft_message` and `verify_fact`
- [ ] FastAPI endpoints and MCP server
- [ ] Vector RAG vs GraphRAG benchmark
- [ ] v2: Google Calendar and Gmail integrations (still human-approved)
- [ ] v2: web front end with knowledge graph visualization

## License

[MIT](LICENSE)
