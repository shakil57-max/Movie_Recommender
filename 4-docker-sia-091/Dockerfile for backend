# Use official Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file (from root context)
COPY backend/requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend code
COPY backend/ .

# Copy ML model and data (from root context) connect back with ml
COPY ml/model.pkl /ml/model.pkl
COPY ml/movies.pkl /ml/movies.pkl
COPY ml/data /ml/data

# Expose the port
EXPOSE 5000

# Run the application
CMD ["python", "app.py"]
