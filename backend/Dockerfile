FROM ghcr.io/astral-sh/uv:python3.14-alpine

WORKDIR /app
COPY src /app/src
COPY .python-version /app/
COPY *.* /app/

RUN uv sync

EXPOSE 5000
ENTRYPOINT ["uv", "run", "python", "main.py"]