# Use a slim Python 3.12 base image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install system dependencies (iverilog is required by pyverilog)
RUN apt-get update && apt-get install -y iverilog && rm -rf /var/lib/apt/lists/*

# Copy the requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY . .

# Set environment variable to indicate we are running in a containerized environment
ENV DOCKER_ENV=1

# Expose port 10000 for Render/Railway
EXPOSE 10000

# Start the Flask application via Gunicorn
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:10000", "webapp:app"]
