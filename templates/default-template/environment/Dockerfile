FROM python:3.13-slim

RUN pip install --no-cache-dir \
    numpy==2.2.5 \
    scipy==1.15.3 \
    pandas==2.2.3 \
    pytest==8.4.1

WORKDIR /app
COPY data/ /app/data/
RUN mkdir -p /app/output
