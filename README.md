# Secret Shape Project

A simple web application that generates data for Data Engineering classes.

By accumulating this data for 2 minutes, it's possible to discover the secret shape.

## Instalation

### 1. Clone the repository

```bash
git clone <url-do-repositorio>
cd pge-ia-gen
```

### 2. Install the dependencies with uv

```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv sync
```

## How to use

### 1. Run server

```bash
uv run uvicorn main:app --reload
```

### 2. Run client

```bash
uv add matplotlib requests
uv run test.py
```