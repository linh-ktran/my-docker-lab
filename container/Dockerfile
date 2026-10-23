# Test web app that returns the name of the host/pod/container servicing req
FROM python:3.12-alpine

LABEL org.opencontainers.image.title="Hello Docker Learners!" \
      org.opencontainers.image.description="Web server showing host that responded"

# Create directory in container image for app code
RUN mkdir -p /usr/src/app

# Copy app code (.) to /usr/src/app in container image
COPY . /usr/src/app

# Set working directory context
WORKDIR /usr/src/app

# Install dependencies from requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Command for container to execute
ENTRYPOINT [ "python", "app.py" ]