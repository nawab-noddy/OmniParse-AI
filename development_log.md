
# Project Development Log

## 19/11/2026

- Completed `database.py` and `base.py`.
- Initiated and completed `document.py`.
- Added comments at the top of `document.py` to make the file and its functionality easier to understand.

---

## 27/11/2026

- Started implementing **Alembic** as the database migration tool for SQLAlchemy, enabling schema changes to be tracked, applied, and rolled back without unnecessarily losing existing data.
- Completed `config.py`.
- Started working on the Alembic setup and configuration.

---

## 28/11/2026

### Infrastructure & Database Setup

- Created `docker-compose.yml` and `.env`.
- Downloaded and installed Docker Desktop.
- Successfully ran Docker.
- Executed the commands to build the tables and run the database migration scripts.

> **Milestone 1 Completed.**

### Milestone 2 — Started

- Created `schemas.py` and `storage.py`.
- Started working on `documents.py` in the `src/api/routes/` directory.
- Completed the router for the documents API.
- Added the FastAPI router to `main.py`.
- Completed the routing configuration in `src/main.py`.

---
## 30/11/2026

- Completed `celery.py` configuration.
- Configured the **Redis broker and backend** to facilitate task queuing and result handling, allowing Redis to manage task communication with FastAPI while PostgreSQL remains the durable storage layer.
- Started working on `src/tasks/document_tasks.py`:
  - Implementing database session initialization and handling.
  - Working on clean status updates and logging for task execution.
- Made initial progress on `document_tasks.py`.

04/12/2026
complete the `document_tasks.py`.

05/12/2026

add some more bugs even prev one is not working
make some changes but still fcked.
 I have to run the docker and 2 terminal check gemini and read it