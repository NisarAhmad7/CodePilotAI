# CodePilotAI

**Multi-agent AI software engineering with LangGraph, FastAPI, and Docker.**

CodePilotAI turns a natural-language application request into a project plan, an ordered set of implementation tasks, and generated source files. Three specialized agents handle planning, architecture, and coding.

Run the workflow from the command line or send a request to the FastAPI endpoint.

## Live Demo

- [Demo Video](https://drive.google.com/file/d/1ytx1EvQRUVnaPmMq3VL-B9kj_pqqjUKn/view?usp=drive_link)
- [GitHub Repository](https://github.com/NisarAhmad7/CodePilotAI)
- [Docker Hub](https://hub.docker.com/r/nisar77/codepilotai) 
- [GitHub Actions](https://github.com/NisarAhmad7/CodePilotAI/actions)

## Agent Architecture

```mermaid
flowchart TD
    A[User request] --> B[Planner]
    B --> C[Project plan]
    C --> D[Architect]
    D --> E[Implementation tasks]
    E --> F[Coder]
    F --> G{Tasks remaining?}
    G -->|Yes| F
    G -->|No| H[Generated project files]
```

| Agent | Responsibility |
| --- | --- |
| Planner | Defines the application scope, features, technology stack, and files. |
| Architect | Breaks the plan into ordered tasks with file-level integration details. |
| Coder | Reads existing files and implements tasks using file tools. |

LangGraph manages the workflow and repeats the Coder step until the task list is complete. Pydantic models structure the plan, tasks, and coding progress.

## Features

- **Multi-agent orchestration:** Planner, Architect, and Coder agents with distinct responsibilities.
- **Structured outputs:** Pydantic models for project plans and implementation tasks.
- **File operations:** Read, write, and list files in the generated project workspace.
- **FastAPI:** Submit project requests through `POST /generate` and explore the API with Swagger UI.
- **Automated testing:** Pytest tests for workflow components, file tools, and CLI behavior.
- **Logging:** Track agent progress, file operations, warnings, and exceptions in `log.log`.
- **Docker:** Run the API in a container using the published image.
- **GitHub Actions:** View automated workflow runs in the Actions tab.

## FastAPI and Swagger UI

![CodePilotAI API documentation in Swagger UI](assets/swagger-ui.png)

Start the API locally, assuming the FastAPI application is in `api.py`:

```bash
uvicorn api:app --reload
```

Open [Swagger UI](http://127.0.0.1:8000/docs) to try the endpoints.

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Check whether the API is running. |
| `POST` | `/generate` | Generate a project from a user prompt. |
| `GET` | `/docs` | Open interactive Swagger documentation. |

## Engineering Report

[Read the CodePilotAI Engineering Report](reports/report.md)

### Example request

```bash
curl -X POST http://127.0.0.1:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"user_prompt":"Build a modern todo app using HTML, CSS, and JavaScript."}'
```

The API returns a `success` flag and the workflow result as a string. Generated files are written to the project workspace.

## Automated Testing

Run the test suite from the repository root:

```bash
python -m pytest -v
```

![Pytest test results](assets/pytest-results.png)

The tests cover areas including:

- Graph and agent behavior
- Prompt generation and state models
- File operations and path restrictions
- CLI execution and keyboard interruption

## Installation

```bash
git clone https://github.com/NisarAhmad7/CodePilotAI.git
cd CodePilotAI
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep `.env` out of Git and Docker images.

## Run from the CLI

```bash
python main.py
```

Enter a request when prompted:

```text
Enter your project prompt: Build a modern todo app using HTML, CSS, and JavaScript.
```

To change the graph recursion limit:

```bash
python main.py --recursion-limit 150
```

## Docker Deployment
![Docker Hub repository](assets/dockerhub.png) -->

With Docker running and your `.env` file configured, pull the published image:

```bash
docker pull nisar77/codepilotai:latest
```

Run the API container:

```bash
docker run --rm -p 8000:8000 --env-file .env nisar77/codepilotai:latest
```

Open [http://localhost:8000/docs](http://localhost:8000/docs).

To build and run the image locally:

```bash
docker build -t codepilotai .
docker run --rm -p 8000:8000 --env-file .env codepilotai
```

[View the image on Docker Hub](https://hub.docker.com/r/nisar77/codepilotai)

## GitHub Actions
![GitHub Actions run](assets/github-actions.png) -->

View workflow runs and their results in the [GitHub Actions tab](https://github.com/NisarAhmad7/CodePilotAI/actions).

## Project Structure

```text
CodePilotAI/
├── agent/
│   ├── graph.py
│   ├── prompts.py
│   ├── states.py
│   └── tools.py
├── tests/
├── assets/
│   ├── swagger-ui.png
│   └── pytest-results.png
├── generated_project/
├── .github/
│   └── workflows/
├── api.py
├── main.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## State and File Tools

- `Plan` stores the application description, stack, features, and files.
- `TaskPlan` stores ordered implementation steps.
- `CoderState` tracks the current step and task plan.

The Coder uses `read_file`, `write_file`, `list_file`, and `get_current_directory`. File tools resolve paths against the project root and reject paths outside it. This is not a sandbox for executing generated code.

## Logging

Runtime logs are written to `log.log`. They include agent progress, file operations, warnings, and exception tracebacks. Keep local logs out of version control.

## Example Generated Project

A request for a todo application might produce:

```text
generated_project/
├── index.html
├── style.css
└── app.js
```

The generated files depend on the request and the agent's plan.

<!-- Optional: add a screenshot of the generated app at assets/generated-todo.png.
![Generated todo application](assets/generated-todo.png)
-->

## Technology Stack

Python · LangGraph · LangChain · Groq · Pydantic · FastAPI · Pytest · Docker · GitHub Actions

## License

MIT License.