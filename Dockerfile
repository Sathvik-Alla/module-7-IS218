# Use a lightweight official Python image
FROM python:3.12-slim-bullseye

# Prevent Python from creating .pyc files
ENV PYTHONDONTWRITEBYTECODE=1

# Display Python output immediately
ENV PYTHONUNBUFFERED=1

# Set the working directory
WORKDIR /app

# Copy dependency file first for Docker layer caching
COPY requirements.txt ./

# Install application dependencies
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Create a non-root user and application directories
RUN useradd --create-home --shell /bin/bash myuser \
    && mkdir -p /app/logs /app/qr_codes \
    && chown -R myuser:myuser /app

# Copy the project files into the container
COPY --chown=myuser:myuser . .

# Run the application as a non-root user
USER myuser

# Run the QR Code Generator
ENTRYPOINT ["python", "main.py"]

# Default URL; this can be overridden with docker run
CMD ["--url", "https://www.njit.edu"]