# Docker Setup

## Prerequisites

* Install Windows Subsystem for Linux (WSL) 2: https://learn.microsoft.com/en-us/windows/wsl/install
* Install Docker Desktop: https://www.docker.com/products/docker-desktop

## Architecture

This project uses Docker Compose, which allows running multiple containers through a single command (`docker compose`). The architecture consists of the following containers:

* **PostgreSQL**: The database container that stores all the data for the application. This uses a ready-made PostgreSQL image from Docker Hub.
* **Backend**: The backend container that runs the Python application server and handles API requests.
* **Frontend**: The frontend container that serves a Vite-based React application to the users.

### Control

`docker compose up` - Starts all the containers defined in the `docker-compose.yml` file. 

You can add `-d` (`docker compose up -d`) to run the containers in detached mode, which means they will run in the background even after you close the terminal.

You can add `--build` (`docker compose up --build`) to rebuild the images before starting the containers.

Both flags can be combined.

### Backend Container

The backend container runs the Python application server and handles API requests. The backend's Dockerfile is derived from the `uv` Python image. It uses a multi-stage build, which means that just changing the application code will not require reinstalling all dependencies from pypi. However, modifying dependencies (or editing `pyproject.toml`) will require a full rebuild of the image, which can take a significant amount of time depending on internet speed.

### Frontend Container

The frontend container serves a Vite-based React application to the users. The frontend's Dockerfile is derived from the `node` image. Similar to the backend container, it uses a multi-stage build, but tracks `package.json` and `package-lock.json` for dependency changes.