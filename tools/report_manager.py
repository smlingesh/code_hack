#!/usr/bin/env python3
"""
Report Management System
Manages and consolidates all modernization reports
"""

import json
import os
import shutil
from pathlib import Path
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from datetime import datetime
import jinja2
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

@dataclass
class ReportMetadata:
    """Metadata for a report"""
    report_id: str
    report_type: str
    title: str
    description: str
    file_path: str
    created_at: datetime
    updated_at: datetime
    status: str  # pending, completed, failed
    metrics: Dict[str, Any]

@dataclass
class ReportSummary:
    """Summary of all reports"""
    total_reports: int
    completed_reports: int
    failed_reports: int
    pending_reports: int
    report_types: Dict[str, int]
    latest_reports: List[ReportMetadata]
    overall_metrics: Dict[str, Any]

class ReportManager:
    """Manages all modernization reports"""
    
    def __init__(self, reports_dir: str = "reports"):
        self.reports_dir = Path(reports_dir)
        self.reports_dir.mkdir(exist_ok=True)
        self.metadata_file = self.reports_dir / "metadata.json"
        self.reports_metadata: List[ReportMetadata] = []
        self.load_metadata()
        
    def load_metadata(self):
        """Load report metadata from file"""
        if self.metadata_file.exists():
            try:
                with open(self.metadata_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.reports_metadata = [
                        ReportMetadata(
                            report_id=item['report_id'],
                            report_type=item['report_type'],
                            title=item['title'],
                            description=item['description'],
                            file_path=item['file_path'],
                            created_at=datetime.fromisoformat(item['created_at']),
                            updated_at=datetime.fromisoformat(item['updated_at']),
                            status=item['status'],
                            metrics=item['metrics']
                        )
                        for item in data
                    ]
            except Exception as e:
                print(f"Error loading metadata: {e}")
                self.reports_metadata = []
    
    def save_metadata(self):
        """Save report metadata to file"""
        data = [
            {
                'report_id': report.report_id,
                'report_type': report.report_type,
                'title': report.title,
                'description': report.description,
                'file_path': report.file_path,
                'created_at': report.created_at.isoformat(),
                'updated_at': report.updated_at.isoformat(),
                'status': report.status,
                'metrics': report.metrics
            }
            for report in self.reports_metadata
        ]
        
        with open(self.metadata_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def register_report(self, report_id: str, report_type: str, title: str, 
                       description: str, file_path: str, metrics: Dict[str, Any] = None) -> ReportMetadata:
        """Register a new report"""
        metadata = ReportMetadata(
            report_id=report_id,
            report_type=report_type,
            title=title,
            description=description,
            file_path=file_path,
            created_at=datetime.now(),
            updated_at=datetime.now(),
            status="completed",
            metrics=metrics or {}
        )
        
        # Remove existing report with same ID
        self.reports_metadata = [r for r in self.reports_metadata if r.report_id != report_id]
        self.reports_metadata.append(metadata)
        self.save_metadata()
        
        return metadata
    
    def get_report_summary(self) -> ReportSummary:
        """Get summary of all reports"""
        total_reports = len(self.reports_metadata)
        completed_reports = len([r for r in self.reports_metadata if r.status == "completed"])
        failed_reports = len([r for r in self.reports_metadata if r.status == "failed"])
        pending_reports = len([r for r in self.reports_metadata if r.status == "pending"])
        
        # Count by type
        report_types = {}
        for report in self.reports_metadata:
            report_types[report.report_type] = report_types.get(report.report_type, 0) + 1
        
        # Get latest reports
        latest_reports = sorted(self.reports_metadata, key=lambda x: x.updated_at, reverse=True)[:10]
        
        # Calculate overall metrics
        overall_metrics = self._calculate_overall_metrics()
        
        return ReportSummary(
            total_reports=total_reports,
            completed_reports=completed_reports,
            failed_reports=failed_reports,
            pending_reports=pending_reports,
            report_types=report_types,
            latest_reports=latest_reports,
            overall_metrics=overall_metrics
        )
    
    def _calculate_overall_metrics(self) -> Dict[str, Any]:
        """Calculate overall metrics from all reports"""
        metrics = {
            'total_vulnerabilities': 0,
            'critical_vulnerabilities': 0,
            'high_vulnerabilities': 0,
            'total_complexity_issues': 0,
            'critical_complexity_issues': 0,
            'total_performance_issues': 0,
            'critical_performance_issues': 0,
            'total_architecture_issues': 0,
            'critical_architecture_issues': 0,
            'modernization_score': 0,
            'security_score': 0,
            'performance_score': 0,
            'maintainability_score': 0
        }
        
        for report in self.reports_metadata:
            if report.report_type == "security":
                metrics['total_vulnerabilities'] += report.metrics.get('total', 0)
                metrics['critical_vulnerabilities'] += report.metrics.get('critical', 0)
                metrics['high_vulnerabilities'] += report.metrics.get('high', 0)
            
            elif report.report_type == "complexity":
                metrics['total_complexity_issues'] += report.metrics.get('total_issues', 0)
                metrics['critical_complexity_issues'] += report.metrics.get('critical', 0)
            
            elif report.report_type == "performance":
                metrics['total_performance_issues'] += len(report.metrics.get('issues', []))
                metrics['critical_performance_issues'] += len([i for i in report.metrics.get('issues', []) if i.get('severity') == 'critical'])
            
            elif report.report_type == "architecture":
                metrics['total_architecture_issues'] += len(report.metrics.get('issues', {}).get('coupling', [])) + len(report.metrics.get('issues', {}).get('cohesion', []))
                metrics['critical_architecture_issues'] += len([i for i in report.metrics.get('issues', {}).get('coupling', []) if i.get('severity') == 'critical'])
        
        # Calculate scores (0-100 scale)
        metrics['security_score'] = max(0, 100 - (metrics['critical_vulnerabilities'] * 20 + metrics['high_vulnerabilities'] * 10))
        metrics['performance_score'] = max(0, 100 - (metrics['critical_performance_issues'] * 15 + metrics['total_performance_issues'] * 2))
        metrics['maintainability_score'] = max(0, 100 - (metrics['critical_complexity_issues'] * 10 + metrics['total_complexity_issues'] * 1))
        metrics['modernization_score'] = (metrics['security_score'] + metrics['performance_score'] + metrics['maintainability_score']) / 3
        
        return metrics
    
    def generate_dashboard_html(self) -> str:
        """Generate HTML dashboard"""
        summary = self.get_report_summary()
        
        template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Code Modernization Dashboard</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 30px;
            text-align: center;
        }
        .header h1 {
            margin: 0;
            font-size: 2.5em;
        }
        .header p {
            margin: 10px 0 0 0;
            font-size: 1.2em;
            opacity: 0.9;
        }
        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        .metric-card {
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            text-align: center;
        }
        .metric-card h3 {
            margin: 0 0 10px 0;
            color: #333;
            font-size: 1.1em;
        }
        .metric-value {
            font-size: 2.5em;
            font-weight: bold;
            margin: 10px 0;
        }
        .score-excellent { color: #27ae60; }
        .score-good { color: #f39c12; }
        .score-poor { color: #e74c3c; }
        .reports-section {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }
        .reports-section h2 {
            margin-top: 0;
            color: #333;
        }
        .report-list {
            display: grid;
            gap: 15px;
        }
        .report-item {
            padding: 15px;
            border: 1px solid #ddd;
            border-radius: 5px;
            background: #f9f9f9;
        }
        .report-item h4 {
            margin: 0 0 5px 0;
            color: #333;
        }
        .report-meta {
            font-size: 0.9em;
            color: #666;
        }
        .status-badge {
            display: inline-block;
            padding: 3px 8px;
            border-radius: 3px;
            font-size: 0.8em;
            font-weight: bold;
        }
        .status-completed { background: #d4edda; color: #155724; }
        .status-failed { background: #f8d7da; color: #721c24; }
        .status-pending { background: #fff3cd; color: #856404; }
        .footer {
            text-align: center;
            color: #666;
            margin-top: 30px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 Code Modernization Dashboard</h1>
            <p>Comprehensive analysis and modernization progress</p>
        </div>
        
        <div class="metrics-grid">
            <div class="metric-card">
                <h3>Overall Modernization Score</h3>
                <div class="metric-value {{ 'score-excellent' if overall_metrics.modernization_score >= 80 else 'score-good' if overall_metrics.modernization_score >= 60 else 'score-poor' }}">
                    {{ "%.1f"|format(overall_metrics.modernization_score) }}%
                </div>
            </div>
            
            <div class="metric-card">
                <h3>Security Score</h3>
                <div class="metric-value {{ 'score-excellent' if overall_metrics.security_score >= 80 else 'score-good' if overall_metrics.security_score >= 60 else 'score-poor' }}">
                    {{ "%.1f"|format(overall_metrics.security_score) }}%
                </div>
            </div>
            
            <div class="metric-card">
                <h3>Performance Score</h3>
                <div class="metric-value {{ 'score-excellent' if overall_metrics.performance_score >= 80 else 'score-good' if overall_metrics.performance_score >= 60 else 'score-poor' }}">
                    {{ "%.1f"|format(overall_metrics.performance_score) }}%
                </div>
            </div>
            
            <div class="metric-card">
                <h3>Maintainability Score</h3>
                <div class="metric-value {{ 'score-excellent' if overall_metrics.maintainability_score >= 80 else 'score-good' if overall_metrics.maintainability_score >= 60 else 'score-poor' }}">
                    {{ "%.1f"|format(overall_metrics.maintainability_score) }}%
                </div>
            </div>
            
            <div class="metric-card">
                <h3>Total Reports</h3>
                <div class="metric-value">{{ total_reports }}</div>
            </div>
            
            <div class="metric-card">
                <h3>Completed Reports</h3>
                <div class="metric-value">{{ completed_reports }}</div>
            </div>
        </div>
        
        <div class="reports-section">
            <h2>📊 Report Summary</h2>
            <div class="report-list">
                {% for report in latest_reports %}
                <div class="report-item">
                    <h4>{{ report.title }}</h4>
                    <div class="report-meta">
                        <span class="status-badge status-{{ report.status }}">{{ report.status.title() }}</span>
                        <span> • {{ report.report_type.title() }} • {{ report.updated_at.strftime('%Y-%m-%d %H:%M') }}</span>
                    </div>
                    <p>{{ report.description }}</p>
                </div>
                {% endfor %}
            </div>
        </div>
        
        <div class="reports-section">
            <h2>📈 Detailed Metrics</h2>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px;">
                <div class="metric-card">
                    <h3>Security Issues</h3>
                    <div class="metric-value">{{ overall_metrics.total_vulnerabilities }}</div>
                    <small>Critical: {{ overall_metrics.critical_vulnerabilities }}</small>
                </div>
                
                <div class="metric-card">
                    <h3>Complexity Issues</h3>
                    <div class="metric-value">{{ overall_metrics.total_complexity_issues }}</div>
                    <small>Critical: {{ overall_metrics.critical_complexity_issues }}</small>
                </div>
                
                <div class="metric-card">
                    <h3>Performance Issues</h3>
                    <div class="metric-value">{{ overall_metrics.total_performance_issues }}</div>
                    <small>Critical: {{ overall_metrics.critical_performance_issues }}</small>
                </div>
                
                <div class="metric-card">
                    <h3>Architecture Issues</h3>
                    <div class="metric-value">{{ overall_metrics.total_architecture_issues }}</div>
                    <small>Critical: {{ overall_metrics.critical_architecture_issues }}</small>
                </div>
            </div>
        </div>
        
        <div class="footer">
            <p>Generated on {{ datetime.now().strftime('%Y-%m-%d %H:%M:%S') }}</p>
            <p>Code Modernization Hackathon Demo</p>
        </div>
    </div>
</body>
</html>
"""
        
        jinja_template = jinja2.Template(template)
        return jinja_template.render(
            total_reports=summary.total_reports,
            completed_reports=summary.completed_reports,
            failed_reports=summary.failed_reports,
            pending_reports=summary.pending_reports,
            report_types=summary.report_types,
            latest_reports=summary.latest_reports,
            overall_metrics=summary.overall_metrics,
            datetime=datetime
        )
    
    def generate_consolidated_report(self) -> str:
        """Generate consolidated report combining all analyses"""
        summary = self.get_report_summary()
        
        report = f"""
# Code Modernization Consolidated Report

## Executive Summary
This consolidated report provides a comprehensive overview of the code modernization process, combining insights from security analysis, performance tuning, architecture review, complexity reduction, and documentation generation.

**Generated on**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Overall Modernization Score: {summary.overall_metrics['modernization_score']:.1f}/100

### Score Breakdown
- **Security Score**: {summary.overall_metrics['security_score']:.1f}/100
- **Performance Score**: {summary.overall_metrics['performance_score']:.1f}/100
- **Maintainability Score**: {summary.overall_metrics['maintainability_score']:.1f}/100

## Report Statistics
- **Total Reports Generated**: {summary.total_reports}
- **Completed Reports**: {summary.completed_reports}
- **Failed Reports**: {summary.failed_reports}
- **Pending Reports**: {summary.pending_reports}

## Issues Summary

### Security Issues
- **Total Vulnerabilities**: {summary.overall_metrics['total_vulnerabilities']}
- **Critical Vulnerabilities**: {summary.overall_metrics['critical_vulnerabilities']}
- **High Priority Vulnerabilities**: {summary.overall_metrics['high_vulnerabilities']}

### Complexity Issues
- **Total Complexity Issues**: {summary.overall_metrics['total_complexity_issues']}
- **Critical Complexity Issues**: {summary.overall_metrics['critical_complexity_issues']}

### Performance Issues
- **Total Performance Issues**: {summary.overall_metrics['total_performance_issues']}
- **Critical Performance Issues**: {summary.overall_metrics['critical_performance_issues']}

### Architecture Issues
- **Total Architecture Issues**: {summary.overall_metrics['total_architecture_issues']}
- **Critical Architecture Issues**: {summary.overall_metrics['critical_architecture_issues']}

## Report Types Generated
"""
        
        for report_type, count in summary.report_types.items():
            report += f"- **{report_type.title()}**: {count} reports\n"
        
        report += f"""
## Latest Reports
"""
        
        for report_meta in summary.latest_reports[:5]:
            report += f"""
### {report_meta.title}
- **Type**: {report_meta.report_type.title()}
- **Status**: {report_meta.status.title()}
- **Updated**: {report_meta.updated_at.strftime('%Y-%m-%d %H:%M:%S')}
- **Description**: {report_meta.description}
"""
        
        report += """
## Recommendations

### Immediate Actions (Priority 1)
1. **Fix Critical Security Vulnerabilities**: Address all critical security issues immediately
2. **Resolve Critical Performance Issues**: Optimize performance bottlenecks
3. **Reduce Critical Complexity**: Refactor highly complex functions

### Short-term Actions (Priority 2)
1. **Address High Priority Issues**: Fix high-severity issues across all categories
2. **Implement Security Fixes**: Apply security patches and improvements
3. **Optimize Performance**: Implement caching and database optimizations

### Long-term Actions (Priority 3)
1. **Continuous Monitoring**: Set up automated monitoring and alerting
2. **Regular Reviews**: Schedule periodic code reviews and analysis
3. **Team Training**: Provide training on best practices and tools

## Modernization Progress

### Completed
- ✅ Legacy code analysis
- ✅ Security vulnerability scanning
- ✅ Performance analysis
- ✅ Architecture review
- ✅ Complexity analysis
- ✅ Documentation generation
- ✅ CI/CD pipeline setup

### In Progress
- 🔄 Code transformation
- 🔄 Security fixes implementation
- 🔄 Performance optimizations
- 🔄 Architecture improvements

### Planned
- 📋 Comprehensive testing
- 📋 Production deployment
- 📋 Monitoring setup
- 📋 Team training

## Next Steps

1. **Review Individual Reports**: Examine detailed reports for specific areas
2. **Prioritize Fixes**: Focus on critical and high-priority issues first
3. **Implement Changes**: Apply recommended fixes and improvements
4. **Monitor Progress**: Track improvements over time
5. **Schedule Follow-up**: Plan regular modernization reviews

## Tools and Resources

### Analysis Tools Used
- **Security**: Bandit, Safety, Custom Security Scanner
- **Performance**: Custom Performance Profiler, Memory Profiler
- **Architecture**: Custom Architecture Analyzer, Dependency Analysis
- **Complexity**: Radon, Custom Complexity Analyzer
- **Documentation**: Custom Document Generator, API Documentation

### Generated Artifacts
- Security vulnerability reports
- Performance analysis reports
- Architecture review reports
- Complexity analysis reports
- API documentation
- User guides
- Deployment guides
- CI/CD pipeline configurations

## Conclusion

The code modernization process has successfully identified key areas for improvement across security, performance, architecture, and maintainability. The comprehensive analysis provides a clear roadmap for transforming the legacy codebase into a modern, secure, and maintainable system.

Focus on addressing critical issues first, then systematically work through high and medium priority items. Regular monitoring and continuous improvement will ensure long-term success.

---
*This report was automatically generated by the Code Modernization Report Management System*
"""
        
        return report
    
    def create_visualizations(self) -> List[str]:
        """Create visualization charts for reports"""
        chart_paths = []
        
        try:
            summary = self.get_report_summary()
            
            # Overall scores radar chart
            plt.figure(figsize=(10, 8))
            categories = ['Security', 'Performance', 'Maintainability']
            scores = [
                summary.overall_metrics['security_score'],
                summary.overall_metrics['performance_score'],
                summary.overall_metrics['maintainability_score']
            ]
            
            # Create bar chart
            bars = plt.bar(categories, scores, color=['#e74c3c', '#f39c12', '#27ae60'])
            plt.title('Modernization Scores by Category', fontsize=16, fontweight='bold')
            plt.ylabel('Score (0-100)', fontsize=12)
            plt.ylim(0, 100)
            
            # Add value labels on bars
            for bar, score in zip(bars, scores):
                plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                        f'{score:.1f}%', ha='center', va='bottom', fontweight='bold')
            
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            
            scores_chart_path = self.reports_dir / "modernization_scores.png"
            plt.savefig(scores_chart_path, dpi=300, bbox_inches='tight')
            plt.close()
            chart_paths.append(str(scores_chart_path))
            
            # Issues breakdown pie chart
            plt.figure(figsize=(10, 8))
            issue_types = ['Security', 'Complexity', 'Performance', 'Architecture']
            issue_counts = [
                summary.overall_metrics['total_vulnerabilities'],
                summary.overall_metrics['total_complexity_issues'],
                summary.overall_metrics['total_performance_issues'],
                summary.overall_metrics['total_architecture_issues']
            ]
            
            colors = ['#e74c3c', '#f39c12', '#3498db', '#9b59b6']
            wedges, texts, autotexts = plt.pie(issue_counts, labels=issue_types, colors=colors,
                                              autopct='%1.1f%%', startangle=90)
            
            plt.title('Issues Distribution by Type', fontsize=16, fontweight='bold')
            plt.axis('equal')
            
            issues_chart_path = self.reports_dir / "issues_distribution.png"
            plt.savefig(issues_chart_path, dpi=300, bbox_inches='tight')
            plt.close()
            chart_paths.append(str(issues_chart_path))
            
            # Report timeline
            if self.reports_metadata:
                plt.figure(figsize=(12, 6))
                dates = [report.created_at for report in self.reports_metadata]
                types = [report.report_type for report in self.reports_metadata]
                
                # Create timeline
                for i, (date, report_type) in enumerate(zip(dates, types)):
                    plt.scatter(date, i, s=100, alpha=0.7, label=report_type if report_type not in plt.gca().get_legend_handles_labels()[1] else "")
                
                plt.title('Report Generation Timeline', fontsize=16, fontweight='bold')
                plt.xlabel('Date', fontsize=12)
                plt.ylabel('Report Index', fontsize=12)
                plt.xticks(rotation=45)
                plt.grid(True, alpha=0.3)
                plt.legend()
                plt.tight_layout()
                
                timeline_chart_path = self.reports_dir / "report_timeline.png"
                plt.savefig(timeline_chart_path, dpi=300, bbox_inches='tight')
                plt.close()
                chart_paths.append(str(timeline_chart_path))
            
        except Exception as e:
            print(f"Error creating visualizations: {e}")
        
        return chart_paths
    
    def generate_index_html(self) -> str:
        """Generate index HTML page"""
        dashboard_html = self.generate_dashboard_html()
        
        # Save dashboard
        dashboard_path = self.reports_dir / "index.html"
        with open(dashboard_path, 'w', encoding='utf-8') as f:
            f.write(dashboard_html)
        
        return str(dashboard_path)
    
    def run_report_management(self) -> Dict[str, Any]:
        """Run complete report management process"""
        print("📊 Starting Report Management...")
        
        # Generate consolidated report
        print("📄 Generating consolidated report...")
        consolidated_report = self.generate_consolidated_report()
        
        # Save consolidated report
        consolidated_path = self.reports_dir / "consolidated_report.md"
        with open(consolidated_path, 'w', encoding='utf-8') as f:
            f.write(consolidated_report)
        
        # Create visualizations
        print("📊 Creating visualizations...")
        chart_paths = self.create_visualizations()
        
        # Generate dashboard
        print("🌐 Generating dashboard...")
        dashboard_path = self.generate_index_html()
        
        # Get summary
        summary = self.get_report_summary()
        
        return {
            'consolidated_report': str(consolidated_path),
            'dashboard': dashboard_path,
            'visualizations': chart_paths,
            'summary': asdict(summary),
            'metadata_file': str(self.metadata_file)
        }

def main():
    """Main function to run report management"""
    print("📊 Starting Report Management System...")
    
    manager = ReportManager()
    results = manager.run_report_management()
    
    print("✅ Report management completed!")
    print(f"📄 Consolidated report: {results['consolidated_report']}")
    print(f"🌐 Dashboard: {results['dashboard']}")
    print(f"📊 Visualizations: {len(results['visualizations'])} charts created")
    print(f"📈 Total reports: {results['summary']['total_reports']}")
    print(f"✅ Completed reports: {results['summary']['completed_reports']}")
    print(f"📊 Overall modernization score: {results['summary']['overall_metrics']['modernization_score']:.1f}%")

if __name__ == "__main__":
    main()
