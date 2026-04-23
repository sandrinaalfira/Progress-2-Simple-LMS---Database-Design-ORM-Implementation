FROM python:3.11-slim

# Install dependencies sistem untuk PostgreSQL
RUN apt-get update && apt-get install -y libpq-dev gcc

WORKDIR /app

# Copy requirements dan install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy seluruh isi folder code ke /app
COPY ./code /app

EXPOSE 8000