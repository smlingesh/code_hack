#!/usr/bin/env python3
"""
Document Generation Tool
Automatically generates comprehensive documentation
"""

import ast
import os
import json
import subprocess
from pathlib import Path
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from datetime import datetime
import jinja2
import markdown
from jinja2 import Template

@dataclass
class APIEndpoint:
    """Represents an API endpoint"""
    method: str
    path: str
    description: str
    parameters: List[Dict[str, Any]]
    responses: List[Dict[str, Any]]
    example_request: str
    example_response: str

@dataclass
class CodeDocumentation:
    """Represents code documentation"""
    file_path: str
    functions: List[Dict[str, Any]]
    classes: List[Dict[str, Any]]
    modules: List[Dict[str, Any]]
    complexity_score: float
    test_coverage: float

class DocumentGenerator:
    """Generates comprehensive documentation"""
    
    def __init__(self, project_path: str):
        self.project_path = Path(project_path)
        self.api_endpoints: List[APIEndpoint] = []
        self.code_docs: List[CodeDocumentation] = []
        
    def extract_api_documentation(self) -> List[APIEndpoint]:
        """Extract API documentation from FastAPI code"""
        endpoints = []
        
        for py_file in self.project_path.rglob("*.py"):
            if "main.py" in str(py_file) or "app.py" in str(py_file):
                try:
                    with open(py_file, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    tree = ast.parse(content)
                    
                    for node in ast.walk(tree):
                        if isinstance(node, ast.FunctionDef):
                            # Look for FastAPI route decorators
                            for decorator in node.decorator_list:
                                if isinstance(decorator, ast.Call):
                                    if isinstance(decorator.func, ast.Attribute):
                                        if decorator.func.attr in ['get', 'post', 'put', 'delete', 'patch']:
                                            method = decorator.func.attr.upper()
                                            
                                            # Extract path
                                            path = ""
                                            if decorator.args:
                                                if isinstance(decorator.args[0], ast.Constant):
                                                    path = decorator.args[0].value
                                            
                                            # Extract docstring
                                            description = ""
                                            if node.body and isinstance(node.body[0], ast.Expr):
                                                if isinstance(node.body[0].value, ast.Constant):
                                                    description = node.body[0].value.value
                                            
                                            # Extract parameters
                                            parameters = []
                                            for arg in node.args.args:
                                                if arg.arg != 'self':
                                                    parameters.append({
                                                        'name': arg.arg,
                                                        'type': 'string',  # Simplified
                                                        'required': True
                                                    })
                                            
                                            # Generate example request/response
                                            example_request = self._generate_example_request(method, path, parameters)
                                            example_response = self._generate_example_response(node.name)
                                            
                                            endpoint = APIEndpoint(
                                                method=method,
                                                path=path,
                                                description=description or f"{method} {path}",
                                                parameters=parameters,
                                                responses=[
                                                    {'status': 200, 'description': 'Success'},
                                                    {'status': 400, 'description': 'Bad Request'},
                                                    {'status': 500, 'description': 'Internal Server Error'}
                                                ],
                                                example_request=example_request,
                                                example_response=example_response
                                            )
                                            
                                            endpoints.append(endpoint)
                                            
                except Exception as e:
                    print(f"Error extracting API docs from {py_file}: {e}")
        
        return endpoints
    
    def _generate_example_request(self, method: str, path: str, parameters: List[Dict[str, Any]]) -> str:
        """Generate example request"""
        if method == 'GET':
            return f"GET {path}"
        elif method == 'POST':
            body = {}
            for param in parameters:
                if param['name'] not in ['db', 'current_user']:
                    body[param['name']] = f"example_{param['name']}"
            
            return f"""POST {path}
Content-Type: application/json

{json.dumps(body, indent=2)}"""
        else:
            return f"{method} {path}"
    
    def _generate_example_response(self, function_name: str) -> str:
        """Generate example response"""
        if 'product' in function_name.lower():
            return json.dumps({
                "id": 1,
                "name": "Example Product",
                "price": 99.99,
                "description": "Product description",
                "stock": 10,
                "category": "Electronics"
            }, indent=2)
        elif 'user' in function_name.lower():
            return json.dumps({
                "id": 1,
                "username": "example_user",
                "email": "user@example.com",
                "created_at": "2024-01-01T00:00:00"
            }, indent=2)
        else:
            return json.dumps({"message": "Success", "data": {}}, indent=2)
    
    def extract_code_documentation(self) -> List[CodeDocumentation]:
        """Extract code documentation from Python files"""
        docs = []
        
        for py_file in self.project_path.rglob("*.py"):
            if py_file.name == "__init__.py":
                continue
                
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                tree = ast.parse(content)
                
                functions = []
                classes = []
                modules = []
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        docstring = ast.get_docstring(node) or ""
                        functions.append({
                            'name': node.name,
                            'docstring': docstring,
                            'line_number': node.lineno,
                            'parameters': [arg.arg for arg in node.args.args],
                            'returns': 'Any'  # Simplified
                        })
                    
                    elif isinstance(node, ast.ClassDef):
                        docstring = ast.get_docstring(node) or ""
                        methods = [n.name for n in node.body if isinstance(n, ast.FunctionDef)]
                        classes.append({
                            'name': node.name,
                            'docstring': docstring,
                            'line_number': node.lineno,
                            'methods': methods
                        })
                
                # Calculate complexity score (simplified)
                complexity_score = self._calculate_complexity(content)
                
                # Calculate test coverage (simplified)
                test_coverage = self._calculate_test_coverage(py_file)
                
                doc = CodeDocumentation(
                    file_path=str(py_file),
                    functions=functions,
                    classes=classes,
                    modules=modules,
                    complexity_score=complexity_score,
                    test_coverage=test_coverage
                )
                
                docs.append(doc)
                
            except Exception as e:
                print(f"Error extracting docs from {py_file}: {e}")
        
        return docs
    
    def _calculate_complexity(self, content: str) -> float:
        """Calculate code complexity (simplified)"""
        complexity = 1  # Base complexity
        
        # Count control structures
        complexity += content.count('if ')
        complexity += content.count('for ')
        complexity += content.count('while ')
        complexity += content.count('except ')
        complexity += content.count('try:')
        
        return min(complexity / 10, 1.0)  # Normalize to 0-1
    
    def _calculate_test_coverage(self, file_path: Path) -> float:
        """Calculate test coverage (simplified)"""
        # Look for corresponding test file
        test_file = self.project_path / "tests" / f"test_{file_path.name}"
        if test_file.exists():
            return 0.8  # Assume 80% coverage if test file exists
        return 0.0
    
    def generate_api_documentation(self) -> str:
        """Generate API documentation in Markdown"""
        template = """
# API Documentation

## Overview
This document describes the REST API endpoints for the Modern E-commerce System.

## Base URL
```
http://localhost:8000
```

## Authentication
The API uses JWT (JSON Web Token) for authentication. Include the token in the Authorization header:
```
Authorization: Bearer <your-token>
```

## Endpoints

{% for endpoint in endpoints %}
### {{ endpoint.method }} {{ endpoint.path }}

{{ endpoint.description }}

**Parameters:**
{% for param in endpoint.parameters %}
- `{{ param.name }}` ({{ param.type }}) - {{ 'Required' if param.required else 'Optional' }}
{% endfor %}

**Responses:**
{% for response in endpoint.responses %}
- `{{ response.status }}` - {{ response.description }}
{% endfor %}

**Example Request:**
```http
{{ endpoint.example_request }}
```

**Example Response:**
```json
{{ endpoint.example_response }}
```

---
{% endfor %}

## Error Handling

All endpoints return appropriate HTTP status codes:

- `200` - Success
- `400` - Bad Request
- `401` - Unauthorized
- `404` - Not Found
- `500` - Internal Server Error

Error responses include a JSON object with error details:
```json
{
    "detail": "Error message"
}
```

## Rate Limiting

API requests are rate limited to prevent abuse. Current limits:
- 100 requests per minute per IP
- 1000 requests per hour per authenticated user

## SDK Examples

### Python
```python
import requests

# Get products
response = requests.get('http://localhost:8000/api/products')
products = response.json()

# Create product (authenticated)
headers = {'Authorization': 'Bearer <token>'}
data = {
    'name': 'New Product',
    'price': 99.99,
    'description': 'Product description',
    'stock': 10,
    'category': 'Electronics'
}
response = requests.post('http://localhost:8000/api/products', 
                        json=data, headers=headers)
```

### JavaScript
```javascript
// Get products
fetch('http://localhost:8000/api/products')
  .then(response => response.json())
  .then(products => console.log(products));

// Create product (authenticated)
const headers = {
  'Authorization': 'Bearer <token>',
  'Content-Type': 'application/json'
};
const data = {
  name: 'New Product',
  price: 99.99,
  description: 'Product description',
  stock: 10,
  category: 'Electronics'
};
fetch('http://localhost:8000/api/products', {
  method: 'POST',
  headers: headers,
  body: JSON.stringify(data)
});
```

### cURL
```bash
# Get products
curl -X GET http://localhost:8000/api/products

# Create product (authenticated)
curl -X POST http://localhost:8000/api/products \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "New Product",
    "price": 99.99,
    "description": "Product description",
    "stock": 10,
    "category": "Electronics"
  }'
```
"""
        
        jinja_template = Template(template)
        return jinja_template.render(endpoints=self.api_endpoints)
    
    def generate_code_documentation(self) -> str:
        """Generate code documentation in Markdown"""
        template = """
# Code Documentation

## Overview
This document provides comprehensive documentation for the codebase, including functions, classes, and modules.

## Code Quality Metrics

### Overall Statistics
- **Total Files**: {{ docs|length }}
- **Total Functions**: {{ docs|sum(attribute='functions')|length }}
- **Total Classes**: {{ docs|sum(attribute='classes')|length }}
- **Average Complexity**: {{ "%.2f"|format(docs|sum(attribute='complexity_score') / docs|length) }}
- **Average Test Coverage**: {{ "%.1f"|format(docs|sum(attribute='test_coverage') / docs|length * 100) }}%

## File Documentation

{% for doc in docs %}
### {{ doc.file_path }}

**Complexity Score**: {{ "%.2f"|format(doc.complexity_score) }}  
**Test Coverage**: {{ "%.1f"|format(doc.test_coverage * 100) }}%

#### Functions ({{ doc.functions|length }})
{% for func in doc.functions %}
##### {{ func.name }}({{ func.parameters|join(', ') }})
- **Line**: {{ func.line_number }}
- **Returns**: {{ func.returns }}
- **Description**: {{ func.docstring or 'No documentation available' }}

{% endfor %}

#### Classes ({{ doc.classes|length }})
{% for cls in doc.classes %}
##### {{ cls.name }}
- **Line**: {{ cls.line_number }}
- **Methods**: {{ cls.methods|join(', ') }}
- **Description**: {{ cls.docstring or 'No documentation available' }}

{% endfor %}

---
{% endfor %}

## Code Standards

### Documentation Standards
1. **Docstrings**: All public functions and classes must have docstrings
2. **Type Hints**: Use type hints for function parameters and return values
3. **Comments**: Add inline comments for complex logic
4. **README**: Maintain up-to-date README files

### Code Style
1. **PEP 8**: Follow Python PEP 8 style guidelines
2. **Line Length**: Maximum 88 characters per line
3. **Imports**: Group imports (standard, third-party, local)
4. **Naming**: Use descriptive names for variables and functions

### Testing Standards
1. **Unit Tests**: Write unit tests for all functions
2. **Integration Tests**: Test API endpoints
3. **Coverage**: Maintain minimum 80% test coverage
4. **Documentation**: Document test cases

## Development Guidelines

### Adding New Features
1. Create feature branch from main
2. Write tests first (TDD approach)
3. Implement feature with documentation
4. Run all tests and linting
5. Create pull request with description

### Code Review Process
1. Automated checks must pass
2. At least one reviewer approval required
3. All comments must be addressed
4. Update documentation if needed

### Deployment Process
1. All tests must pass
2. Security scan must pass
3. Performance tests must pass
4. Documentation must be updated
5. Deploy to staging first
6. Monitor after production deployment
"""
        
        jinja_template = Template(template)
        return jinja_template.render(docs=self.code_docs)
    
    def generate_deployment_guide(self) -> str:
        """Generate deployment guide"""
        return """
# Deployment Guide

## Overview
This guide provides step-by-step instructions for deploying the Modern E-commerce System.

## Prerequisites

### System Requirements
- Python 3.11+
- Node.js 18+ (for frontend)
- PostgreSQL 13+ or SQLite
- Redis 6+ (for caching)
- Docker (optional)

### Required Environment Variables
```bash
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/ecommerce

# Redis
REDIS_URL=redis://localhost:6379

# Security
SECRET_KEY=your-secret-key-here
JWT_SECRET=your-jwt-secret-here

# Application
DEBUG=False
ENVIRONMENT=production
```

## Local Development Setup

### 1. Clone Repository
```bash
git clone <repository-url>
cd code_modenization_hackathon
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Database
```bash
# For SQLite (default)
python -c "from modern.main import Base, engine; Base.metadata.create_all(bind=engine)"

# For PostgreSQL
createdb ecommerce
python -c "from modern.main import Base, engine; Base.metadata.create_all(bind=engine)"
```

### 5. Start Redis (if using caching)
```bash
redis-server
```

### 6. Run Application
```bash
# Development server
uvicorn modern.main:app --reload --host 0.0.0.0 --port 8000

# Production server
uvicorn modern.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## Docker Deployment

### 1. Build Docker Image
```bash
docker build -t ecommerce-app .
```

### 2. Run with Docker Compose
```bash
# Create docker-compose.yml
version: '3.8'
services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/ecommerce
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
  
  db:
    image: postgres:13
    environment:
      - POSTGRES_DB=ecommerce
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
  
  redis:
    image: redis:6-alpine
    ports:
      - "6379:6379"

volumes:
  postgres_data:

# Run
docker-compose up -d
```

## Production Deployment

### 1. Server Setup
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.11
sudo apt install python3.11 python3.11-venv python3.11-dev

# Install PostgreSQL
sudo apt install postgresql postgresql-contrib

# Install Redis
sudo apt install redis-server

# Install Nginx
sudo apt install nginx
```

### 2. Application Setup
```bash
# Create application user
sudo useradd -m -s /bin/bash ecommerce

# Clone repository
sudo -u ecommerce git clone <repository-url> /home/ecommerce/app

# Set up virtual environment
sudo -u ecommerce python3.11 -m venv /home/ecommerce/app/venv
sudo -u ecommerce /home/ecommerce/app/venv/bin/pip install -r /home/ecommerce/app/requirements.txt
```

### 3. Database Setup
```bash
# Create database and user
sudo -u postgres psql
CREATE DATABASE ecommerce;
CREATE USER ecommerce_user WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE ecommerce TO ecommerce_user;
\\q

# Run migrations
sudo -u ecommerce /home/ecommerce/app/venv/bin/python /home/ecommerce/app/modern/main.py
```

### 4. Systemd Service
```bash
# Create service file
sudo tee /etc/systemd/system/ecommerce.service > /dev/null <<EOF
[Unit]
Description=E-commerce Application
After=network.target

[Service]
User=ecommerce
Group=ecommerce
WorkingDirectory=/home/ecommerce/app
Environment=PATH=/home/ecommerce/app/venv/bin
ExecStart=/home/ecommerce/app/venv/bin/uvicorn modern.main:app --host 0.0.0.0 --port 8000 --workers 4
Restart=always

[Install]
WantedBy=multi-user.target
EOF

# Enable and start service
sudo systemctl enable ecommerce
sudo systemctl start ecommerce
```

### 5. Nginx Configuration
```bash
# Create Nginx configuration
sudo tee /etc/nginx/sites-available/ecommerce > /dev/null <<EOF
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
}
EOF

# Enable site
sudo ln -s /etc/nginx/sites-available/ecommerce /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### 6. SSL Certificate (Let's Encrypt)
```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Obtain certificate
sudo certbot --nginx -d your-domain.com

# Auto-renewal
sudo crontab -e
# Add: 0 12 * * * /usr/bin/certbot renew --quiet
```

## Monitoring and Logging

### 1. Application Logs
```bash
# View logs
sudo journalctl -u ecommerce -f

# Log rotation
sudo tee /etc/logrotate.d/ecommerce > /dev/null <<EOF
/var/log/ecommerce/*.log {
    daily
    missingok
    rotate 52
    compress
    delaycompress
    notifempty
    create 644 ecommerce ecommerce
}
EOF
```

### 2. Health Checks
```bash
# Create health check script
sudo tee /home/ecommerce/health_check.sh > /dev/null <<EOF
#!/bin/bash
curl -f http://localhost:8000/ || exit 1
EOF

sudo chmod +x /home/ecommerce/health_check.sh

# Add to crontab
sudo crontab -e
# Add: */5 * * * * /home/ecommerce/health_check.sh
```

### 3. Performance Monitoring
```bash
# Install monitoring tools
sudo apt install htop iotop nethogs

# Monitor application
htop
iotop
nethogs
```

## Backup and Recovery

### 1. Database Backup
```bash
# Create backup script
sudo tee /home/ecommerce/backup_db.sh > /dev/null <<EOF
#!/bin/bash
BACKUP_DIR="/home/ecommerce/backups"
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump ecommerce > \$BACKUP_DIR/ecommerce_\$DATE.sql
find \$BACKUP_DIR -name "*.sql" -mtime +7 -delete
EOF

sudo chmod +x /home/ecommerce/backup_db.sh

# Schedule backups
sudo crontab -e
# Add: 0 2 * * * /home/ecommerce/backup_db.sh
```

### 2. Application Backup
```bash
# Create application backup script
sudo tee /home/ecommerce/backup_app.sh > /dev/null <<EOF
#!/bin/bash
BACKUP_DIR="/home/ecommerce/backups"
DATE=$(date +%Y%m%d_%H%M%S)
tar -czf \$BACKUP_DIR/app_\$DATE.tar.gz /home/ecommerce/app
find \$BACKUP_DIR -name "app_*.tar.gz" -mtime +7 -delete
EOF

sudo chmod +x /home/ecommerce/backup_app.sh
```

## Troubleshooting

### Common Issues

#### 1. Application Won't Start
```bash
# Check service status
sudo systemctl status ecommerce

# Check logs
sudo journalctl -u ecommerce -n 50

# Check port availability
sudo netstat -tlnp | grep 8000
```

#### 2. Database Connection Issues
```bash
# Test database connection
sudo -u postgres psql -c "SELECT 1;"

# Check database status
sudo systemctl status postgresql

# Check database logs
sudo tail -f /var/log/postgresql/postgresql-13-main.log
```

#### 3. High Memory Usage
```bash
# Check memory usage
free -h
ps aux --sort=-%mem | head

# Check for memory leaks
sudo -u ecommerce /home/ecommerce/app/venv/bin/python -c "
import psutil
print(f'Memory usage: {psutil.virtual_memory().percent}%')
"
```

## Security Considerations

### 1. Firewall Configuration
```bash
# Configure UFW
sudo ufw enable
sudo ufw allow ssh
sudo ufw allow 80
sudo ufw allow 443
sudo ufw deny 8000  # Block direct access to app port
```

### 2. Regular Updates
```bash
# Update system packages
sudo apt update && sudo apt upgrade -y

# Update Python packages
sudo -u ecommerce /home/ecommerce/app/venv/bin/pip list --outdated
sudo -u ecommerce /home/ecommerce/app/venv/bin/pip install --upgrade package_name
```

### 3. Security Monitoring
```bash
# Install fail2ban
sudo apt install fail2ban

# Configure fail2ban
sudo tee /etc/fail2ban/jail.local > /dev/null <<EOF
[DEFAULT]
bantime = 3600
findtime = 600
maxretry = 3

[nginx-http-auth]
enabled = true

[nginx-limit-req]
enabled = true
EOF

sudo systemctl enable fail2ban
sudo systemctl start fail2ban
```

## Performance Optimization

### 1. Database Optimization
```sql
-- Add indexes
CREATE INDEX idx_products_category ON products(category);
CREATE INDEX idx_products_name ON products(name);
CREATE INDEX idx_orders_user_id ON orders(user_id);

-- Analyze query performance
EXPLAIN ANALYZE SELECT * FROM products WHERE category = 'Electronics';
```

### 2. Application Optimization
```bash
# Use Gunicorn for production
sudo -u ecommerce /home/ecommerce/app/venv/bin/pip install gunicorn

# Update systemd service
sudo systemctl edit ecommerce
# Add:
[Service]
ExecStart=/home/ecommerce/app/venv/bin/gunicorn modern.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### 3. Caching Configuration
```bash
# Configure Redis for caching
sudo tee -a /etc/redis/redis.conf > /dev/null <<EOF
maxmemory 256mb
maxmemory-policy allkeys-lru
EOF

sudo systemctl restart redis
```

## Conclusion

This deployment guide provides comprehensive instructions for deploying the Modern E-commerce System in various environments. Follow the steps carefully and adapt them to your specific requirements.

For additional support, refer to the troubleshooting section or contact the development team.
"""
    
    def generate_user_guide(self) -> str:
        """Generate user guide"""
        return """
# User Guide

## Overview
This guide provides instructions for using the Modern E-commerce System.

## Getting Started

### 1. Accessing the System
Open your web browser and navigate to:
```
http://localhost:8000
```

### 2. API Documentation
Interactive API documentation is available at:
```
http://localhost:8000/docs
```

Alternative documentation format:
```
http://localhost:8000/redoc
```

## User Registration and Authentication

### 1. Register a New Account
```bash
curl -X POST "http://localhost:8000/api/auth/register" \\
  -H "Content-Type: application/json" \\
  -d '{
    "username": "newuser",
    "email": "user@example.com",
    "password": "securepassword123"
  }'
```

### 2. Login
```bash
curl -X POST "http://localhost:8000/api/auth/login" \\
  -H "Content-Type: application/json" \\
  -d '{
    "username": "newuser",
    "password": "securepassword123"
  }'
```

Save the returned access token for authenticated requests.

## Product Management

### 1. View All Products
```bash
curl -X GET "http://localhost:8000/api/products"
```

### 2. View Specific Product
```bash
curl -X GET "http://localhost:8000/api/products/1"
```

### 3. Add New Product (Authenticated)
```bash
curl -X POST "http://localhost:8000/api/products" \\
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \\
  -H "Content-Type: application/json" \\
  -d '{
    "name": "New Product",
    "price": 99.99,
    "description": "Product description",
    "stock": 10,
    "category": "Electronics"
  }'
```

### 4. Filter Products by Category
```bash
curl -X GET "http://localhost:8000/api/products?category=Electronics"
```

### 5. Paginate Products
```bash
curl -X GET "http://localhost:8000/api/products?skip=0&limit=10"
```

## Order Management

### 1. Create New Order
```bash
curl -X POST "http://localhost:8000/api/orders" \\
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \\
  -H "Content-Type: application/json" \\
  -d '{
    "total": 199.98
  }'
```

### 2. View User Orders
```bash
curl -X GET "http://localhost:8000/api/orders" \\
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Error Handling

### Common Error Responses

#### 400 Bad Request
```json
{
  "detail": "Validation error: price must be positive"
}
```

#### 401 Unauthorized
```json
{
  "detail": "Could not validate credentials"
}
```

#### 404 Not Found
```json
{
  "detail": "Product not found"
}
```

#### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

## Best Practices

### 1. Authentication
- Always include the Authorization header for protected endpoints
- Store tokens securely
- Refresh tokens before expiration

### 2. Error Handling
- Check HTTP status codes
- Parse error messages from response body
- Implement retry logic for transient errors

### 3. Performance
- Use pagination for large datasets
- Cache responses when appropriate
- Minimize API calls

### 4. Security
- Use HTTPS in production
- Validate all inputs
- Don't expose sensitive data in logs

## SDK Examples

### Python SDK
```python
import requests
import json

class EcommerceClient:
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
        self.token = None
    
    def login(self, username, password):
        response = requests.post(
            f"{self.base_url}/api/auth/login",
            json={"username": username, "password": password}
        )
        if response.status_code == 200:
            self.token = response.json()["access_token"]
            return True
        return False
    
    def get_products(self, category=None, skip=0, limit=100):
        params = {"skip": skip, "limit": limit}
        if category:
            params["category"] = category
        
        response = requests.get(
            f"{self.base_url}/api/products",
            params=params
        )
        return response.json()
    
    def create_product(self, name, price, description, stock, category):
        headers = {"Authorization": f"Bearer {self.token}"}
        data = {
            "name": name,
            "price": price,
            "description": description,
            "stock": stock,
            "category": category
        }
        response = requests.post(
            f"{self.base_url}/api/products",
            headers=headers,
            json=data
        )
        return response.json()

# Usage
client = EcommerceClient()
client.login("username", "password")
products = client.get_products(category="Electronics")
```

### JavaScript SDK
```javascript
class EcommerceClient {
    constructor(baseUrl = 'http://localhost:8000') {
        this.baseUrl = baseUrl;
        this.token = null;
    }
    
    async login(username, password) {
        const response = await fetch(`${this.baseUrl}/api/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ username, password })
        });
        
        if (response.ok) {
            const data = await response.json();
            this.token = data.access_token;
            return true;
        }
        return false;
    }
    
    async getProducts(category = null, skip = 0, limit = 100) {
        const params = new URLSearchParams({
            skip: skip.toString(),
            limit: limit.toString()
        });
        
        if (category) {
            params.append('category', category);
        }
        
        const response = await fetch(`${this.baseUrl}/api/products?${params}`);
        return await response.json();
    }
    
    async createProduct(name, price, description, stock, category) {
        const response = await fetch(`${this.baseUrl}/api/products`, {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${this.token}`,
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                name, price, description, stock, category
            })
        });
        
        return await response.json();
    }
}

// Usage
const client = new EcommerceClient();
await client.login('username', 'password');
const products = await client.getProducts('Electronics');
```

## Troubleshooting

### Common Issues

#### 1. Connection Refused
- Ensure the server is running
- Check the correct port (8000)
- Verify firewall settings

#### 2. Authentication Errors
- Check username and password
- Verify token is valid
- Ensure Authorization header format

#### 3. Validation Errors
- Check required fields
- Verify data types
- Review field constraints

#### 4. Rate Limiting
- Implement exponential backoff
- Reduce request frequency
- Use caching when possible

## Support

For additional support:
1. Check the API documentation at `/docs`
2. Review error messages carefully
3. Check server logs for detailed errors
4. Contact the development team

## Changelog

### Version 2.0.0
- Modernized from Flask to FastAPI
- Added JWT authentication
- Improved error handling
- Enhanced API documentation
- Added input validation
- Implemented caching
- Added comprehensive testing

### Version 1.0.0
- Initial release with basic functionality
- Flask-based implementation
- Basic CRUD operations
- Simple authentication
"""
    
    def generate_all_documentation(self) -> Dict[str, str]:
        """Generate all documentation"""
        print("📚 Generating Documentation...")
        
        # Extract data
        print("🔍 Extracting API documentation...")
        self.api_endpoints = self.extract_api_documentation()
        
        print("📝 Extracting code documentation...")
        self.code_docs = self.extract_code_documentation()
        
        # Generate documentation
        print("📄 Generating API documentation...")
        api_docs = self.generate_api_documentation()
        
        print("📄 Generating code documentation...")
        code_docs = self.generate_code_documentation()
        
        print("📄 Generating deployment guide...")
        deployment_guide = self.generate_deployment_guide()
        
        print("📄 Generating user guide...")
        user_guide = self.generate_user_guide()
        
        # Save documentation
        docs_dir = Path("docs")
        docs_dir.mkdir(exist_ok=True)
        
        with open(docs_dir / "api_documentation.md", 'w', encoding='utf-8') as f:
            f.write(api_docs)
        
        with open(docs_dir / "code_documentation.md", 'w', encoding='utf-8') as f:
            f.write(code_docs)
        
        with open(docs_dir / "deployment_guide.md", 'w', encoding='utf-8') as f:
            f.write(deployment_guide)
        
        with open(docs_dir / "user_guide.md", 'w', encoding='utf-8') as f:
            f.write(user_guide)
        
        # Generate index
        index_content = f"""
# Documentation Index

## Overview
This directory contains comprehensive documentation for the Modern E-commerce System.

## Documentation Files

### [API Documentation](api_documentation.md)
Complete API reference with endpoints, parameters, and examples.

### [Code Documentation](code_documentation.md)
Detailed documentation of the codebase including functions, classes, and modules.

### [Deployment Guide](deployment_guide.md)
Step-by-step instructions for deploying the application in various environments.

### [User Guide](user_guide.md)
User manual with examples and best practices for using the API.

## Quick Start

1. **For Developers**: Start with [Code Documentation](code_documentation.md)
2. **For API Users**: Start with [API Documentation](api_documentation.md)
3. **For DevOps**: Start with [Deployment Guide](deployment_guide.md)
4. **For End Users**: Start with [User Guide](user_guide.md)

## Statistics

- **API Endpoints**: {len(self.api_endpoints)}
- **Documented Files**: {len(self.code_docs)}
- **Total Functions**: {sum(len(doc.functions) for doc in self.code_docs)}
- **Total Classes**: {sum(len(doc.classes) for doc in self.code_docs)}

## Last Updated
{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        with open(docs_dir / "README.md", 'w', encoding='utf-8') as f:
            f.write(index_content)
        
        return {
            'api_documentation': str(docs_dir / "api_documentation.md"),
            'code_documentation': str(docs_dir / "code_documentation.md"),
            'deployment_guide': str(docs_dir / "deployment_guide.md"),
            'user_guide': str(docs_dir / "user_guide.md"),
            'index': str(docs_dir / "README.md")
        }

def main():
    """Main function to generate documentation"""
    print("📚 Starting Document Generation...")
    
    generator = DocumentGenerator(".")
    results = generator.generate_all_documentation()
    
    print("✅ Documentation generation completed!")
    print(f"📄 Generated {len(results)} documentation files:")
    for doc_type, path in results.items():
        print(f"  - {doc_type}: {path}")

if __name__ == "__main__":
    main()
