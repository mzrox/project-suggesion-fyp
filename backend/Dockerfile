FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Upgrade pip
RUN pip install --upgrade pip setuptools wheel

# Copy requirements first for better caching
# This layer will be cached unless requirements.txt changes
COPY requirements.txt .

# Install Python dependencies
# Using BuildKit cache mount for faster rebuilds (requires DOCKER_BUILDKIT=1)
# If BuildKit is not available, this will still work but won't cache pip downloads
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install -r requirements.txt

# Copy application code
# This layer will be rebuilt only when app code changes
COPY app/ ./app/

# Expose port
EXPOSE 8002

# Run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8002"]

