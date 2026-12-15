# RavX — AI Assistant for Temporal Task Scheduling and Decomposition

RavX is an AI personal assistant that turns plain-English commands into real actions: it tracks tasks and deadlines, summarizes your inbox, drafts email replies, and schedules meetings on Google Calendar.

> *"Add task submit the report by Friday"* → saved with a parsed deadline
> *"Summarize my emails"* → GPT summary of unread Gmail
> *"Draft a reply"* → reply drafted, sent only after you confirm
> *"Schedule a meeting tomorrow at 4"* → event created on Google Calendar

<!-- Add a screenshot or demo GIF here: ![RavX demo](docs/demo.gif) -->

## Features

- **Natural-language task management** — add tasks, list today's tasks, view today's and upcoming deadlines (IST-aware date parsing)
- **Gmail integration** — summarize unread emails and draft replies with GPT-4o-mini; nothing is sent without explicit user confirmation
- **Google Calendar integration** — create events from natural-language meeting requests
- **Secure sign-in** — Google OAuth 2.0 with HMAC-signed stateless sessions
- **Agent layer (in progress)** — semantic intent classification, embedding-based memory, goal decomposition into a work breakdown structure, conflict resolution and ML-based priority scoring

## Architecture

```mermaid
flowchart LR
    U[User / Web frontend] -->|HTTPS| API[FastAPI backend]
    API --> AUTH[Google OAuth 2.0<br/>signed session cookie]
    API --> ROUTER[Command router]
    ROUTER --> TASKS[(SQLite<br/>tasks & deadlines)]
    ROUTER --> GMAIL[Gmail API]
    ROUTER --> CAL[Google Calendar API]
    ROUTER --> LLM[OpenAI GPT-4o-mini]
    subgraph Agent modules
        IC[Intent classifier<br/>sentence-transformers]
        MEM[Embedding memory]
        WBS[Goal / WBS decomposer]
        PRI[Priority optimizer<br/>RandomForest]
        EXE[Executor & task monitor]
    end
    ROUTER -.-> IC
```

## Tech stack

| Area | Tools |
|---|---|
| Backend | Python, FastAPI, Uvicorn |
| AI / ML | OpenAI API (GPT-4o-mini), sentence-transformers (all-MiniLM-L6-v2, all-mpnet-base-v2), scikit-learn |
| Integrations | Gmail API, Google Calendar API, Google OAuth 2.0 |
| Storage | SQLite |
| Deployment | Docker |

## Project structure

| File (agent modules live in `modules/`) | Purpose |
|---|---|
| `app.py` | FastAPI app: auth, sessions, task commands, Gmail and Calendar actions |
| `modules/intent_classifier.py` | Embedding similarity to classify a command as calendar / email / to-do |
| `modules/short_memory.py`, `memory_store.py`, `embedding_cache.py` | Store and retrieve similar past tasks via embeddings |
| `modules/goal_decomposer.py`, `wbs_decomposer.py`, `planning_agent.py`, `llm_planner.py` | Break large goals into scheduled subtasks |
| `modules/priority_optimizer.py` | RandomForest model that learns task priority from execution logs |
| `modules/task_conflict_resolver.py` | Detects overlapping scheduled tasks |
| `modules/executor_agent.py`, `task_monitor.py`, `notification_queue.py`, `scheduler.py` | Execute queued tasks and send reminders |
| `modules/email_rule_engine.py`, `email_generator.py`, `email_executor.py` | Rule- and LLM-based email automation |

## Run locally

```bash
git clone https://github.com/arjungkurup0404/RavX.git
cd RavX
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # then fill in your keys
uvicorn app:app --reload
```

Open http://localhost:8000/docs for the interactive API docs.

**Google setup:** create an OAuth client in Google Cloud Console, enable the Gmail and Calendar APIs, and add your redirect URI (update `GOOGLE_REDIRECT_URI` in `app.py` for local use).

### With Docker

```bash
docker build -t ravx .
docker run -p 8080:8080 --env-file .env ravx
```

## Roadmap

- [ ] Wire the agent modules (intent classifier, WBS decomposer, priority optimizer) into the main API
- [ ] Refresh-token handling so sessions survive access-token expiry
- [ ] Move draft cache and sessions to persistent storage
- [ ] Redeploy with a public demo

## Team & my contribution

College group project.
- **Arjun G Kurup** — designed and built the entire backend: FastAPI API, OAuth and sessions, Gmail/Calendar integrations, LLM features, database, and all agent modules.
- Frontend built by a teammate (hosted on Hostinger).
