#!/usr/bin/env python3
"""
Code Complexity Reduction Tool
Analyzes and reduces code complexity through refactoring suggestions
"""

import ast
import re
import json
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict
import radon.complexity as radon_cc
import radon.metrics as radon_metrics
from radon.visitors import ComplexityVisitor

@dataclass
class ComplexityIssue:
    """Represents a complexity issue"""
    severity: str  # critical, high, medium, low
    type: str  # cyclomatic, cognitive, maintainability
    description: str
    file_path: str
    line_number: int
    function_name: str
    complexity_score: float
    suggestion: str
    refactored_code: str

@dataclass
class RefactoringSuggestion:
    """Represents a refactoring suggestion"""
    issue_id: str
    refactoring_type: str  # extract_method, simplify_condition, reduce_nesting, etc.
    description: str
    before_code: str
    after_code: str
    benefits: List[str]
    effort: str  # low, medium, high

class ComplexityReducer:
    """Reduces code complexity through analysis and refactoring suggestions"""
    
    def __init__(self, project_path: str):
        self.project_path = Path(project_path)
        self.complexity_issues: List[ComplexityIssue] = []
        self.refactoring_suggestions: List[RefactoringSuggestion] = []
        
    def analyze_cyclomatic_complexity(self) -> List[ComplexityIssue]:
        """Analyze cyclomatic complexity of functions"""
        issues = []
        
        for py_file in self.project_path.rglob("*.py"):
            if py_file.name == "__init__.py":
                continue
                
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Use radon to calculate complexity
                visitor = ComplexityVisitor.from_code(content)
                
                for function in visitor.functions:
                    complexity = function.complexity
                    
                    if complexity > 10:  # High complexity threshold
                        severity = "critical" if complexity > 20 else "high"
                        
                        # Generate refactoring suggestion
                        suggestion = self._generate_complexity_suggestion(function, complexity)
                        refactored_code = self._generate_refactored_code(function, content)
                        
                        issue = ComplexityIssue(
                            severity=severity,
                            type="cyclomatic",
                            description=f"High cyclomatic complexity: {complexity}",
                            file_path=str(py_file),
                            line_number=function.lineno,
                            function_name=function.name,
                            complexity_score=complexity,
                            suggestion=suggestion,
                            refactored_code=refactored_code
                        )
                        
                        issues.append(issue)
                        
            except Exception as e:
                print(f"Error analyzing complexity in {py_file}: {e}")
        
        return issues
    
    def analyze_cognitive_complexity(self) -> List[ComplexityIssue]:
        """Analyze cognitive complexity"""
        issues = []
        
        for py_file in self.project_path.rglob("*.py"):
            if py_file.name == "__init__.py":
                continue
                
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                tree = ast.parse(content)
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        cognitive_complexity = self._calculate_cognitive_complexity(node)
                        
                        if cognitive_complexity > 15:  # High cognitive complexity threshold
                            severity = "critical" if cognitive_complexity > 25 else "high"
                            
                            suggestion = self._generate_cognitive_suggestion(node, cognitive_complexity)
                            refactored_code = self._generate_cognitive_refactor(node, content)
                            
                            issue = ComplexityIssue(
                                severity=severity,
                                type="cognitive",
                                description=f"High cognitive complexity: {cognitive_complexity}",
                                file_path=str(py_file),
                                line_number=node.lineno,
                                function_name=node.name,
                                complexity_score=cognitive_complexity,
                                suggestion=suggestion,
                                refactored_code=refactored_code
                            )
                            
                            issues.append(issue)
                            
            except Exception as e:
                print(f"Error analyzing cognitive complexity in {py_file}: {e}")
        
        return issues
    
    def _calculate_cognitive_complexity(self, node: ast.FunctionDef) -> int:
        """Calculate cognitive complexity of a function"""
        complexity = 0
        
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.While, ast.For, ast.AsyncFor)):
                complexity += 1
                
                # Nested conditions add more complexity
                for nested in ast.walk(child):
                    if isinstance(nested, (ast.If, ast.While, ast.For, ast.AsyncFor)):
                        if nested != child:
                            complexity += 1
            
            elif isinstance(child, ast.ExceptHandler):
                complexity += 1
            
            elif isinstance(child, (ast.And, ast.Or)):
                complexity += 1
            
            elif isinstance(child, ast.BoolOp):
                complexity += len(child.values) - 1
        
        return complexity
    
    def analyze_nested_structures(self) -> List[ComplexityIssue]:
        """Analyze deeply nested structures"""
        issues = []
        
        for py_file in self.project_path.rglob("*.py"):
            if py_file.name == "__init__.py":
                continue
                
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                tree = ast.parse(content)
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        max_nesting = self._calculate_max_nesting(node)
                        
                        if max_nesting > 4:  # Deep nesting threshold
                            severity = "high" if max_nesting > 6 else "medium"
                            
                            suggestion = self._generate_nesting_suggestion(node, max_nesting)
                            refactored_code = self._generate_nesting_refactor(node, content)
                            
                            issue = ComplexityIssue(
                                severity=severity,
                                type="nesting",
                                description=f"Deep nesting: {max_nesting} levels",
                                file_path=str(py_file),
                                line_number=node.lineno,
                                function_name=node.name,
                                complexity_score=max_nesting,
                                suggestion=suggestion,
                                refactored_code=refactored_code
                            )
                            
                            issues.append(issue)
                            
            except Exception as e:
                print(f"Error analyzing nesting in {py_file}: {e}")
        
        return issues
    
    def _calculate_max_nesting(self, node: ast.FunctionDef) -> int:
        """Calculate maximum nesting level in a function"""
        max_nesting = 0
        
        def visit_node(n, level=0):
            nonlocal max_nesting
            max_nesting = max(max_nesting, level)
            
            for child in ast.iter_child_nodes(n):
                if isinstance(child, (ast.If, ast.While, ast.For, ast.AsyncFor, ast.Try)):
                    visit_node(child, level + 1)
                else:
                    visit_node(child, level)
        
        visit_node(node)
        return max_nesting
    
    def analyze_long_functions(self) -> List[ComplexityIssue]:
        """Analyze functions that are too long"""
        issues = []
        
        for py_file in self.project_path.rglob("*.py"):
            if py_file.name == "__init__.py":
                continue
                
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    lines = content.split('\n')
                
                tree = ast.parse(content)
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        # Calculate function length
                        start_line = node.lineno
                        end_line = node.end_lineno or start_line
                        function_length = end_line - start_line + 1
                        
                        if function_length > 50:  # Long function threshold
                            severity = "high" if function_length > 100 else "medium"
                            
                            # Extract function code
                            function_code = '\n'.join(lines[start_line-1:end_line])
                            
                            suggestion = self._generate_length_suggestion(node, function_length)
                            refactored_code = self._generate_length_refactor(node, function_code)
                            
                            issue = ComplexityIssue(
                                severity=severity,
                                type="length",
                                description=f"Long function: {function_length} lines",
                                file_path=str(py_file),
                                line_number=node.lineno,
                                function_name=node.name,
                                complexity_score=function_length,
                                suggestion=suggestion,
                                refactored_code=refactored_code
                            )
                            
                            issues.append(issue)
                            
            except Exception as e:
                print(f"Error analyzing function length in {py_file}: {e}")
        
        return issues
    
    def analyze_duplicate_code(self) -> List[ComplexityIssue]:
        """Analyze duplicate code patterns"""
        issues = []
        
        # Simple duplicate detection based on function similarity
        functions_by_signature = {}
        
        for py_file in self.project_path.rglob("*.py"):
            if py_file.name == "__init__.py":
                continue
                
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                tree = ast.parse(content)
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        # Create a signature for the function
                        signature = self._create_function_signature(node)
                        
                        if signature in functions_by_signature:
                            # Found duplicate
                            original = functions_by_signature[signature]
                            
                            issue = ComplexityIssue(
                                severity="medium",
                                type="duplicate",
                                description=f"Duplicate code detected with {original['function_name']} in {original['file_path']}",
                                file_path=str(py_file),
                                line_number=node.lineno,
                                function_name=node.name,
                                complexity_score=1.0,
                                suggestion="Extract common functionality into a shared function or class",
                                refactored_code=self._generate_duplicate_refactor(node, original)
                            )
                            
                            issues.append(issue)
                        else:
                            functions_by_signature[signature] = {
                                'function_name': node.name,
                                'file_path': str(py_file),
                                'line_number': node.lineno
                            }
                            
            except Exception as e:
                print(f"Error analyzing duplicates in {py_file}: {e}")
        
        return issues
    
    def _create_function_signature(self, node: ast.FunctionDef) -> str:
        """Create a signature for function comparison"""
        # Simplified signature based on function structure
        signature_parts = []
        
        # Add parameter count
        signature_parts.append(f"params:{len(node.args.args)}")
        
        # Add control structure count
        control_structures = 0
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.While, ast.For, ast.AsyncFor)):
                control_structures += 1
        signature_parts.append(f"controls:{control_structures}")
        
        # Add return statement count
        returns = len([n for n in ast.walk(node) if isinstance(n, ast.Return)])
        signature_parts.append(f"returns:{returns}")
        
        return "|".join(signature_parts)
    
    def _generate_complexity_suggestion(self, function, complexity: int) -> str:
        """Generate suggestion for high cyclomatic complexity"""
        if complexity > 20:
            return "Break this function into smaller functions. Consider using strategy pattern or command pattern."
        elif complexity > 15:
            return "Extract some conditional logic into separate methods. Use early returns to reduce nesting."
        else:
            return "Consider simplifying conditional logic and extracting helper methods."
    
    def _generate_refactored_code(self, function, original_content: str) -> str:
        """Generate refactored code for high complexity function"""
        return f"""
# Original function with complexity {function.complexity}
# Refactored version:

def {function.name}_refactored(self, *args, **kwargs):
    # Extract validation logic
    if not self._validate_inputs(*args, **kwargs):
        return self._handle_validation_error()
    
    # Extract business logic
    result = self._process_business_logic(*args, **kwargs)
    
    # Extract response formatting
    return self._format_response(result)

def _validate_inputs(self, *args, **kwargs):
    # Validation logic here
    return True

def _process_business_logic(self, *args, **kwargs):
    # Main business logic here
    return {}

def _format_response(self, result):
    # Response formatting here
    return result

def _handle_validation_error(self):
    # Error handling here
    return {"error": "Validation failed"}
"""
    
    def _generate_cognitive_suggestion(self, node: ast.FunctionDef, complexity: int) -> str:
        """Generate suggestion for high cognitive complexity"""
        return "Simplify the logic flow. Consider using guard clauses, extracting methods, and reducing nested conditions."
    
    def _generate_cognitive_refactor(self, node: ast.FunctionDef, content: str) -> str:
        """Generate refactored code for high cognitive complexity"""
        return f"""
# Original function with cognitive complexity
# Refactored version using guard clauses and extracted methods:

def {node.name}_refactored(self, *args, **kwargs):
    # Early returns for error cases
    if not self._is_valid_request(*args, **kwargs):
        return self._create_error_response("Invalid request")
    
    if not self._has_permission(*args, **kwargs):
        return self._create_error_response("Permission denied")
    
    # Main logic with reduced nesting
    try:
        result = self._execute_main_logic(*args, **kwargs)
        return self._create_success_response(result)
    except Exception as e:
        return self._create_error_response(str(e))
"""
    
    def _generate_nesting_suggestion(self, node: ast.FunctionDef, max_nesting: int) -> str:
        """Generate suggestion for deep nesting"""
        return "Reduce nesting by using early returns, extracting methods, and flattening conditional structures."
    
    def _generate_nesting_refactor(self, node: ast.FunctionDef, content: str) -> str:
        """Generate refactored code for deep nesting"""
        return f"""
# Original function with {max_nesting} levels of nesting
# Refactored version with reduced nesting:

def {node.name}_refactored(self, *args, **kwargs):
    # Use guard clauses to reduce nesting
    if not self._precondition_check(*args, **kwargs):
        return self._handle_precondition_failure()
    
    # Extract nested logic into separate methods
    data = self._prepare_data(*args, **kwargs)
    result = self._process_data(data)
    
    return self._finalize_result(result)

def _precondition_check(self, *args, **kwargs):
    # Precondition validation
    return True

def _prepare_data(self, *args, **kwargs):
    # Data preparation logic
    return {}

def _process_data(self, data):
    # Data processing logic
    return data

def _finalize_result(self, result):
    # Result finalization
    return result
"""
    
    def _generate_length_suggestion(self, node: ast.FunctionDef, length: int) -> str:
        """Generate suggestion for long functions"""
        return f"Break this {length}-line function into smaller, focused functions. Each function should have a single responsibility."
    
    def _generate_length_refactor(self, node: ast.FunctionDef, function_code: str) -> str:
        """Generate refactored code for long functions"""
        return f"""
# Original {len(function_code.split())} line function
# Refactored version split into smaller functions:

def {node.name}_refactored(self, *args, **kwargs):
    # Main orchestration function
    input_data = self._parse_input(*args, **kwargs)
    processed_data = self._process_input(input_data)
    result = self._generate_output(processed_data)
    return self._format_result(result)

def _parse_input(self, *args, **kwargs):
    # Input parsing logic
    return {{}}

def _process_input(self, data):
    # Input processing logic
    return data

def _generate_output(self, data):
    # Output generation logic
    return data

def _format_result(self, result):
    # Result formatting logic
    return result
"""
    
    def _generate_duplicate_refactor(self, node: ast.FunctionDef, original: Dict[str, Any]) -> str:
        """Generate refactored code for duplicate functions"""
        return f"""
# Duplicate function detected
# Extract common functionality:

class CommonFunctionality:
    @staticmethod
    def shared_method(param1, param2):
        # Common logic here
        return result

# Original functions can now use:
def {node.name}(self, *args, **kwargs):
    return CommonFunctionality.shared_method(*args, **kwargs)
"""
    
    def generate_refactoring_suggestions(self) -> List[RefactoringSuggestion]:
        """Generate comprehensive refactoring suggestions"""
        suggestions = []
        
        for issue in self.complexity_issues:
            if issue.type == "cyclomatic":
                suggestions.append(RefactoringSuggestion(
                    issue_id=f"cc_{issue.function_name}",
                    refactoring_type="extract_method",
                    description=f"Extract methods from {issue.function_name} to reduce complexity",
                    before_code=f"Function with complexity {issue.complexity_score}",
                    after_code=issue.refactored_code,
                    benefits=["Reduced complexity", "Better testability", "Improved readability"],
                    effort="medium"
                ))
            
            elif issue.type == "cognitive":
                suggestions.append(RefactoringSuggestion(
                    issue_id=f"cog_{issue.function_name}",
                    refactoring_type="simplify_condition",
                    description=f"Simplify conditions in {issue.function_name}",
                    before_code=f"Function with cognitive complexity {issue.complexity_score}",
                    after_code=issue.refactored_code,
                    benefits=["Easier to understand", "Reduced mental load", "Better maintainability"],
                    effort="low"
                ))
            
            elif issue.type == "nesting":
                suggestions.append(RefactoringSuggestion(
                    issue_id=f"nest_{issue.function_name}",
                    refactoring_type="reduce_nesting",
                    description=f"Reduce nesting in {issue.function_name}",
                    before_code=f"Function with {issue.complexity_score} levels of nesting",
                    after_code=issue.refactored_code,
                    benefits=["Improved readability", "Easier debugging", "Better flow"],
                    effort="medium"
                ))
            
            elif issue.type == "length":
                suggestions.append(RefactoringSuggestion(
                    issue_id=f"len_{issue.function_name}",
                    refactoring_type="extract_method",
                    description=f"Split long function {issue.function_name}",
                    before_code=f"Function with {issue.complexity_score} lines",
                    after_code=issue.refactored_code,
                    benefits=["Single responsibility", "Better testability", "Improved maintainability"],
                    effort="high"
                ))
            
            elif issue.type == "duplicate":
                suggestions.append(RefactoringSuggestion(
                    issue_id=f"dup_{issue.function_name}",
                    refactoring_type="extract_common",
                    description=f"Extract common functionality from {issue.function_name}",
                    before_code="Duplicate code detected",
                    after_code=issue.refactored_code,
                    benefits=["DRY principle", "Reduced maintenance", "Consistent behavior"],
                    effort="medium"
                ))
        
        return suggestions
    
    def generate_complexity_report(self) -> str:
        """Generate comprehensive complexity analysis report"""
        suggestions = self.generate_refactoring_suggestions()
        
        # Calculate summary statistics
        total_issues = len(self.complexity_issues)
        critical_issues = len([i for i in self.complexity_issues if i.severity == "critical"])
        high_issues = len([i for i in self.complexity_issues if i.severity == "high"])
        medium_issues = len([i for i in self.complexity_issues if i.severity == "medium"])
        low_issues = len([i for i in self.complexity_issues if i.severity == "low"])
        
        # Group by type
        by_type = {}
        for issue in self.complexity_issues:
            if issue.type not in by_type:
                by_type[issue.type] = []
            by_type[issue.type].append(issue)
        
        report = f"""
# Code Complexity Analysis Report

## Executive Summary
This report analyzes code complexity and provides refactoring suggestions to improve maintainability and readability.

## Complexity Issues Summary
- **Total Issues**: {total_issues}
- **Critical**: {critical_issues}
- **High**: {high_issues}
- **Medium**: {medium_issues}
- **Low**: {low_issues}

## Issues by Type
"""
        
        for issue_type, issues in by_type.items():
            report += f"""
### {issue_type.title()} Issues ({len(issues)})
"""
            for issue in issues:
                report += f"""
#### {issue.function_name} in {issue.file_path}:{issue.line_number}
- **Severity**: {issue.severity.title()}
- **Score**: {issue.complexity_score}
- **Description**: {issue.description}
- **Suggestion**: {issue.suggestion}

**Refactored Code:**
```python
{issue.refactored_code}
```
"""
        
        report += f"""
## Refactoring Suggestions ({len(suggestions)})

### High Priority Refactorings
"""
        
        high_priority = [s for s in suggestions if s.effort in ["low", "medium"]]
        for suggestion in high_priority[:10]:  # Top 10
            report += f"""
#### {suggestion.description}
- **Type**: {suggestion.refactoring_type}
- **Effort**: {suggestion.effort.title()}
- **Benefits**: {', '.join(suggestion.benefits)}

**Before:**
```python
{suggestion.before_code}
```

**After:**
```python
{suggestion.after_code}
```
"""
        
        report += """
## Complexity Reduction Best Practices

### 1. Function Design
- **Single Responsibility**: Each function should do one thing well
- **Small Functions**: Keep functions under 20-30 lines
- **Clear Names**: Use descriptive function and variable names
- **Minimal Parameters**: Limit function parameters to 3-4

### 2. Control Flow
- **Early Returns**: Use guard clauses to reduce nesting
- **Avoid Deep Nesting**: Limit nesting to 3-4 levels
- **Simplify Conditions**: Break complex conditions into variables
- **Use Switch Statements**: For multiple conditions

### 3. Code Organization
- **Extract Methods**: Break large functions into smaller ones
- **Extract Classes**: Group related functionality
- **Use Design Patterns**: Apply appropriate patterns
- **Eliminate Duplication**: Follow DRY principle

### 4. Testing
- **Unit Tests**: Test each function independently
- **Integration Tests**: Test function interactions
- **Edge Cases**: Test boundary conditions
- **Mock Dependencies**: Isolate units under test

## Implementation Roadmap

### Phase 1: Critical Issues (Week 1)
1. Fix all critical complexity issues
2. Address functions with complexity > 20
3. Reduce nesting levels > 6

### Phase 2: High Priority (Week 2-3)
1. Refactor high complexity functions
2. Extract long functions
3. Eliminate duplicate code

### Phase 3: Medium Priority (Week 4-6)
1. Simplify cognitive complexity
2. Improve code organization
3. Add comprehensive tests

### Phase 4: Continuous Improvement (Ongoing)
1. Regular complexity reviews
2. Automated complexity monitoring
3. Team training on complexity reduction

## Tools and Metrics

### Complexity Metrics
- **Cyclomatic Complexity**: Measures decision points
- **Cognitive Complexity**: Measures mental effort
- **Maintainability Index**: Overall code quality
- **Technical Debt Ratio**: Cost of complexity

### Recommended Tools
- **Radon**: Python complexity analysis
- **SonarQube**: Comprehensive code analysis
- **CodeClimate**: Automated code review
- **Pylint**: Static code analysis

## Conclusion

Reducing code complexity is essential for maintainable, readable, and testable code. Focus on the highest impact refactorings first and establish practices to prevent complexity from accumulating.

## Next Steps
1. Prioritize refactoring by severity and impact
2. Create refactoring timeline
3. Implement complexity monitoring
4. Train team on complexity reduction techniques
5. Establish code review guidelines
"""
        return report
    
    def run_complexity_analysis(self) -> Dict[str, Any]:
        """Run complete complexity analysis"""
        print("🧮 Starting Complexity Analysis...")
        
        # Run all complexity analyses
        print("📊 Analyzing cyclomatic complexity...")
        cc_issues = self.analyze_cyclomatic_complexity()
        self.complexity_issues.extend(cc_issues)
        
        print("🧠 Analyzing cognitive complexity...")
        cog_issues = self.analyze_cognitive_complexity()
        self.complexity_issues.extend(cog_issues)
        
        print("🏗️ Analyzing nested structures...")
        nest_issues = self.analyze_nested_structures()
        self.complexity_issues.extend(nest_issues)
        
        print("📏 Analyzing long functions...")
        length_issues = self.analyze_long_functions()
        self.complexity_issues.extend(length_issues)
        
        print("🔄 Analyzing duplicate code...")
        dup_issues = self.analyze_duplicate_code()
        self.complexity_issues.extend(dup_issues)
        
        # Generate suggestions
        print("💡 Generating refactoring suggestions...")
        self.refactoring_suggestions = self.generate_refactoring_suggestions()
        
        # Generate report
        print("📄 Generating complexity report...")
        report_content = self.generate_complexity_report()
        
        # Save report
        report_path = Path("reports") / "complexity_analysis.md"
        report_path.parent.mkdir(exist_ok=True)
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        return {
            'issues': [asdict(issue) for issue in self.complexity_issues],
            'suggestions': [asdict(suggestion) for suggestion in self.refactoring_suggestions],
            'summary': {
                'total_issues': len(self.complexity_issues),
                'critical': len([i for i in self.complexity_issues if i.severity == "critical"]),
                'high': len([i for i in self.complexity_issues if i.severity == "high"]),
                'medium': len([i for i in self.complexity_issues if i.severity == "medium"]),
                'low': len([i for i in self.complexity_issues if i.severity == "low"])
            },
            'report_path': str(report_path)
        }

def main():
    """Main function to run complexity analysis"""
    print("🧮 Starting Code Complexity Reduction Analysis...")
    
    reducer = ComplexityReducer(".")
    results = reducer.run_complexity_analysis()
    
    print("✅ Complexity analysis completed!")
    print(f"📊 Total issues found: {results['summary']['total_issues']}")
    print(f"🚨 Critical: {results['summary']['critical']}")
    print(f"⚠️  High: {results['summary']['high']}")
    print(f"📊 Medium: {results['summary']['medium']}")
    print(f"ℹ️  Low: {results['summary']['low']}")
    print(f"💡 Refactoring suggestions: {len(results['suggestions'])}")
    print(f"📄 Report saved: {results['report_path']}")

if __name__ == "__main__":
    main()
