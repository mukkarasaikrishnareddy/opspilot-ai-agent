# OpsPilot — AI Operations Agent

## 1. Project Overview

OpsPilot is a Python-based AI Operations Agent designed to assist with application health monitoring and infrastructure operations.

The project explores how AI agents can interact with operational tools, retrieve system information, analyse service health, and assist engineers with troubleshooting tasks.

The initial version provides a FastAPI backend with predefined operational tools for checking service health.

The long-term objective is to extend OpsPilot into an intelligent operations platform capable of monitoring applications, investigating failures, and integrating with containerised and Kubernetes-based environments.

## 2. Architecture

The initial architecture consists of three main components:

- **API Layer:** FastAPI receives HTTP requests and exposes operational endpoints.
- **Tool Layer:** Python functions perform predefined operational tasks, such as checking service health.
- **Response Layer:** Returns structured JSON responses containing service information and health status.

### Architecture Flow

```text
       User / API Client
              |
              v
         FastAPI
              |
              v
       Health Check Tool
              |
              v
      Service Information
              |
              v
       JSON Response
```

Future versions will introduce LangGraph-based agent orchestration, local LLM integration, monitoring systems, and Kubernetes operations.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| FastAPI | REST API development |
| Pydantic | Request validation |
| Pytest | Application testing |
| Docker | Application containerisation |
| Git | Version control |
| GitHub | Source code management |

## 4. Setup Instructions

### Prerequisites

- Python 3.12
- Git
- Docker

### Installation

1. Clone the repository to your local machine.

```bash
git clone <your-repository-url>
cd opspilot-ai-agent
```

2. Create a Python virtual environment.

```bash
python3.12 -m venv .venv
```

3. Activate the virtual environment.

```bash
source .venv/bin/activate
```

4. Install the required dependencies.

```bash
pip install -r requirements.txt
```

5. Start the FastAPI application.

```bash
uvicorn app.main:app --reload
```

6. Open the API documentation.

```text
http://127.0.0.1:8000/docs
```

## 5. API Endpoints

The initial version supports GET and POST HTTP methods.

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Checks API health |
| POST | /tools/health-check | Checks the health of a registered service |

### Example POST Request

Endpoint:

```text
POST /tools/health-check
```

Request body:

```json
{
  "service_name": "opspilot-api"
}
```

Expected response:

```json
{
  "service": "opspilot-api",
  "status": "healthy",
  "cpu_usage": 25,
  "memory_usage": 40
}
```

Unknown services return an HTTP 404 response.

## 6. Testing Instructions

1. Navigate to the project directory.
2. Activate the Python virtual environment.

```bash
source .venv/bin/activate
```

3. Execute the test suite using Pytest.

```bash
pytest -v
```

4. Verify that all test cases pass successfully.

## 7. Docker Build and Run Instructions

### Build Docker Image

Build the Docker image using:

```bash
docker build -t opspilot-ai-agent:1.0 .
```

### Run Docker Container

Create and start a container:

```bash
docker run -d \
  --name opspilot \
  -p 8000:8000 \
  opspilot-ai-agent:1.0
```

### Verify Container Status

Check running containers:

```bash
docker ps
```

To inspect all containers, including stopped ones:

```bash
docker ps -a
```

### Verify Application Health

Execute:

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{
  "status": "ok"
}
```

### View Container Logs

```bash
docker logs opspilot
```

### Stop and Remove Container

```bash
docker rm -f opspilot
```

## 8. Current Limitations

- The current service health information is simulated rather than collected from real infrastructure.
- No LLM or autonomous agent orchestration has been integrated yet.
- The application does not currently integrate with Kubernetes or Prometheus.
- There is no persistent database for storing operational history.
- Authentication and role-based access control are not implemented.
- The application currently supports a limited set of predefined operational tools.

These limitations will be addressed in future development phases as OpsPilot evolves into a more comprehensive AI-powered operations platform.
