# REST API Security Testing Framework

An automated, specification-driven security testing framework for authorised RESTful APIs, with role-based differential testing.

Final Year Project (6CS007 Project and Professionalism).

## Project Overview
The framework imports an OpenAPI/Swagger file or Postman collection, logs in as each user role, generates controlled test requests for every endpoint, and reports authentication, authorisation, input-handling and security-configuration weaknesses with evidence.

## Structure
| Folder | Purpose |
| --- | --- |
| `backend/` | FastAPI backend: parser, auth/roles, generator, modules, engine, analyser, evidence, reports |
| `target-api/` | Controlled customer API with vulnerable and hardened modes (ground truth) |
| `frontend/` | React dashboard |
| `samples/` | Sample OpenAPI / Postman files |
| `docs/` | Diagrams, design, evaluation results |

## Run the backend (PowerShell)

    cd backend
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    uvicorn app.main:app --reload --port 8000

Docs at http://localhost:8000/docs

## Run the target API (PowerShell)

    cd target-api
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    $env:MODE="vulnerable"; uvicorn app.main:app --reload --port 9000

## Ethics
Defensive tool only. Targets an allow-list; use only on the bundled test API, practice apps, or systems you are authorised to test.

## Status
Iteration 1: walking skeleton.