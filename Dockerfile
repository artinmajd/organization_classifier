# 1. Start from a Python base image
FROM python:3.11-slim

# 2. Set a working directory inside the container
WORKDIR /app

# 3. Install system dependencies needed for building Python packages
RUN apt-get update && apt-get install -y \
    gcc \
    build-essential \
    libffi-dev \
    libjpeg-dev \
    zlib1g-dev \
 && rm -rf /var/lib/apt/lists/*

# 4. Copy only requirements first (to use Docker caching smartly)
COPY requirements.txt .

# 5. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy the rest of the project files into the container
COPY . .

# 7. Set default command
CMD ["python", "main.py"]
