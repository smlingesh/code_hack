
# Security Vulnerability Report

## Executive Summary
This report identifies security vulnerabilities in the codebase and provides recommendations for remediation.

## Vulnerability Summary
- **Total Vulnerabilities**: 81
- **Critical**: 42
- **High**: 25
- **Medium**: 14
- **Low**: 0

## Critical Vulnerabilities (42)

### SQL Injection Vulnerability
- **File**: tools/report_manager.py:357
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
                        <span class="status-badge status-{{ report.status }}">{{ report.status.title() }}</span>
                        <span> • {{ report.report_type.title() }} • {{ report.updated_at.strftime('%Y-%m-%d %H:%M') }}</span>
                    </div>
                    <p>{{ report.description }}</p>
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/report_manager.py:395
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
        <div class="footer">
            <p>Generated on {{ datetime.now().strftime('%Y-%m-%d %H:%M:%S') }}</p>
            <p>Code Modernization Hackathon Demo</p>
        </div>
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/report_manager.py:395
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
        <div class="footer">
            <p>Generated on {{ datetime.now().strftime('%Y-%m-%d %H:%M:%S') }}</p>
            <p>Code Modernization Hackathon Demo</p>
        </div>
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/report_manager.py:425
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python

**Generated on**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Overall Modernization Score: {summary.overall_metrics['modernization_score']:.1f}/100
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/report_manager.py:425
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python

**Generated on**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Overall Modernization Score: {summary.overall_metrics['modernization_score']:.1f}/100
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/report_manager.py:474
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
- **Status**: {report_meta.status.title()}
- **Updated**: {report_meta.updated_at.strftime('%Y-%m-%d %H:%M:%S')}
- **Description**: {report_meta.description}
"""
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/report_manager.py:474
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
- **Status**: {report_meta.status.title()}
- **Updated**: {report_meta.updated_at.strftime('%Y-%m-%d %H:%M:%S')}
- **Description**: {report_meta.description}
"""
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/security_scanner.py:53
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
            'sql_injection': [
                r'%s|%d|%f.*sql',
                r'execute.*%.*%',
                r'cursor\.execute.*%',
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/security_scanner.py:53
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
            'sql_injection': [
                r'%s|%d|%f.*sql',
                r'execute.*%.*%',
                r'cursor\.execute.*%',
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/security_scanner.py:53
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
            'sql_injection': [
                r'%s|%d|%f.*sql',
                r'execute.*%.*%',
                r'cursor\.execute.*%',
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/security_scanner.py:276
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/security_scanner.py:372
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/security_scanner.py:54
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
                r'%s|%d|%f.*sql',
                r'execute.*%.*%',
                r'cursor\.execute.*%',
                r'query.*%.*%'
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/security_scanner.py:276
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/security_scanner.py:372
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/security_scanner.py:276
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/security_scanner.py:372
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/security_scanner.py:56
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
                r'cursor\.execute.*%',
                r'query.*%.*%'
            ],
            'xss': [
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### Command Injection
- **File**: tools/security_scanner.py:199
- **CWE**: CWE-78
- **Description**: Command injection allows execution of arbitrary system commands

**Vulnerable Code:**
```python
                            category='code_injection',
                            title='Use of exec() function',
                            description='exec() can execute arbitrary code and is dangerous',
                            file_path=str(file_path),
```

**Fix Suggestion**: Avoid shell commands or use proper escaping

**Fixed Code:**
```python
# Fix for command_injection vulnerability
# Implement proper security measures
```

### Command Injection
- **File**: tools/security_scanner.py:200
- **CWE**: CWE-78
- **Description**: Command injection allows execution of arbitrary system commands

**Vulnerable Code:**
```python
                            title='Use of exec() function',
                            description='exec() can execute arbitrary code and is dangerous',
                            file_path=str(file_path),
                            line_number=node.lineno,
```

**Fix Suggestion**: Avoid shell commands or use proper escaping

**Fixed Code:**
```python
# Fix for command_injection vulnerability
# Implement proper security measures
```

### Command Injection
- **File**: tools/security_scanner.py:203
- **CWE**: CWE-78
- **Description**: Command injection allows execution of arbitrary system commands

**Vulnerable Code:**
```python
                            line_number=node.lineno,
                            code_snippet=f'exec({ast.unparse(node.args[0]) if node.args else "..."})',
                            cwe_id='CWE-95',
                            fix_suggestion='Avoid using exec() or implement proper sandboxing',
```

**Fix Suggestion**: Avoid shell commands or use proper escaping

**Fixed Code:**
```python
# Fix for command_injection vulnerability
# Implement proper security measures
```

### Command Injection
- **File**: tools/security_scanner.py:205
- **CWE**: CWE-78
- **Description**: Command injection allows execution of arbitrary system commands

**Vulnerable Code:**
```python
                            cwe_id='CWE-95',
                            fix_suggestion='Avoid using exec() or implement proper sandboxing',
                            fix_code='# Avoid exec() or use restricted execution environment'
                        ))
```

**Fix Suggestion**: Avoid shell commands or use proper escaping

**Fixed Code:**
```python
# Fix for command_injection vulnerability
# Implement proper security measures
```

### Command Injection
- **File**: tools/security_scanner.py:206
- **CWE**: CWE-78
- **Description**: Command injection allows execution of arbitrary system commands

**Vulnerable Code:**
```python
                            fix_suggestion='Avoid using exec() or implement proper sandboxing',
                            fix_code='# Avoid exec() or use restricted execution environment'
                        ))
        
```

**Fix Suggestion**: Avoid shell commands or use proper escaping

**Fixed Code:**
```python
# Fix for command_injection vulnerability
# Implement proper security measures
```

### SQL Injection Vulnerability
- **File**: tools/document_generator.py:756
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
BACKUP_DIR="/home/ecommerce/backups"
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump ecommerce > \$BACKUP_DIR/ecommerce_\$DATE.sql
find \$BACKUP_DIR -name "*.sql" -mtime +7 -delete
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/document_generator.py:756
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
BACKUP_DIR="/home/ecommerce/backups"
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump ecommerce > \$BACKUP_DIR/ecommerce_\$DATE.sql
find \$BACKUP_DIR -name "*.sql" -mtime +7 -delete
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/document_generator.py:774
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
BACKUP_DIR="/home/ecommerce/backups"
DATE=$(date +%Y%m%d_%H%M%S)
tar -czf \$BACKUP_DIR/app_\$DATE.tar.gz /home/ecommerce/app
find \$BACKUP_DIR -name "app_*.tar.gz" -mtime +7 -delete
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/document_generator.py:774
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
BACKUP_DIR="/home/ecommerce/backups"
DATE=$(date +%Y%m%d_%H%M%S)
tar -czf \$BACKUP_DIR/app_\$DATE.tar.gz /home/ecommerce/app
find \$BACKUP_DIR -name "app_*.tar.gz" -mtime +7 -delete
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/document_generator.py:1313
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
## Last Updated
{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/document_generator.py:1313
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
## Last Updated
{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/modernize.py:237
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
            # Check for SQL injection vulnerabilities
            if re.search(r'%s|%d|%f', content) and 'sql' in content.lower():
                issues.append(f"Potential SQL injection in {file_path}")
                
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/modernize.py:237
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
            # Check for SQL injection vulnerabilities
            if re.search(r'%s|%d|%f', content) and 'sql' in content.lower():
                issues.append(f"Potential SQL injection in {file_path}")
                
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: tools/modernize.py:237
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
            # Check for SQL injection vulnerabilities
            if re.search(r'%s|%d|%f', content) and 'sql' in content.lower():
                issues.append(f"Potential SQL injection in {file_path}")
                
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: legacy/app.py:136
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
    # SQL injection vulnerability
    query = "INSERT INTO products (name, price, description, stock, category) VALUES ('%s', %f, '%s', %d, '%s')" % (
        data.get('name', ''),
        float(data.get('price', 0)),
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: legacy/app.py:136
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
    # SQL injection vulnerability
    query = "INSERT INTO products (name, price, description, stock, category) VALUES ('%s', %f, '%s', %d, '%s')" % (
        data.get('name', ''),
        float(data.get('price', 0)),
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: legacy/app.py:136
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
    # SQL injection vulnerability
    query = "INSERT INTO products (name, price, description, stock, category) VALUES ('%s', %f, '%s', %d, '%s')" % (
        data.get('name', ''),
        float(data.get('price', 0)),
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: legacy/app.py:136
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
    # SQL injection vulnerability
    query = "INSERT INTO products (name, price, description, stock, category) VALUES ('%s', %f, '%s', %d, '%s')" % (
        data.get('name', ''),
        float(data.get('price', 0)),
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: legacy/app.py:136
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
    # SQL injection vulnerability
    query = "INSERT INTO products (name, price, description, stock, category) VALUES ('%s', %f, '%s', %d, '%s')" % (
        data.get('name', ''),
        float(data.get('price', 0)),
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: modern/main.py:137
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
    # SQL injection vulnerability
    query = "INSERT INTO products (name, price, description, stock, category) VALUES ('%s', %f, '%s', %d, '%s')" % (
        data.get('name', ''),
        float(data.get('price', 0)),
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: modern/main.py:137
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
    # SQL injection vulnerability
    query = "INSERT INTO products (name, price, description, stock, category) VALUES ('%s', %f, '%s', %d, '%s')" % (
        data.get('name', ''),
        float(data.get('price', 0)),
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: modern/main.py:137
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
    # SQL injection vulnerability
    query = "INSERT INTO products (name, price, description, stock, category) VALUES ('%s', %f, '%s', %d, '%s')" % (
        data.get('name', ''),
        float(data.get('price', 0)),
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: modern/main.py:137
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
    # SQL injection vulnerability
    query = "INSERT INTO products (name, price, description, stock, category) VALUES ('%s', %f, '%s', %d, '%s')" % (
        data.get('name', ''),
        float(data.get('price', 0)),
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

### SQL Injection Vulnerability
- **File**: modern/main.py:137
- **CWE**: CWE-89
- **Description**: SQL injection allows attackers to manipulate database queries

**Vulnerable Code:**
```python
    # SQL injection vulnerability
    query = "INSERT INTO products (name, price, description, stock, category) VALUES ('%s', %f, '%s', %d, '%s')" % (
        data.get('name', ''),
        float(data.get('price', 0)),
```

**Fix Suggestion**: Use parameterized queries or ORM

**Fixed Code:**
```python

# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

## High Priority Vulnerabilities (25)

### Weak Cryptographic Algorithm
- **File**: tools/architecture_review.py:294
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Cross-Site Scripting (XSS)
- **File**: tools/security_scanner.py:184
- **CWE**: CWE-79
- **Description**: XSS allows attackers to inject malicious scripts into web pages

**Fix Suggestion**: Sanitize user input and use proper output encoding

### Cross-Site Scripting (XSS)
- **File**: tools/security_scanner.py:185
- **CWE**: CWE-79
- **Description**: XSS allows attackers to inject malicious scripts into web pages

**Fix Suggestion**: Sanitize user input and use proper output encoding

### Cross-Site Scripting (XSS)
- **File**: tools/security_scanner.py:188
- **CWE**: CWE-79
- **Description**: XSS allows attackers to inject malicious scripts into web pages

**Fix Suggestion**: Sanitize user input and use proper output encoding

### Cross-Site Scripting (XSS)
- **File**: tools/security_scanner.py:190
- **CWE**: CWE-79
- **Description**: XSS allows attackers to inject malicious scripts into web pages

**Fix Suggestion**: Sanitize user input and use proper output encoding

### Cross-Site Scripting (XSS)
- **File**: tools/security_scanner.py:191
- **CWE**: CWE-79
- **Description**: XSS allows attackers to inject malicious scripts into web pages

**Fix Suggestion**: Sanitize user input and use proper output encoding

### Cross-Site Scripting (XSS)
- **File**: tools/security_scanner.py:191
- **CWE**: CWE-79
- **Description**: XSS allows attackers to inject malicious scripts into web pages

**Fix Suggestion**: Sanitize user input and use proper output encoding

### Cross-Site Scripting (XSS)
- **File**: tools/security_scanner.py:62
- **CWE**: CWE-79
- **Description**: XSS allows attackers to inject malicious scripts into web pages

**Fix Suggestion**: Sanitize user input and use proper output encoding

### Cross-Site Scripting (XSS)
- **File**: tools/security_scanner.py:63
- **CWE**: CWE-79
- **Description**: XSS allows attackers to inject malicious scripts into web pages

**Fix Suggestion**: Sanitize user input and use proper output encoding

### Weak Cryptographic Algorithm
- **File**: tools/security_scanner.py:284
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Weak Cryptographic Algorithm
- **File**: tools/security_scanner.py:390
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Weak Cryptographic Algorithm
- **File**: tools/security_scanner.py:284
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Weak Cryptographic Algorithm
- **File**: tools/security_scanner.py:390
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Hardcoded Secret
- **File**: tools/security_scanner.py:293
- **CWE**: CWE-798
- **Description**: Hardcoded secrets can be easily discovered and exploited

**Fix Suggestion**: Use environment variables or secure secret management

### Weak Cryptographic Algorithm
- **File**: tools/complexity_reducer.py:212
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Weak Cryptographic Algorithm
- **File**: legacy/app.py:157
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Weak Cryptographic Algorithm
- **File**: legacy/app.py:178
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Weak Cryptographic Algorithm
- **File**: legacy/app.py:157
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Weak Cryptographic Algorithm
- **File**: legacy/app.py:178
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Hardcoded Secret
- **File**: legacy/app.py:16
- **CWE**: CWE-798
- **Description**: Hardcoded secrets can be easily discovered and exploited

**Fix Suggestion**: Use environment variables or secure secret management

### Weak Cryptographic Algorithm
- **File**: modern/main.py:158
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Weak Cryptographic Algorithm
- **File**: modern/main.py:179
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Weak Cryptographic Algorithm
- **File**: modern/main.py:158
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Weak Cryptographic Algorithm
- **File**: modern/main.py:179
- **CWE**: CWE-327
- **Description**: Weak cryptographic algorithms can be easily broken

**Fix Suggestion**: Use strong cryptographic algorithms (AES, SHA-256)

### Hardcoded Secret
- **File**: modern/main.py:17
- **CWE**: CWE-798
- **Description**: Hardcoded secrets can be easily discovered and exploited

**Fix Suggestion**: Use environment variables or secure secret management

## Security Fixes

### Recommended Fixes (54)

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Move secrets to environment variables
- **Type**: configuration
- **CWE**: CWE-798

**Implementation:**
```python

# Create .env file:
SECRET_KEY=your-secret-key-here
DATABASE_URL=your-database-url-here

# In code:
import os
from dotenv import load_dotenv

load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY')
DATABASE_URL = os.getenv('DATABASE_URL')

```

**Testing Notes**: Verify secrets are loaded from environment variables

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Move secrets to environment variables
- **Type**: configuration
- **CWE**: CWE-798

**Implementation:**
```python

# Create .env file:
SECRET_KEY=your-secret-key-here
DATABASE_URL=your-database-url-here

# In code:
import os
from dotenv import load_dotenv

load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY')
DATABASE_URL = os.getenv('DATABASE_URL')

```

**Testing Notes**: Verify secrets are loaded from environment variables

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Implement parameterized queries
- **Type**: code_change
- **CWE**: CWE-89

**Implementation:**
```python

# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

```

**Testing Notes**: Test with malicious input to ensure SQL injection is prevented

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Replace weak cryptographic algorithms
- **Type**: code_change
- **CWE**: CWE-327

**Implementation:**
```python

# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)

```

**Testing Notes**: Test password hashing and verification with various inputs

#### Move secrets to environment variables
- **Type**: configuration
- **CWE**: CWE-798

**Implementation:**
```python

# Create .env file:
SECRET_KEY=your-secret-key-here
DATABASE_URL=your-database-url-here

# In code:
import os
from dotenv import load_dotenv

load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY')
DATABASE_URL = os.getenv('DATABASE_URL')

```

**Testing Notes**: Verify secrets are loaded from environment variables

## Security Best Practices

### Authentication & Authorization
1. **Strong Password Policies**: Enforce minimum length, complexity
2. **Multi-Factor Authentication**: Implement 2FA where possible
3. **Session Management**: Use secure session tokens
4. **Role-Based Access Control**: Implement proper RBAC

### Input Validation
1. **Sanitize All Inputs**: Validate and sanitize user inputs
2. **Use Parameterized Queries**: Prevent SQL injection
3. **Output Encoding**: Prevent XSS attacks
4. **File Upload Security**: Validate file types and sizes

### Cryptography
1. **Use Strong Algorithms**: AES-256, SHA-256, RSA-2048
2. **Secure Key Management**: Use proper key storage
3. **HTTPS Everywhere**: Encrypt all communications
4. **Secure Random**: Use cryptographically secure random

### Configuration
1. **Environment Variables**: Store secrets in environment variables
2. **Disable Debug Mode**: Never enable debug in production
3. **Security Headers**: Implement security headers
4. **Error Handling**: Don't expose sensitive information

## Remediation Plan

### Immediate Actions (Week 1)
1. Fix all critical vulnerabilities
2. Update vulnerable dependencies
3. Remove hardcoded secrets
4. Disable debug mode

### Short-term (Month 1)
1. Implement input validation
2. Add security headers
3. Set up security monitoring
4. Conduct security training

### Long-term (Quarter 1)
1. Implement comprehensive security testing
2. Set up automated security scanning
3. Establish security review process
4. Regular security audits

## Security Tools & Resources

### Static Analysis Tools
- **Bandit**: Python security linter
- **Safety**: Dependency vulnerability scanner
- **Semgrep**: Security-focused static analysis
- **SonarQube**: Code quality and security

### Dynamic Analysis Tools
- **OWASP ZAP**: Web application security scanner
- **Burp Suite**: Web vulnerability scanner
- **Nmap**: Network security scanner
- **Nessus**: Vulnerability assessment

### Security Resources
- **OWASP Top 10**: Common web application vulnerabilities
- **CWE/SANS Top 25**: Most dangerous software errors
- **NIST Cybersecurity Framework**: Security best practices
- **ISO 27001**: Information security management

## Next Steps
1. Prioritize vulnerabilities by severity and impact
2. Create remediation timeline
3. Implement security monitoring
4. Schedule regular security reviews
5. Establish incident response plan
