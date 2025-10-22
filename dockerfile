# Base Python image
FROM python:3.11-slim

# Correct ENV format
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set work directory
WORKDIR /app

# Install system dependencies (for MariaDB/MySQL)
RUN apt-get update && apt-get install -y \
    libmariadb-dev-compat \
    libmariadb-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy all project files
COPY . /app/

# Expose port 8000
EXPOSE 8000

# Run Django development server instead of gunicorn
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
