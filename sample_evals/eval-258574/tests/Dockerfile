# syntax=docker/dockerfile:1.4
FROM python:3.13-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        gcc \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.13.4 /uv /uvx /bin/

# Harbor uploads declared artifacts to the same absolute paths in this image.
RUN mkdir -p /workspace /logs/verifier /logs/artifacts /var/lib/multistep

COPY . /tests/

RUN cd /tests && uv pip install --system --no-cache -r requirements.txt
