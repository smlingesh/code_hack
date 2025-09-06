# Multi-stage Dockerfile for Modern E-commerce Application

# Stage 1: Build stage
FROM python:3.11-slim as builder

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Create and set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: Production stage
FROM python:3.11-slim as production

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/app/.local/bin:$PATH"

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# Create non-root user
RUN groupadd -r appuser && useradd -r -g appuser appuser

# Set working directory
WORKDIR /app

# Copy Python dependencies from builder stage
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy application code
COPY modern/ ./modern/
COPY legacy/ ./legacy/
COPY tools/ ./tools/

# Create necessary directories
RUN mkdir -p /app/logs /app/reports /app/docs

# Set ownership
RUN chown -R appuser:appuser /app

# Switch to non-root user
USER appuser

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Default command
CMD ["uvicorn", "modern.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]

# Stage 3: Development stage
FROM production as development

# Switch back to root for development tools
USER root

# Install development dependencies
RUN apt-get update && apt-get install -y \
    git \
    vim \
    && rm -rf /var/lib/apt/lists/*

# Install development Python packages
RUN pip install --no-cache-dir \
    pytest \
    pytest-cov \
    black \
    isort \
    flake8 \
    pylint \
    bandit \
    safety

# Switch back to appuser
USER appuser

# Override command for development
CMD ["uvicorn", "modern.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# Stage 4: Testing stage
FROM development as testing

# Install additional testing dependencies
RUN pip install --no-cache-dir \
    pytest-xdist \
    pytest-mock \
    httpx \
    factory-boy \
    freezegun

# Copy test files
COPY tests/ ./tests/

# Override command for testing
CMD ["pytest", "tests/", "-v", "--cov=modern", "--cov-report=xml", "--cov-report=html"]

# Stage 5: Security scanning stage
FROM production as security

# Switch to root for security tools
USER root

# Install security scanning tools
RUN apt-get update && apt-get install -y \
    wget \
    && wget -qO- https://github.com/aquasecurity/trivy/releases/download/v0.45.0/trivy_0.45.0_Linux-64bit.tar.gz | tar -xz -C /usr/local/bin/ \
    && rm -rf /var/lib/apt/lists/*

# Install Python security tools
RUN pip install --no-cache-dir \
    bandit \
    safety \
    semgrep

# Copy security scanning scripts
COPY ci-cd/security-scan.sh /usr/local/bin/security-scan.sh
RUN chmod +x /usr/local/bin/security-scan.sh

# Switch back to appuser
USER appuser

# Override command for security scanning
CMD ["/usr/local/bin/security-scan.sh"]

# Stage 6: Performance testing stage
FROM production as performance

# Switch to root for performance tools
USER root

# Install performance testing tools
RUN apt-get update && apt-get install -y \
    apache2-utils \
    && rm -rf /var/lib/apt/lists/*

# Install Python performance tools
RUN pip install --no-cache-dir \
    locust \
    memory-profiler \
    line-profiler

# Copy performance testing scripts
COPY ci-cd/performance-test.sh /usr/local/bin/performance-test.sh
RUN chmod +x /usr/local/bin/performance-test.sh

# Switch back to appuser
USER appuser

# Override command for performance testing
CMD ["/usr/local/bin/performance-test.sh"]
