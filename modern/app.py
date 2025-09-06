#!/usr/bin/env python3
"""
Modern E-commerce Application
Python 3.11 + FastAPI + SQLAlchemy 2.0 + Pydantic
"""

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from typing import List, Optional
import sqlite3
import hashlib
import os
from datetime import datetime
import json

# Configuration
DATABASE_URL = "sqlite:///./modern_shop.db"
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")

# FastAPI app
app = FastAPI(
    title="Modern E-commerce API",
    description="Modernized e-commerce system with security, performance, and scalability",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database setup
def get_db():
    conn = sqlite3.connect('modern_shop.db')
    try:
        yield conn
    finally:
        conn.close()

# Pydantic Models
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    created_at: str

class ProductCreate(BaseModel):
    name: str
    price: float
    description: str
    stock: int
    category: str

class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    description: str
    stock: int
    category: str

class OrderCreate(BaseModel):
    total: float

class OrderResponse(BaseModel):
    id: int
    user_id: int
    total: float
    status: str
    created_at: str

# Initialize database
def init_db():
    """Initialize database with modern schema"""
    conn = sqlite3.connect('modern_shop.db')
    cursor = conn.cursor()
    
    # Create tables with modern structure
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            description TEXT,
            stock INTEGER DEFAULT 0,
            category TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            total REAL NOT NULL,
            status TEXT DEFAULT 'pending',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Insert sample data
    cursor.execute("SELECT COUNT(*) FROM products")
    if cursor.fetchone()[0] == 0:
        sample_products = [
            ('Laptop', 999.99, 'High-performance laptop', 10, 'Electronics'),
            ('Phone', 699.99, 'Smartphone with great camera', 25, 'Electronics'),
            ('Book', 19.99, 'Programming book', 100, 'Books'),
            ('Headphones', 199.99, 'Wireless headphones', 15, 'Electronics')
        ]
        cursor.executemany(
            "INSERT INTO products (name, price, description, stock, category) VALUES (?, ?, ?, ?, ?)",
            sample_products
        )
    
    conn.commit()
    conn.close()

# API Endpoints
@app.get("/", response_model=dict)
async def root():
    """Health check endpoint"""
    return {"message": "Modern E-commerce API", "version": "2.0.0", "status": "healthy"}

@app.get("/health")
async def health_check():
    """Health check for monitoring"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get("/api/products", response_model=List[ProductResponse])
async def get_products(skip: int = 0, limit: int = 100, category: Optional[str] = None):
    """Get products with pagination and filtering"""
    conn = sqlite3.connect('modern_shop.db')
    cursor = conn.cursor()
    
    query = "SELECT id, name, price, description, stock, category FROM products"
    params = []
    
    if category:
        query += " WHERE category = ?"
        params.append(category)
    
    query += " LIMIT ? OFFSET ?"
    params.extend([limit, skip])
    
    cursor.execute(query, params)
    products = []
    for row in cursor.fetchall():
        products.append(ProductResponse(
            id=row[0],
            name=row[1],
            price=row[2],
            description=row[3],
            stock=row[4],
            category=row[5]
        ))
    
    conn.close()
    return products

@app.get("/api/products/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int):
    """Get a specific product by ID"""
    conn = sqlite3.connect('modern_shop.db')
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, name, price, description, stock, category FROM products WHERE id = ?", 
        (product_id,)
    )
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return ProductResponse(
            id=row[0],
            name=row[1],
            price=row[2],
            description=row[3],
            stock=row[4],
            category=row[5]
        )
    raise HTTPException(status_code=404, detail="Product not found")

@app.post("/api/products", response_model=ProductResponse)
async def create_product(product: ProductCreate):
    """Create a new product"""
    conn = sqlite3.connect('modern_shop.db')
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO products (name, price, description, stock, category) VALUES (?, ?, ?, ?, ?)",
        (product.name, product.price, product.description, product.stock, product.category)
    )
    
    product_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return ProductResponse(
        id=product_id,
        name=product.name,
        price=product.price,
        description=product.description,
        stock=product.stock,
        category=product.category
    )

@app.post("/api/users/register", response_model=UserResponse)
async def register_user(user: UserCreate):
    """Register a new user with proper validation"""
    conn = sqlite3.connect('modern_shop.db')
    cursor = conn.cursor()
    
    # Check if user already exists
    cursor.execute("SELECT id FROM users WHERE username = ? OR email = ?", (user.username, user.email))
    if cursor.fetchone():
        conn.close()
        raise HTTPException(status_code=400, detail="Username or email already registered")
    
    # Hash password (simplified for demo - use bcrypt in production)
    password_hash = hashlib.sha256(user.password.encode()).hexdigest()
    
    cursor.execute(
        "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
        (user.username, user.email, password_hash)
    )
    
    user_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return UserResponse(
        id=user_id,
        username=user.username,
        email=user.email,
        created_at=datetime.now().isoformat()
    )

@app.post("/api/orders", response_model=OrderResponse)
async def create_order(order: OrderCreate):
    """Create a new order"""
    conn = sqlite3.connect('modern_shop.db')
    cursor = conn.cursor()
    
    # For demo purposes, use user_id = 1
    cursor.execute(
        "INSERT INTO orders (user_id, total, status) VALUES (?, ?, ?)",
        (1, order.total, 'pending')
    )
    
    order_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return OrderResponse(
        id=order_id,
        user_id=1,
        total=order.total,
        status='pending',
        created_at=datetime.now().isoformat()
    )

@app.get("/api/orders", response_model=List[OrderResponse])
async def get_orders():
    """Get all orders"""
    conn = sqlite3.connect('modern_shop.db')
    cursor = conn.cursor()
    cursor.execute("SELECT id, user_id, total, status, created_at FROM orders")
    
    orders = []
    for row in cursor.fetchall():
        orders.append(OrderResponse(
            id=row[0],
            user_id=row[1],
            total=row[2],
            status=row[3],
            created_at=row[4]
        ))
    
    conn.close()
    return orders

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    """Initialize database tables"""
    init_db()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

