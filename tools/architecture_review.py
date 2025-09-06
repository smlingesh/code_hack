#!/usr/bin/env python3
"""
Architecture Review Tool
Analyzes code architecture and provides recommendations
"""

import ast
import os
import json
import networkx as nx
from pathlib import Path
from typing import Dict, List, Any, Set, Tuple
from dataclasses import dataclass, asdict
import matplotlib.pyplot as plt
import seaborn as sns

@dataclass
class ArchitectureIssue:
    """Represents an architecture issue"""
    severity: str  # critical, high, medium, low
    category: str  # coupling, cohesion, complexity, patterns
    description: str
    file_path: str
    line_number: int
    recommendation: str

@dataclass
class ArchitectureMetrics:
    """Architecture quality metrics"""
    cyclomatic_complexity: float
    coupling_degree: float
    cohesion_score: float
    maintainability_index: float
    technical_debt_ratio: float

class ArchitectureAnalyzer:
    """Analyzes code architecture and provides insights"""
    
    def __init__(self, project_path: str):
        self.project_path = Path(project_path)
        self.dependency_graph = nx.DiGraph()
        self.issues: List[ArchitectureIssue] = []
        self.metrics: Dict[str, ArchitectureMetrics] = {}
        
    def analyze_dependencies(self) -> Dict[str, Any]:
        """Analyze module dependencies"""
        dependencies = {
            'modules': set(),
            'imports': {},
            'circular_dependencies': [],
            'coupling_issues': []
        }
        
        for py_file in self.project_path.rglob("*.py"):
            if py_file.name == "__init__.py":
                continue
                
            module_name = str(py_file.relative_to(self.project_path)).replace("/", ".").replace(".py", "")
            dependencies['modules'].add(module_name)
            
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                tree = ast.parse(content)
                imports = []
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        for alias in node.names:
                            imports.append(alias.name.split('.')[0])
                    elif isinstance(node, ast.ImportFrom):
                        if node.module:
                            imports.append(node.module.split('.')[0])
                
                dependencies['imports'][module_name] = imports
                
                # Add to dependency graph
                for imp in imports:
                    if imp in dependencies['modules']:
                        self.dependency_graph.add_edge(module_name, imp)
                        
            except Exception as e:
                print(f"Error analyzing {py_file}: {e}")
        
        # Detect circular dependencies
        try:
            cycles = list(nx.simple_cycles(self.dependency_graph))
            dependencies['circular_dependencies'] = cycles
        except:
            pass
            
        return dependencies
    
    def calculate_cyclomatic_complexity(self, file_path: Path) -> int:
        """Calculate cyclomatic complexity of a file"""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        try:
            tree = ast.parse(content)
            complexity = 1  # Base complexity
            
            for node in ast.walk(tree):
                if isinstance(node, (ast.If, ast.While, ast.For, ast.AsyncFor)):
                    complexity += 1
                elif isinstance(node, ast.ExceptHandler):
                    complexity += 1
                elif isinstance(node, (ast.And, ast.Or)):
                    complexity += 1
                    
            return complexity
        except:
            return 1
    
    def analyze_coupling(self) -> List[ArchitectureIssue]:
        """Analyze coupling issues"""
        issues = []
        
        for py_file in self.project_path.rglob("*.py"):
            if py_file.name == "__init__.py":
                continue
                
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                tree = ast.parse(content)
                
                # Check for high coupling indicators
                import_count = len([node for node in ast.walk(tree) if isinstance(node, (ast.Import, ast.ImportFrom))])
                
                if import_count > 10:
                    issues.append(ArchitectureIssue(
                        severity="medium",
                        category="coupling",
                        description=f"High number of imports ({import_count})",
                        file_path=str(py_file),
                        line_number=0,
                        recommendation="Consider breaking down into smaller modules"
                    ))
                
                # Check for global variables
                global_vars = [node for node in ast.walk(tree) if isinstance(node, ast.Global)]
                if global_vars:
                    issues.append(ArchitectureIssue(
                        severity="high",
                        category="coupling",
                        description=f"Global variables found ({len(global_vars)})",
                        file_path=str(py_file),
                        line_number=global_vars[0].lineno,
                        recommendation="Replace global variables with dependency injection"
                    ))
                    
            except Exception as e:
                print(f"Error analyzing coupling in {py_file}: {e}")
                
        return issues
    
    def analyze_cohesion(self) -> List[ArchitectureIssue]:
        """Analyze cohesion issues"""
        issues = []
        
        for py_file in self.project_path.rglob("*.py"):
            if py_file.name == "__init__.py":
                continue
                
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                tree = ast.parse(content)
                
                # Check for large classes/functions
                for node in ast.walk(tree):
                    if isinstance(node, ast.ClassDef):
                        if len(node.body) > 20:
                            issues.append(ArchitectureIssue(
                                severity="medium",
                                category="cohesion",
                                description=f"Large class with {len(node.body)} methods",
                                file_path=str(py_file),
                                line_number=node.lineno,
                                recommendation="Split into smaller, focused classes"
                            ))
                    
                    elif isinstance(node, ast.FunctionDef):
                        if len(node.body) > 30:
                            issues.append(ArchitectureIssue(
                                severity="medium",
                                category="cohesion",
                                description=f"Large function with {len(node.body)} lines",
                                file_path=str(py_file),
                                line_number=node.lineno,
                                recommendation="Break down into smaller functions"
                            ))
                            
            except Exception as e:
                print(f"Error analyzing cohesion in {py_file}: {e}")
                
        return issues
    
    def analyze_design_patterns(self) -> List[ArchitectureIssue]:
        """Analyze design pattern usage and violations"""
        issues = []
        
        for py_file in self.project_path.rglob("*.py"):
            if py_file.name == "__init__.py":
                continue
                
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                # Check for singleton pattern violations
                if 'global ' in content and 'class ' in content:
                    issues.append(ArchitectureIssue(
                        severity="low",
                        category="patterns",
                        description="Potential singleton pattern with global variables",
                        file_path=str(py_file),
                        line_number=0,
                        recommendation="Consider using proper singleton pattern or dependency injection"
                    ))
                
                # Check for factory pattern opportunities
                if 'if ' in content and 'new ' in content.lower():
                    issues.append(ArchitectureIssue(
                        severity="low",
                        category="patterns",
                        description="Potential factory pattern opportunity",
                        file_path=str(py_file),
                        line_number=0,
                        recommendation="Consider implementing factory pattern for object creation"
                    ))
                    
            except Exception as e:
                print(f"Error analyzing patterns in {py_file}: {e}")
                
        return issues
    
    def calculate_metrics(self) -> Dict[str, ArchitectureMetrics]:
        """Calculate architecture quality metrics"""
        metrics = {}
        
        for py_file in self.project_path.rglob("*.py"):
            if py_file.name == "__init__.py":
                continue
                
            module_name = str(py_file.relative_to(self.project_path)).replace("/", ".").replace(".py", "")
            
            # Cyclomatic complexity
            complexity = self.calculate_cyclomatic_complexity(py_file)
            
            # Coupling degree (number of imports)
            with open(py_file, 'r', encoding='utf-8') as f:
                content = f.read()
            import_count = content.count('import ') + content.count('from ')
            
            # Cohesion score (based on function/class ratio)
            try:
                tree = ast.parse(content)
                functions = len([node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)])
                classes = len([node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)])
                cohesion_score = functions / max(classes, 1) if classes > 0 else functions
            except:
                cohesion_score = 0
            
            # Maintainability index (simplified)
            maintainability_index = max(0, 100 - (complexity * 2) - (import_count * 0.5))
            
            # Technical debt ratio
            technical_debt_ratio = min(1.0, (complexity - 10) / 20 + (import_count - 5) / 10)
            
            metrics[module_name] = ArchitectureMetrics(
                cyclomatic_complexity=complexity,
                coupling_degree=import_count,
                cohesion_score=cohesion_score,
                maintainability_index=maintainability_index,
                technical_debt_ratio=technical_debt_ratio
            )
            
        return metrics
    
    def generate_architecture_diagram(self) -> str:
        """Generate architecture diagram"""
        try:
            plt.figure(figsize=(12, 8))
            
            # Create a layout for the dependency graph
            pos = nx.spring_layout(self.dependency_graph, k=1, iterations=50)
            
            # Draw nodes
            nx.draw_networkx_nodes(self.dependency_graph, pos, 
                                 node_color='lightblue', 
                                 node_size=1000, 
                                 alpha=0.7)
            
            # Draw edges
            nx.draw_networkx_edges(self.dependency_graph, pos, 
                                 edge_color='gray', 
                                 arrows=True, 
                                 arrowsize=20, 
                                 alpha=0.6)
            
            # Draw labels
            nx.draw_networkx_labels(self.dependency_graph, pos, 
                                  font_size=8, 
                                  font_weight='bold')
            
            plt.title("Module Dependency Graph", fontsize=16, fontweight='bold')
            plt.axis('off')
            
            # Save diagram
            diagram_path = Path("reports") / "architecture_diagram.png"
            diagram_path.parent.mkdir(exist_ok=True)
            plt.savefig(diagram_path, dpi=300, bbox_inches='tight')
            plt.close()
            
            return str(diagram_path)
            
        except Exception as e:
            print(f"Error generating diagram: {e}")
            return ""
    
    def generate_metrics_report(self) -> str:
        """Generate metrics visualization report"""
        try:
            metrics = self.calculate_metrics()
            
            if not metrics:
                return ""
            
            # Prepare data for visualization
            modules = list(metrics.keys())
            complexities = [m.cyclomatic_complexity for m in metrics.values()]
            couplings = [m.coupling_degree for m in metrics.values()]
            maintainabilities = [m.maintainability_index for m in metrics.values()]
            
            # Create subplots
            fig, axes = plt.subplots(2, 2, figsize=(15, 12))
            fig.suptitle('Architecture Quality Metrics', fontsize=16, fontweight='bold')
            
            # Cyclomatic Complexity
            axes[0, 0].bar(modules, complexities, color='skyblue', alpha=0.7)
            axes[0, 0].set_title('Cyclomatic Complexity by Module')
            axes[0, 0].set_ylabel('Complexity')
            axes[0, 0].tick_params(axis='x', rotation=45)
            
            # Coupling Degree
            axes[0, 1].bar(modules, couplings, color='lightcoral', alpha=0.7)
            axes[0, 1].set_title('Coupling Degree by Module')
            axes[0, 1].set_ylabel('Number of Imports')
            axes[0, 1].tick_params(axis='x', rotation=45)
            
            # Maintainability Index
            axes[1, 0].bar(modules, maintainabilities, color='lightgreen', alpha=0.7)
            axes[1, 0].set_title('Maintainability Index by Module')
            axes[1, 0].set_ylabel('Maintainability Score')
            axes[1, 0].tick_params(axis='x', rotation=45)
            
            # Technical Debt Ratio
            debt_ratios = [m.technical_debt_ratio for m in metrics.values()]
            axes[1, 1].bar(modules, debt_ratios, color='orange', alpha=0.7)
            axes[1, 1].set_title('Technical Debt Ratio by Module')
            axes[1, 1].set_ylabel('Debt Ratio')
            axes[1, 1].tick_params(axis='x', rotation=45)
            
            plt.tight_layout()
            
            # Save report
            report_path = Path("reports") / "metrics_report.png"
            report_path.parent.mkdir(exist_ok=True)
            plt.savefig(report_path, dpi=300, bbox_inches='tight')
            plt.close()
            
            return str(report_path)
            
        except Exception as e:
            print(f"Error generating metrics report: {e}")
            return ""
    
    def generate_architecture_report(self) -> str:
        """Generate comprehensive architecture review report"""
        dependencies = self.analyze_dependencies()
        coupling_issues = self.analyze_coupling()
        cohesion_issues = self.analyze_cohesion()
        pattern_issues = self.analyze_design_patterns()
        metrics = self.calculate_metrics()
        
        # Combine all issues
        all_issues = coupling_issues + cohesion_issues + pattern_issues
        
        # Generate diagrams
        diagram_path = self.generate_architecture_diagram()
        metrics_path = self.generate_metrics_report()
        
        report = f"""
# Architecture Review Report

## Executive Summary
This report provides a comprehensive analysis of the codebase architecture, identifying issues and providing recommendations for improvement.

## Architecture Overview
- **Total Modules**: {len(dependencies['modules'])}
- **Total Dependencies**: {sum(len(imports) for imports in dependencies['imports'].values())}
- **Circular Dependencies**: {len(dependencies['circular_dependencies'])}

## Issues Found

### Critical Issues ({len([i for i in all_issues if i.severity == 'critical'])})
"""
        for issue in all_issues:
            if issue.severity == 'critical':
                report += f"- **{issue.category.title()}**: {issue.description}\n"
                report += f"  - File: {issue.file_path}:{issue.line_number}\n"
                report += f"  - Recommendation: {issue.recommendation}\n\n"

        report += f"""
### High Priority Issues ({len([i for i in all_issues if i.severity == 'high'])})
"""
        for issue in all_issues:
            if issue.severity == 'high':
                report += f"- **{issue.category.title()}**: {issue.description}\n"
                report += f"  - File: {issue.file_path}:{issue.line_number}\n"
                report += f"  - Recommendation: {issue.recommendation}\n\n"

        report += f"""
### Medium Priority Issues ({len([i for i in all_issues if i.severity == 'medium'])})
"""
        for issue in all_issues:
            if issue.severity == 'medium':
                report += f"- **{issue.category.title()}**: {issue.description}\n"
                report += f"  - File: {issue.file_path}:{issue.line_number}\n"
                report += f"  - Recommendation: {issue.recommendation}\n\n"

        report += f"""
## Architecture Metrics

### Module Quality Scores
"""
        for module, metric in metrics.items():
            report += f"""
#### {module}
- **Cyclomatic Complexity**: {metric.cyclomatic_complexity:.1f}
- **Coupling Degree**: {metric.coupling_degree}
- **Cohesion Score**: {metric.cohesion_score:.1f}
- **Maintainability Index**: {metric.maintainability_index:.1f}
- **Technical Debt Ratio**: {metric.technical_debt_ratio:.2f}
"""

        report += f"""
## Recommendations

### Immediate Actions
1. **Fix Critical Issues**: Address all critical severity issues first
2. **Reduce Coupling**: Implement dependency injection patterns
3. **Improve Cohesion**: Break down large classes and functions
4. **Eliminate Circular Dependencies**: Refactor module dependencies

### Long-term Improvements
1. **Implement Design Patterns**: Use appropriate design patterns
2. **Add Architecture Tests**: Implement architecture compliance tests
3. **Document Architecture**: Create architecture decision records
4. **Regular Reviews**: Schedule periodic architecture reviews

## Visualizations
- Architecture Diagram: {diagram_path}
- Metrics Report: {metrics_path}

## Next Steps
1. Prioritize issues by severity and impact
2. Create action plan for addressing issues
3. Implement monitoring for architecture compliance
4. Schedule follow-up review
"""
        return report
    
    def run_analysis(self) -> Dict[str, Any]:
        """Run complete architecture analysis"""
        print("🔍 Starting Architecture Analysis...")
        
        # Run all analyses
        dependencies = self.analyze_dependencies()
        coupling_issues = self.analyze_coupling()
        cohesion_issues = self.analyze_cohesion()
        pattern_issues = self.analyze_design_patterns()
        metrics = self.calculate_metrics()
        
        # Generate reports
        report_content = self.generate_architecture_report()
        
        # Save report
        report_path = Path("reports") / "architecture_review.md"
        report_path.parent.mkdir(exist_ok=True)
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        # Generate visualizations
        diagram_path = self.generate_architecture_diagram()
        metrics_path = self.generate_metrics_report()
        
        return {
            'dependencies': dependencies,
            'issues': {
                'coupling': coupling_issues,
                'cohesion': cohesion_issues,
                'patterns': pattern_issues
            },
            'metrics': {k: asdict(v) for k, v in metrics.items()},
            'reports': {
                'main': str(report_path),
                'diagram': diagram_path,
                'metrics': metrics_path
            }
        }

def main():
    """Main function to run architecture analysis"""
    print("🏗️  Starting Architecture Review...")
    
    analyzer = ArchitectureAnalyzer(".")
    results = analyzer.run_analysis()
    
    print("✅ Architecture analysis completed!")
    print(f"📊 Modules analyzed: {len(results['dependencies']['modules'])}")
    print(f"⚠️  Issues found: {sum(len(issues) for issues in results['issues'].values())}")
    print(f"📈 Metrics calculated: {len(results['metrics'])}")
    print(f"📄 Reports generated: {len(results['reports'])}")
    
    for report_type, path in results['reports'].items():
        if path:
            print(f"  - {report_type}: {path}")

if __name__ == "__main__":
    main()
