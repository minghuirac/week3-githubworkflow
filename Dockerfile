# FROM <base-image>:<version>
FROM python:3.12-slim

WORKDIR /app

# Copy dependency files first to leverage Docker layer caching
# COPY <dependency-file> ./
COPY requirements.txt .
# RUN <install-dependencies-command>
RUN pip install --no-cache-dir -r requirements.txt

# Create a non-root usr
RUN useradd --create-home appuser

# Copy source code
COPY . .

USER appuser

# Run the application
CMD ["python", "main.py"]
