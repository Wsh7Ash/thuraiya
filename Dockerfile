FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    gdal-bin libgdal-dev g++ wget curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY pyproject.toml requirements.txt README.md ./
RUN pip install --upgrade pip && pip install -e .[dev]

COPY src/ ./src/
COPY configs/ ./configs/
COPY scripts/ ./scripts/

RUN mkdir -p /app/data/raw /app/data/processed /app/outputs

EXPOSE 8000 8888

CMD ["bash"]
