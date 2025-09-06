#!/usr/bin/env python3
"""
Code Modernization Tool
Automates the transformation from legacy to modern code
"""

import ast
import os
import re
import json
import subprocess
from pathlib import Path
from typing import Dict, List, Any
from dataclasses import dataclass
import shutil

@dataclass
class ModernizationResult:
    """Result of modernization process"""
    success: bool
    changes_made: List[str]
    issues_found: List[str]
    recommendations: List[str]

class CodeModernizer:
    """Main class for code modernization"""
    
    def __init__(self, legacy_path: str, modern_path: str):
        self.legacy_path = Path(legacy_path)
        self.modern_path = Path(modern_path)
        self.results = []
        
    def analyze_legacy_code(self) -> Dict[str, Any]:
        """Analyze legacy code for issues and modernization opportunities"""
        analysis = {
            'security_issues': [],
            'performance_issues': [],
            'code_quality_issues': [],
            'architecture_issues': [],
            'dependencies': []
        }
        
        # Analyze Python files
        for py_file in self.legacy_path.rglob("*.py"):
            with open(py_file, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Security analysis
            if 'md5' in content:
                analysis['security_issues'].append(f"Weak hashing (MD5) in {py_file}")
            if 'secret_key' in content and '=' in content:
                analysis['security_issues'].append(f"Hardcoded secret in {py_file}")
            if 'sql' in content.lower() and '%' in content:
                analysis['security_issues'].append(f"Potential SQL injection in {py_file}")
                
            # Performance analysis
            if 'for row in cursor.fetchall()' in content:
                analysis['performance_issues'].append(f"N+1 query problem in {py_file}")
            if 'global' in content:
                analysis['performance_issues'].append(f"Global variables in {py_file}")
                
            # Code quality analysis
            if 'print(' in content:
                analysis['code_quality_issues'].append(f"Print statements in {py_file}")
            if 'except:' in content:
                analysis['code_quality_issues'].append(f"Bare except clause in {py_file}")
                
        return analysis
    
    def transform_flask_to_fastapi(self, legacy_file: Path) -> str:
        """Transform Flask code to FastAPI"""
        with open(legacy_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace Flask imports with FastAPI
        content = re.sub(
            r'from flask import.*',
            'from fastapi import FastAPI, Depends, HTTPException, status\nfrom fastapi.security import HTTPBearer',
            content
        )
        
        # Replace Flask app creation
        content = re.sub(
            r'app = Flask\(__name__\)',
            'app = FastAPI(title="Modern E-commerce API", version="2.0.0")',
            content
        )
        
        # Transform route decorators
        content = re.sub(
            r'@app\.route\(\'([^\']+)\', methods=\[([^\]]+)\]\)',
            r'@app.\2("\1")',
            content
        )
        
        # Transform route decorators without methods
        content = re.sub(
            r'@app\.route\(\'([^\']+)\'\)',
            r'@app.get("\1")',
            content
        )
        
        # Transform request handling
        content = re.sub(
            r'request\.get_json\(\)',
            'await request.json()',
            content
        )
        
        # Transform JSON responses
        content = re.sub(
            r'jsonify\(([^)]+)\)',
            r'\1',
            content
        )
        
        return content
    
    def generate_modern_models(self) -> str:
        """Generate modern Pydantic models"""
        models_code = '''
from pydantic import BaseModel, EmailStr, validator
from typing import Optional, List
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        return v

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class ProductCreate(BaseModel):
    name: str
    price: float
    description: str
    stock: int
    category: str
    
    @validator('price')
    def validate_price(cls, v):
        if v <= 0:
            raise ValueError('Price must be positive')
        return v

class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    description: str
    stock: int
    category: str
    created_at: datetime
    
    class Config:
        from_attributes = True
'''
        return models_code
    
    def modernize_database_layer(self) -> str:
        """Generate modern SQLAlchemy 2.0 models"""
        db_models = '''
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(String(10), default="true")
    
    orders = relationship("Order", back_populates="user")

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    price = Column(Float, nullable=False)
    description = Column(String(500))
    stock = Column(Integer, default=0)
    category = Column(String(50), index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Order(Base):
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    total = Column(Float, nullable=False)
    status = Column(String(20), default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="orders")
'''
        return db_models
    
    def run_security_scan(self) -> List[str]:
        """Run security vulnerability scan"""
        issues = []
        
        # Check for common security issues
        legacy_files = list(self.legacy_path.rglob("*.py"))
        
        for file_path in legacy_files:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Check for hardcoded secrets
            if re.search(r'secret_key\s*=\s*[\'"][^\'"]+[\'"]', content):
                issues.append(f"Hardcoded secret key in {file_path}")
                
            # Check for SQL injection vulnerabilities
            if re.search(r'%s|%d|%f', content) and 'sql' in content.lower():
                issues.append(f"Potential SQL injection in {file_path}")
                
            # Check for weak password hashing
            if 'md5' in content.lower():
                issues.append(f"Weak MD5 hashing in {file_path}")
                
            # Check for debug mode in production
            if 'debug=True' in content:
                issues.append(f"Debug mode enabled in {file_path}")
        
        return issues
    
    def run_performance_analysis(self) -> List[str]:
        """Analyze performance issues"""
        issues = []
        
        for py_file in self.legacy_path.rglob("*.py"):
            with open(py_file, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Check for N+1 queries
            if 'for row in cursor.fetchall()' in content:
                issues.append(f"N+1 query problem in {py_file}")
                
            # Check for global variables
            if 'global ' in content:
                issues.append(f"Global variables affecting performance in {py_file}")
                
            # Check for inefficient loops
            if re.search(r'for.*in.*range\(len\(', content):
                issues.append(f"Inefficient loop in {py_file}")
        
        return issues
    
    def generate_modernization_report(self) -> str:
        """Generate comprehensive modernization report"""
        analysis = self.analyze_legacy_code()
        security_issues = self.run_security_scan()
        performance_issues = self.run_performance_analysis()
        
        report = f"""
# Code Modernization Report

## Executive Summary
This report outlines the modernization of the legacy e-commerce system from Python 2.7/Flask to Python 3.11/FastAPI.

## Issues Found

### Security Issues ({len(security_issues)})
"""
        for issue in security_issues:
            report += f"- {issue}\n"
            
        report += f"""
### Performance Issues ({len(performance_issues)})
"""
        for issue in performance_issues:
            report += f"- {issue}\n"
            
        report += f"""
### Code Quality Issues ({len(analysis['code_quality_issues'])})
"""
        for issue in analysis['code_quality_issues']:
            report += f"- {issue}\n"
            
        report += """
## Modernization Benefits

### Security Improvements
- JWT-based authentication
- Bcrypt password hashing
- Input validation with Pydantic
- SQL injection prevention
- CORS configuration

### Performance Improvements
- Async/await support
- Redis caching
- Database connection pooling
- Optimized queries
- Response compression

### Code Quality Improvements
- Type hints
- Pydantic models
- Proper error handling
- Structured logging
- API documentation

### Architecture Improvements
- Dependency injection
- Separation of concerns
- RESTful API design
- Microservices ready
- Container support

## Recommendations
1. Implement comprehensive testing
2. Add monitoring and logging
3. Set up CI/CD pipeline
4. Add API rate limiting
5. Implement caching strategy
6. Add health checks
7. Set up error tracking
"""
        return report
    
    def modernize(self) -> ModernizationResult:
        """Run complete modernization process"""
        changes = []
        issues = []
        recommendations = []
        
        try:
            # Create modern directory structure
            self.modern_path.mkdir(exist_ok=True)
            
            # Analyze legacy code
            analysis = self.analyze_legacy_code()
            issues.extend(analysis['security_issues'])
            issues.extend(analysis['performance_issues'])
            issues.extend(analysis['code_quality_issues'])
            
            # Transform main application file
            legacy_app = self.legacy_path / "app.py"
            if legacy_app.exists():
                modern_content = self.transform_flask_to_fastapi(legacy_app)
                modern_app = self.modern_path / "main.py"
                with open(modern_app, 'w', encoding='utf-8') as f:
                    f.write(modern_content)
                changes.append("Transformed Flask app to FastAPI")
            
            # Generate modern models
            models_content = self.generate_modern_models()
            models_file = self.modern_path / "models.py"
            with open(models_file, 'w', encoding='utf-8') as f:
                f.write(models_content)
            changes.append("Generated Pydantic models")
            
            # Generate database models
            db_models_content = self.modernize_database_layer()
            db_models_file = self.modern_path / "database.py"
            with open(db_models_file, 'w', encoding='utf-8') as f:
                f.write(db_models_content)
            changes.append("Generated SQLAlchemy 2.0 models")
            
            # Generate modernization report
            report_content = self.generate_modernization_report()
            report_file = Path("reports") / "modernization_report.md"
            report_file.parent.mkdir(exist_ok=True)
            with open(report_file, 'w', encoding='utf-8') as f:
                f.write(report_content)
            changes.append("Generated modernization report")
            
            recommendations = [
                "Implement comprehensive unit tests",
                "Add integration tests for API endpoints",
                "Set up automated security scanning",
                "Implement proper logging and monitoring",
                "Add API rate limiting and throttling",
                "Set up database migrations",
                "Implement caching strategy",
                "Add health check endpoints"
            ]
            
            return ModernizationResult(
                success=True,
                changes_made=changes,
                issues_found=issues,
                recommendations=recommendations
            )
            
        except Exception as e:
            return ModernizationResult(
                success=False,
                changes_made=changes,
                issues_found=[f"Modernization failed: {str(e)}"],
                recommendations=[]
            )

def main():
    """Main function to run modernization"""
    print("🚀 Starting Code Modernization Process...")
    
    modernizer = CodeModernizer("legacy", "modern")
    result = modernizer.modernize()
    
    if result.success:
        print("✅ Modernization completed successfully!")
        print(f"📝 Changes made: {len(result.changes_made)}")
        for change in result.changes_made:
            print(f"  - {change}")
        
        print(f"⚠️  Issues found: {len(result.issues_found)}")
        for issue in result.issues_found:
            print(f"  - {issue}")
            
        print(f"💡 Recommendations: {len(result.recommendations)}")
        for rec in result.recommendations:
            print(f"  - {rec}")
    else:
        print("❌ Modernization failed!")
        for issue in result.issues_found:
            print(f"  - {issue}")

if __name__ == "__main__":
    main()
