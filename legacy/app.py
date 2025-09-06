#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Legacy E-commerce Application
Python 2.7 + Flask + SQLAlchemy
"""

from flask import Flask, request, jsonify, render_template, session, redirect, url_for
import sqlite3
import hashlib
import os
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'secret_key_123'  # Security issue: hardcoded secret

# Global database connection - not thread-safe
db_connection = None

def get_db():
    global db_connection
    if db_connection is None:
        db_connection = sqlite3.connect('legacy_shop.db')
    return db_connection

def init_db():
    """Initialize database with legacy schema"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Create tables with legacy structure
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password TEXT,
            email TEXT,
            created_at TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT,
            price REAL,
            description TEXT,
            stock INTEGER,
            category TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            total REAL,
            status TEXT,
            created_at TEXT,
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

@app.route('/')
def index():
    """Home page - legacy template rendering"""
    return render_template('index.html')

@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products - inefficient query"""
    conn = get_db()
    cursor = conn.cursor()
    
    # N+1 query problem - inefficient
    cursor.execute("SELECT * FROM products")
    products = []
    for row in cursor.fetchall():
        product = {
            'id': row[0],
            'name': row[1],
            'price': row[2],
            'description': row[3],
            'stock': row[4],
            'category': row[5]
        }
        products.append(product)
    
    return jsonify(products)

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get single product"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
    row = cursor.fetchone()
    
    if row:
        return jsonify({
            'id': row[0],
            'name': row[1],
            'price': row[2],
            'description': row[3],
            'stock': row[4],
            'category': row[5]
        })
    return jsonify({'error': 'Product not found'}), 404

@app.route('/api/products', methods=['POST'])
def create_product():
    """Create new product - no validation"""
    data = request.get_json()
    
    conn = get_db()
    cursor = conn.cursor()
    
    # SQL injection vulnerability
    query = "INSERT INTO products (name, price, description, stock, category) VALUES ('%s', %f, '%s', %d, '%s')" % (
        data.get('name', ''),
        float(data.get('price', 0)),
        data.get('description', ''),
        int(data.get('stock', 0)),
        data.get('category', '')
    )
    
    try:
        cursor.execute(query)
        conn.commit()
        return jsonify({'message': 'Product created'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/users/register', methods=['POST'])
def register_user():
    """User registration - weak password hashing"""
    data = request.get_json()
    
    # Weak password hashing - MD5
    password_hash = hashlib.md5(data.get('password', '').encode()).hexdigest()
    
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            "INSERT INTO users (username, password, email, created_at) VALUES (?, ?, ?, ?)",
            (data.get('username'), password_hash, data.get('email'), datetime.now().isoformat())
        )
        conn.commit()
        return jsonify({'message': 'User registered'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/users/login', methods=['POST'])
def login_user():
    """User login - session management issues"""
    data = request.get_json()
    
    # Weak password hashing
    password_hash = hashlib.md5(data.get('password', '').encode()).hexdigest()
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, username FROM users WHERE username = ? AND password = ?",
        (data.get('username'), password_hash)
    )
    user = cursor.fetchone()
    
    if user:
        session['user_id'] = user[0]
        session['username'] = user[1]
        return jsonify({'message': 'Login successful'})
    
    return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/api/orders', methods=['POST'])
def create_order():
    """Create order - no transaction handling"""
    data = request.get_json()
    
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    conn = get_db()
    cursor = conn.cursor()
    
    # No transaction - data inconsistency risk
    cursor.execute(
        "INSERT INTO orders (user_id, total, status, created_at) VALUES (?, ?, ?, ?)",
        (session['user_id'], data.get('total', 0), 'pending', datetime.now().isoformat())
    )
    conn.commit()
    
    return jsonify({'message': 'Order created'}), 201

@app.route('/api/orders/<int:user_id>', methods=['GET'])
def get_user_orders(user_id):
    """Get user orders - authorization bypass"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Authorization bypass - any user can see any orders
    cursor.execute("SELECT * FROM orders WHERE user_id = ?", (user_id,))
    orders = []
    for row in cursor.fetchall():
        orders.append({
            'id': row[0],
            'user_id': row[1],
            'total': row[2],
            'status': row[3],
            'created_at': row[4]
        })
    
    return jsonify(orders)

if __name__ == '__main__':
    init_db()
    # Development server - not production ready
    app.run(debug=True, host='0.0.0.0', port=5000)
