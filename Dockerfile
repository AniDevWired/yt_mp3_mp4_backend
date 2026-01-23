# Use official Python image
FROM python:3.12-slim

# Set workdir
WORKDIR /app

# Copy requirements first for caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Install ffmpeg for yt-dlp
RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*

# Copy the rest of the app
COPY . .

# Expose port
EXPOSE 8000

# Start uvicorn with your app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
