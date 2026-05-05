# Secret Shape Project

A simple web application that generates data for Data Engineering classes.

By accumulating this data for 2 minutes, it's possible to discover the secret shape.

## Installation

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

The application will be available at:

```bash
http://127.0.0.1:8765
```

### 2. Run client

```bash
uv add matplotlib requests
uv run test.py
```

## Running with Docker

### 1. Build the Docker image

```bash
docker build -t secret-shape-project .
```

### 2. Run the container

```bash
docker run -d \
  --name secret-shape-container \
  -p 8765:8765 \
  secret-shape-project
```

The application will be available at:

```bash
http://localhost:8765
```

### 3. View running containers

```bash
docker ps
```

### 4. View all containers

```bash
docker ps -a
```

### 5. Stop the container

```bash
docker stop secret-shape-container
```

### 6. Start the container again

```bash
docker start secret-shape-container
```

### 7. Restart the container

```bash
docker restart secret-shape-container
```

### 8. View container logs

```bash
docker logs -f secret-shape-container
```

### 9. Delete the container

```bash
docker rm secret-shape-container
```

If the container is still running, stop it first:

```bash
docker stop secret-shape-container
docker rm secret-shape-container
```

### 10. Delete the Docker image

```bash
docker rmi secret-shape-project
```

