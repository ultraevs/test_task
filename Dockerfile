FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the whole repository into the container so the `app` package
# is available as `/app/app` and imports like `from app.db` work.
COPY . .

ENV PYTHONPATH=/app

# Start uvicorn pointing at the package module
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
