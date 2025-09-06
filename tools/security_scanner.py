#!/usr/bin/env python3
"""
Security Vulnerability Scanner
Identifies and provides fixes for security vulnerabilities
"""

import ast
import re
import json
import subprocess
import hashlib
import secrets
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict
import requests
from datetime import datetime

@dataclass
class SecurityVulnerability:
    """Represents a security vulnerability"""
    severity: str  # critical, high, medium, low
    category: str  # injection, authentication, authorization, crypto, etc.
    title: str
    description: str
    file_path: str
    line_number: int
    code_snippet: str
    cwe_id: str
    fix_suggestion: str
    fix_code: str

@dataclass
class SecurityFix:
    """Represents a security fix"""
    vulnerability_id: str
    fix_type: str  # code_change, dependency_update, configuration
    description: str
    implementation: str
    testing_notes: str

class SecurityScanner:
    """Comprehensive security vulnerability scanner"""
    
    def __init__(self, project_path: str):
        self.project_path = Path(project_path)
        self.vulnerabilities: List[SecurityVulnerability] = []
        self.fixes: List[SecurityFix] = []
        
        # Security patterns to detect
        self.security_patterns = {
            'sql_injection': [
                r'%s|%d|%f.*sql',
                r'execute.*%.*%',
                r'cursor\.execute.*%',
                r'query.*%.*%'
            ],
            'xss': [
                r'innerHTML\s*=',
                r'document\.write\s*\(',
                r'eval\s*\(',
                r'setTimeout.*eval',
                r'setInterval.*eval'
            ],
            'path_traversal': [
                r'open\s*\([^)]*\.\./',
                r'file.*\.\./',
                r'os\.path\.join.*\.\.',
                r'\.\./.*\.\./'
            ],
            'command_injection': [
                r'os\.system\s*\(',
                r'subprocess\.call\s*\(',
                r'os\.popen\s*\(',
                r'exec\s*\('
            ],
            'weak_crypto': [
                r'md5\s*\(',
                r'sha1\s*\(',
                r'DES\s*\(',
                r'RC4\s*\(',
                r'hashlib\.md5',
                r'hashlib\.sha1'
            ],
            'hardcoded_secrets': [
                r'password\s*=\s*[\'"][^\'"]+[\'"]',
                r'secret_key\s*=\s*[\'"][^\'"]+[\'"]',
                r'api_key\s*=\s*[\'"][^\'"]+[\'"]',
                r'token\s*=\s*[\'"][^\'"]+[\'"]'
            ],
            'insecure_random': [
                r'random\.random\s*\(',
                r'random\.randint\s*\(',
                r'random\.choice\s*\('
            ],
            'debug_mode': [
                r'debug\s*=\s*True',
                r'DEBUG\s*=\s*True',
                r'app\.run.*debug=True'
            ]
        }
        
        # CWE mappings
        self.cwe_mappings = {
            'sql_injection': 'CWE-89',
            'xss': 'CWE-79',
            'path_traversal': 'CWE-22',
            'command_injection': 'CWE-78',
            'weak_crypto': 'CWE-327',
            'hardcoded_secrets': 'CWE-798',
            'insecure_random': 'CWE-330',
            'debug_mode': 'CWE-489'
        }
    
    def scan_file(self, file_path: Path) -> List[SecurityVulnerability]:
        """Scan a single file for security vulnerabilities"""
        vulnerabilities = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                lines = content.split('\n')
            
            # Check each security pattern
            for pattern_type, patterns in self.security_patterns.items():
                for pattern in patterns:
                    matches = re.finditer(pattern, content, re.IGNORECASE | re.MULTILINE)
                    
                    for match in matches:
                        # Find line number
                        line_number = content[:match.start()].count('\n') + 1
                        
                        # Get code snippet
                        start_line = max(0, line_number - 2)
                        end_line = min(len(lines), line_number + 2)
                        code_snippet = '\n'.join(lines[start_line:end_line])
                        
                        # Determine severity
                        severity = self._get_severity(pattern_type)
                        
                        vulnerability = SecurityVulnerability(
                            severity=severity,
                            category=pattern_type,
                            title=self._get_title(pattern_type),
                            description=self._get_description(pattern_type),
                            file_path=str(file_path),
                            line_number=line_number,
                            code_snippet=code_snippet,
                            cwe_id=self.cwe_mappings.get(pattern_type, 'CWE-000'),
                            fix_suggestion=self._get_fix_suggestion(pattern_type),
                            fix_code=self._get_fix_code(pattern_type, match.group())
                        )
                        
                        vulnerabilities.append(vulnerability)
            
            # Additional AST-based analysis
            try:
                tree = ast.parse(content)
                ast_vulnerabilities = self._analyze_ast(tree, file_path)
                vulnerabilities.extend(ast_vulnerabilities)
            except:
                pass  # Skip files that can't be parsed
                
        except Exception as e:
            print(f"Error scanning {file_path}: {e}")
            
        return vulnerabilities
    
    def _analyze_ast(self, tree: ast.AST, file_path: Path) -> List[SecurityVulnerability]:
        """Analyze AST for security vulnerabilities"""
        vulnerabilities = []
        
        for node in ast.walk(tree):
            # Check for dangerous function calls
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    func_name = node.func.id
                    
                    # Check for eval usage
                    if func_name == 'eval':
                        vulnerabilities.append(SecurityVulnerability(
                            severity='critical',
                            category='code_injection',
                            title='Use of eval() function',
                            description='eval() can execute arbitrary code and is dangerous',
                            file_path=str(file_path),
                            line_number=node.lineno,
                            code_snippet=f'eval({ast.unparse(node.args[0]) if node.args else "..."})',
                            cwe_id='CWE-95',
                            fix_suggestion='Use safer alternatives like ast.literal_eval() or json.loads()',
                            fix_code='# Replace eval() with safer alternatives\nresult = ast.literal_eval(user_input)'
                        ))
                    
                    # Check for exec usage
                    elif func_name == 'exec':
                        vulnerabilities.append(SecurityVulnerability(
                            severity='critical',
                            category='code_injection',
                            title='Use of exec() function',
                            description='exec() can execute arbitrary code and is dangerous',
                            file_path=str(file_path),
                            line_number=node.lineno,
                            code_snippet=f'exec({ast.unparse(node.args[0]) if node.args else "..."})',
                            cwe_id='CWE-95',
                            fix_suggestion='Avoid using exec() or implement proper sandboxing',
                            fix_code='# Avoid exec() or use restricted execution environment'
                        ))
        
        return vulnerabilities
    
    def _get_severity(self, pattern_type: str) -> str:
        """Get severity level for vulnerability type"""
        severity_map = {
            'sql_injection': 'critical',
            'xss': 'high',
            'path_traversal': 'high',
            'command_injection': 'critical',
            'weak_crypto': 'high',
            'hardcoded_secrets': 'high',
            'insecure_random': 'medium',
            'debug_mode': 'medium',
            'code_injection': 'critical'
        }
        return severity_map.get(pattern_type, 'medium')
    
    def _get_title(self, pattern_type: str) -> str:
        """Get title for vulnerability type"""
        title_map = {
            'sql_injection': 'SQL Injection Vulnerability',
            'xss': 'Cross-Site Scripting (XSS)',
            'path_traversal': 'Path Traversal Vulnerability',
            'command_injection': 'Command Injection',
            'weak_crypto': 'Weak Cryptographic Algorithm',
            'hardcoded_secrets': 'Hardcoded Secret',
            'insecure_random': 'Insecure Random Number Generation',
            'debug_mode': 'Debug Mode Enabled',
            'code_injection': 'Code Injection Vulnerability'
        }
        return title_map.get(pattern_type, 'Security Vulnerability')
    
    def _get_description(self, pattern_type: str) -> str:
        """Get description for vulnerability type"""
        desc_map = {
            'sql_injection': 'SQL injection allows attackers to manipulate database queries',
            'xss': 'XSS allows attackers to inject malicious scripts into web pages',
            'path_traversal': 'Path traversal allows access to files outside intended directory',
            'command_injection': 'Command injection allows execution of arbitrary system commands',
            'weak_crypto': 'Weak cryptographic algorithms can be easily broken',
            'hardcoded_secrets': 'Hardcoded secrets can be easily discovered and exploited',
            'insecure_random': 'Insecure random number generation can be predicted',
            'debug_mode': 'Debug mode exposes sensitive information in production',
            'code_injection': 'Code injection allows execution of arbitrary code'
        }
        return desc_map.get(pattern_type, 'Security vulnerability detected')
    
    def _get_fix_suggestion(self, pattern_type: str) -> str:
        """Get fix suggestion for vulnerability type"""
        fix_map = {
            'sql_injection': 'Use parameterized queries or ORM',
            'xss': 'Sanitize user input and use proper output encoding',
            'path_traversal': 'Validate and sanitize file paths',
            'command_injection': 'Avoid shell commands or use proper escaping',
            'weak_crypto': 'Use strong cryptographic algorithms (AES, SHA-256)',
            'hardcoded_secrets': 'Use environment variables or secure secret management',
            'insecure_random': 'Use cryptographically secure random number generators',
            'debug_mode': 'Disable debug mode in production',
            'code_injection': 'Avoid dynamic code execution'
        }
        return fix_map.get(pattern_type, 'Implement proper security measures')
    
    def _get_fix_code(self, pattern_type: str, vulnerable_code: str) -> str:
        """Get fix code for vulnerability type"""
        if pattern_type == 'sql_injection':
            return '''
# Vulnerable code:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# Fixed code:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
'''
        elif pattern_type == 'weak_crypto':
            return '''
# Vulnerable code:
password_hash = hashlib.md5(password.encode()).hexdigest()

# Fixed code:
import bcrypt
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
'''
        elif pattern_type == 'hardcoded_secrets':
            return '''
# Vulnerable code:
SECRET_KEY = 'my-secret-key-123'

# Fixed code:
import os
SECRET_KEY = os.getenv('SECRET_KEY', secrets.token_hex(32))
'''
        elif pattern_type == 'insecure_random':
            return '''
# Vulnerable code:
import random
token = random.randint(1000, 9999)

# Fixed code:
import secrets
token = secrets.randbelow(9000) + 1000
'''
        elif pattern_type == 'debug_mode':
            return '''
# Vulnerable code:
app.run(debug=True)

# Fixed code:
app.run(debug=os.getenv('DEBUG', 'False').lower() == 'true')
'''
        else:
            return f'# Fix for {pattern_type} vulnerability\n# Implement proper security measures'
    
    def scan_dependencies(self) -> List[SecurityVulnerability]:
        """Scan for vulnerable dependencies"""
        vulnerabilities = []
        
        # Check requirements.txt
        requirements_file = self.project_path / "requirements.txt"
        if requirements_file.exists():
            try:
                with open(requirements_file, 'r') as f:
                    requirements = f.read()
                
                # Use safety to check for known vulnerabilities
                result = subprocess.run(['safety', 'check', '--json'], 
                                      capture_output=True, text=True, cwd=self.project_path)
                
                if result.returncode != 0:
                    try:
                        safety_data = json.loads(result.stdout)
                        for vuln in safety_data:
                            vulnerabilities.append(SecurityVulnerability(
                                severity='high',
                                category='vulnerable_dependency',
                                title=f'Vulnerable Dependency: {vuln.get("package_name", "Unknown")}',
                                description=vuln.get('advisory', 'Known security vulnerability'),
                                file_path=str(requirements_file),
                                line_number=0,
                                code_snippet=vuln.get('package_name', ''),
                                cwe_id='CWE-1104',
                                fix_suggestion='Update to a secure version',
                                fix_code=f'# Update {vuln.get("package_name", "package")} to version {vuln.get("safe_version", "latest")}'
                            ))
                    except:
                        pass
                        
            except Exception as e:
                print(f"Error scanning dependencies: {e}")
        
        return vulnerabilities
    
    def generate_security_fixes(self) -> List[SecurityFix]:
        """Generate security fixes for identified vulnerabilities"""
        fixes = []
        
        for vuln in self.vulnerabilities:
            if vuln.category == 'sql_injection':
                fixes.append(SecurityFix(
                    vulnerability_id=vuln.cwe_id,
                    fix_type='code_change',
                    description='Implement parameterized queries',
                    implementation='''
# Replace string formatting with parameterized queries
# Before:
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# After:
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
''',
                    testing_notes='Test with malicious input to ensure SQL injection is prevented'
                ))
            
            elif vuln.category == 'weak_crypto':
                fixes.append(SecurityFix(
                    vulnerability_id=vuln.cwe_id,
                    fix_type='code_change',
                    description='Replace weak cryptographic algorithms',
                    implementation='''
# Install bcrypt: pip install bcrypt
import bcrypt

# Before:
password_hash = hashlib.md5(password.encode()).hexdigest()

# After:
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# For verification:
bcrypt.checkpw(password.encode('utf-8'), stored_hash)
''',
                    testing_notes='Test password hashing and verification with various inputs'
                ))
            
            elif vuln.category == 'hardcoded_secrets':
                fixes.append(SecurityFix(
                    vulnerability_id=vuln.cwe_id,
                    fix_type='configuration',
                    description='Move secrets to environment variables',
                    implementation='''
# Create .env file:
SECRET_KEY=your-secret-key-here
DATABASE_URL=your-database-url-here

# In code:
import os
from dotenv import load_dotenv

load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY')
DATABASE_URL = os.getenv('DATABASE_URL')
''',
                    testing_notes='Verify secrets are loaded from environment variables'
                ))
        
        return fixes
    
    def generate_security_report(self) -> str:
        """Generate comprehensive security report"""
        fixes = self.generate_security_fixes()
        
        # Calculate summary statistics
        total_vulns = len(self.vulnerabilities)
        critical_vulns = len([v for v in self.vulnerabilities if v.severity == 'critical'])
        high_vulns = len([v for v in self.vulnerabilities if v.severity == 'high'])
        medium_vulns = len([v for v in self.vulnerabilities if v.severity == 'medium'])
        low_vulns = len([v for v in self.vulnerabilities if v.severity == 'low'])
        
        report = f"""
# Security Vulnerability Report

## Executive Summary
This report identifies security vulnerabilities in the codebase and provides recommendations for remediation.

## Vulnerability Summary
- **Total Vulnerabilities**: {total_vulns}
- **Critical**: {critical_vulns}
- **High**: {high_vulns}
- **Medium**: {medium_vulns}
- **Low**: {low_vulns}

## Critical Vulnerabilities ({critical_vulns})
"""
        for vuln in self.vulnerabilities:
            if vuln.severity == 'critical':
                report += f"""
### {vuln.title}
- **File**: {vuln.file_path}:{vuln.line_number}
- **CWE**: {vuln.cwe_id}
- **Description**: {vuln.description}

**Vulnerable Code:**
```python
{vuln.code_snippet}
```

**Fix Suggestion**: {vuln.fix_suggestion}

**Fixed Code:**
```python
{vuln.fix_code}
```
"""

        report += f"""
## High Priority Vulnerabilities ({high_vulns})
"""
        for vuln in self.vulnerabilities:
            if vuln.severity == 'high':
                report += f"""
### {vuln.title}
- **File**: {vuln.file_path}:{vuln.line_number}
- **CWE**: {vuln.cwe_id}
- **Description**: {vuln.description}

**Fix Suggestion**: {vuln.fix_suggestion}
"""

        report += f"""
## Security Fixes

### Recommended Fixes ({len(fixes)})
"""
        for fix in fixes:
            report += f"""
#### {fix.description}
- **Type**: {fix.fix_type}
- **CWE**: {fix.vulnerability_id}

**Implementation:**
```python
{fix.implementation}
```

**Testing Notes**: {fix.testing_notes}
"""

        report += """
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
"""
        return report
    
    def run_security_scan(self) -> Dict[str, Any]:
        """Run complete security scan"""
        print("🔒 Starting Security Scan...")
        
        # Scan all Python files
        print("📁 Scanning Python files...")
        for py_file in self.project_path.rglob("*.py"):
            file_vulns = self.scan_file(py_file)
            self.vulnerabilities.extend(file_vulns)
        
        # Scan dependencies
        print("📦 Scanning dependencies...")
        dep_vulns = self.scan_dependencies()
        self.vulnerabilities.extend(dep_vulns)
        
        # Generate fixes
        print("🔧 Generating security fixes...")
        self.fixes = self.generate_security_fixes()
        
        # Generate report
        print("📄 Generating security report...")
        report_content = self.generate_security_report()
        
        # Save report
        report_path = Path("reports") / "security_report.md"
        report_path.parent.mkdir(exist_ok=True)
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        return {
            'vulnerabilities': [asdict(v) for v in self.vulnerabilities],
            'fixes': [asdict(f) for f in self.fixes],
            'summary': {
                'total': len(self.vulnerabilities),
                'critical': len([v for v in self.vulnerabilities if v.severity == 'critical']),
                'high': len([v for v in self.vulnerabilities if v.severity == 'high']),
                'medium': len([v for v in self.vulnerabilities if v.severity == 'medium']),
                'low': len([v for v in self.vulnerabilities if v.severity == 'low'])
            },
            'report_path': str(report_path)
        }

def main():
    """Main function to run security scan"""
    print("🛡️  Starting Security Vulnerability Scan...")
    
    scanner = SecurityScanner(".")
    results = scanner.run_security_scan()
    
    print("✅ Security scan completed!")
    print(f"🔍 Total vulnerabilities found: {results['summary']['total']}")
    print(f"🚨 Critical: {results['summary']['critical']}")
    print(f"⚠️  High: {results['summary']['high']}")
    print(f"📊 Medium: {results['summary']['medium']}")
    print(f"ℹ️  Low: {results['summary']['low']}")
    print(f"🔧 Fixes generated: {len(results['fixes'])}")
    print(f"📄 Report saved: {results['report_path']}")

if __name__ == "__main__":
    main()
