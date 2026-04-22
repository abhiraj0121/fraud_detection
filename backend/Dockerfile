# -----------------------------------
# Base Image
# -----------------------------------
FROM python:3.11-slim

# -----------------------------------
# Environment Settings
# -----------------------------------
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# -----------------------------------
# Work Directory
# -----------------------------------
WORKDIR /app

# -----------------------------------
# System Dependencies
# -----------------------------------
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# -----------------------------------
# Python Dependencies
# -----------------------------------
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# -----------------------------------
# Copy Application
# -----------------------------------
COPY . .

# -----------------------------------
# Expose API Port
# -----------------------------------
EXPOSE 8000

# -----------------------------------
# Default Command (FastAPI)
# worker overrides command in compose
# -----------------------------------
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]