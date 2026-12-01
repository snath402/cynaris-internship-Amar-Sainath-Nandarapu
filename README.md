
# AI/ML Internship Project 

## Overview

This repository documents my hands-on journey into AI/ML Engineering and MLOps.

The objective is to build, run, experiment with, and deploy machine learning applications using open-source tools.

## Tech Stack

- Python 3.14
- FastAPI
- Uvicorn
- MLflow
- Scikit-learn
- Git & GitHub
- Docker (planned)

## Project Structure

```text
ai-ml-internship/
│
├── .venv/
├── screenshots/
├── app.py
├── README.md
└── .gitignore
```

## Local Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd ai-ml-internship
```

### 2. Create virtual environment

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install mlflow fastapi "uvicorn[standard]" scikit-learn
```

## Running the Applications

### FastAPI

```bash
uvicorn app:app --reload
```

Application: http://127.0.0.1:8000

API Documentation: http://127.0.0.1:8000/docs

### MLflow

Open another terminal:

```bash
mlflow ui --host 127.0.0.1 --port 5000
```

Dashboard: http://127.0.0.1:5000

## Current Progress

- [x] Project workspace created
- [x] Python virtual environment configured
- [x] Dependencies installed
- [x] FastAPI application created and tested
- [x] MLflow dashboard launched
- [x] Application screenshots captured
- [ ] Docker configuration
- [ ] First ML experiment
- [ ] MLflow experiment tracking
- [ ] Model deployment through FastAPI

## Learning Objectives

1. Understand ML experiment tracking.
2. Build REST APIs for machine learning models.
3. Train and evaluate ML models.
4. Understand model deployment.
5. Learn Docker and MLOps workflows.

---

**Author:** Amar Sainath Nandarapu

*Learning by building. Growing through experimentation.*
