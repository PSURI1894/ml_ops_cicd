FROM python:3.11-slim

WORKDIR /app

# Install system dependencies (minimal)
RUN pip install --no-cache-dir --upgrade pip

# Copy requirements and install
COPY app/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

EXPOSE 8000

# Use PORT env if provided (e.g. by Vercel), default to 8000
CMD sh -c "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"
