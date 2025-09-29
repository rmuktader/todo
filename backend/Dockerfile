FROM python:3.13-slim

WORKDIR /app

# The gcc compiler might be needed for future Python packages that need to be compiled.
# libpq-dev is needed for psycopg2. But I'm using asyncpg. So, I might remove it in the future.
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire backend directory
COPY . .

EXPOSE 8000

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]