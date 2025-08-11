FROM python:3.11-slim

WORKDIR /app

# Install system dependencies if needed (uncomment if you use psycopg2-binary or similar)
# RUN apt-get update && apt-get install -y build-essential libpq-dev gcc

# Copy requirements and install dependencies early for better build caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all app files
COPY . .

EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
