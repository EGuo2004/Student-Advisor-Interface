FROM ghcr.io/astral-sh/uv:python3.14-alpine

WORKDIR /app
COPY .python-version /app/
COPY *.* /app/

RUN apk add --no-cache --virtual .build-deps gcc musl-dev postgresql-dev \
    && apk add --no-cache libpq \
    && uv sync \
    && apk del .build-deps

COPY api /app/api

EXPOSE 5000
ENTRYPOINT ["uv", "run", "python", "main.py"]