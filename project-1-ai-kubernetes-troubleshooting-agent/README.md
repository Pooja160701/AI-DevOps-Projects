# AI Kubernetes Troubleshooting Agent

AI-powered Kubernetes incident investigation platform built with LangGraph, FastAPI, OpenAI, Streamlit, and Kubernetes.

The system automatically collects cluster telemetry, analyzes failures, performs root cause analysis using rule-based reasoning and LLMs, and generates actionable remediation recommendations.

---

## Overview

Modern Kubernetes environments generate large volumes of operational data, making troubleshooting time-consuming and error-prone.

This project automates Kubernetes incident investigations by:

* Collecting pod, deployment, service, endpoint, event, and log data
* Detecting common Kubernetes failure patterns
* Performing AI-assisted root cause analysis
* Generating remediation and prevention recommendations
* Storing investigation history for future review
* Providing both API and dashboard interfaces

---

## Architecture

![Architecture Diagram](docs/architecture.png)

### Investigation Flow

```text
Kubernetes Cluster -> FastAPI API -> LangGraph Workflow -> Pod Inspector -> Logs Collector -> Events Analyzer -> Deployment Inspector -> Network Inspector -> Endpoint Inspector -> Rule Engine -> OpenAI Root Cause Agent -> SQLite Incident Storage -> Streamlit Dashboard
```

---

## Supported Failure Scenarios

| Failure Type                | Supported |
| --------------------------- | --------- |
| CrashLoopBackOff            | ✅         |
| OOMKilled                   | ✅         |
| ImagePullBackOff            | ✅         |
| Pending Pods                | ✅         |
| DNS Resolution Failures     | ✅         |
| Service Selector Mismatch   | ✅         |
| Readiness Probe Failures    | ✅         |
| Deployment Rollout Failures | ✅         |

---

## Tech Stack

### Infrastructure

* Kubernetes (Kind)
* Docker
* FastAPI
* Streamlit

### AI & Orchestration

* OpenAI GPT
* LangGraph

### Data Layer

* SQLite
* SQLAlchemy

### Python Libraries

* Kubernetes Python SDK
* Pydantic
* Requests
* Uvicorn

---

## Features

### Kubernetes Telemetry Collection

* Pod inspection
* Log collection
* Event collection
* Deployment analysis
* Service analysis
* Endpoint analysis

### Root Cause Analysis

* Rule-based failure detection
* AI-assisted investigation
* Confidence scoring
* Remediation generation
* Prevention recommendations

### Incident Management

* Investigation history
* Incident persistence
* Historical lookup APIs

### User Interfaces

* FastAPI REST API
* Swagger Documentation
* Streamlit Dashboard

---

## API Endpoints

### Health Check

GET /health

### Run Investigation

POST /investigate

### Investigation History

GET /history

### Investigation Details

GET /history/{id}

---

## Project Structure

```text
project-1-ai-kubernetes-troubleshooting-agent

app/
 ├── agents/
 ├── api/
 ├── collectors/
 ├── database/
 ├── graph/
 ├── services/

streamlit/

kubernetes/
 ├── crashloopbackoff/
 ├── imagepullbackoff/
 ├── oomkilled/
 ├── pendingpod/
 ├── dns-failure/
 ├── service-mismatch/
 ├── readiness-failure/
 └── rollout-failure/

docker/
docs/
scripts/
```

---

## Running Locally

### Clone Repository

```bash
git clone <repository-url>
cd project-1-ai-kubernetes-troubleshooting-agent
```

### Install Dependencies

```bash
pip install -r requirements/base.txt
```

### Configure Environment

```bash
OPENAI_API_KEY=your_key_here
```

### Start FastAPI

```bash
uvicorn app.main_api:app --reload
```

Swagger UI:

```text
http://localhost:8000/docs
```

### Start Streamlit

```bash
streamlit run streamlit/app.py
```

Dashboard:

```text
http://localhost:8501
```

---

## Screenshots

### FastAPI Swagger UI

![Swagger](docs/swagger.png)

### Investigation Dashboard

![Dashboard](docs/dashboard.png)

### Incident History

![History](docs/history.png)

---

## Example Investigation Output

```json
{
  "root_cause": "Missing DATABASE_URL environment variable",
  "confidence": 95,
  "recommendation": "Provide DATABASE_URL via Secret or ConfigMap",
  "prevention": "Validate required configuration during deployment"
}
```

---

## Future Enhancements

* Prometheus integration
* Grafana integration
* Slack alerts
* Multi-cluster support
* RAG-powered knowledge base
* Automated remediation workflows
* Kubernetes admission policy validation

---