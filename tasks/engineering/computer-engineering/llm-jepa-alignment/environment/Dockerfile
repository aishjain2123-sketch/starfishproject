FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
    numpy==1.26.4 \
    pandas==2.2.2 \
    scipy==1.12.0 \
    scikit-learn==1.5.0 \
    torch==2.2.2 --extra-index-url https://download.pytorch.org/whl/cpu \
    pytest==8.2.2

WORKDIR /app
COPY data/ /app/data/
RUN mkdir -p /app/output
