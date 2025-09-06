#!/usr/bin/env python3
"""
Performance Tuning Tool
Analyzes and optimizes application performance
"""

import time
import psutil
import sqlite3
import redis
import json
import asyncio
import aiohttp
from pathlib import Path
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
import matplotlib.pyplot as plt
import seaborn as sns
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import memory_profiler
import cProfile
import pstats
import io

@dataclass
class PerformanceMetric:
    """Performance measurement data"""
    name: str
    value: float
    unit: str
    timestamp: float
    category: str  # cpu, memory, database, network, response_time

@dataclass
class PerformanceIssue:
    """Performance issue identified"""
    severity: str  # critical, high, medium, low
    category: str  # cpu, memory, database, network, code
    description: str
    impact: str
    recommendation: str
    file_path: Optional[str] = None
    line_number: Optional[int] = None

class PerformanceProfiler:
    """Profiles application performance"""
    
    def __init__(self):
        self.metrics: List[PerformanceMetric] = []
        self.issues: List[PerformanceIssue] = []
        self.baseline_metrics: Dict[str, float] = {}
        
    def measure_cpu_usage(self, duration: int = 10) -> List[PerformanceMetric]:
        """Measure CPU usage over time"""
        cpu_metrics = []
        start_time = time.time()
        
        while time.time() - start_time < duration:
            cpu_percent = psutil.cpu_percent(interval=1)
            cpu_metrics.append(PerformanceMetric(
                name="cpu_usage",
                value=cpu_percent,
                unit="percent",
                timestamp=time.time(),
                category="cpu"
            ))
            
        return cpu_metrics
    
    def measure_memory_usage(self, duration: int = 10) -> List[PerformanceMetric]:
        """Measure memory usage over time"""
        memory_metrics = []
        start_time = time.time()
        
        while time.time() - start_time < duration:
            memory = psutil.virtual_memory()
            memory_metrics.append(PerformanceMetric(
                name="memory_usage",
                value=memory.percent,
                unit="percent",
                timestamp=time.time(),
                category="memory"
            ))
            
            memory_metrics.append(PerformanceMetric(
                name="memory_available",
                value=memory.available / (1024**3),  # GB
                unit="GB",
                timestamp=time.time(),
                category="memory"
            ))
            
        return memory_metrics
    
    def profile_database_performance(self, db_path: str) -> List[PerformanceMetric]:
        """Profile database query performance"""
        db_metrics = []
        
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Test different query types
            queries = [
                ("SELECT COUNT(*) FROM products", "count_query"),
                ("SELECT * FROM products LIMIT 100", "select_query"),
                ("SELECT * FROM products WHERE category = 'Electronics'", "filtered_query"),
                ("SELECT p.*, u.username FROM products p JOIN users u ON p.id = u.id", "join_query")
            ]
            
            for query, query_name in queries:
                start_time = time.time()
                try:
                    cursor.execute(query)
                    results = cursor.fetchall()
                    execution_time = time.time() - start_time
                    
                    db_metrics.append(PerformanceMetric(
                        name=f"db_{query_name}_time",
                        value=execution_time * 1000,  # Convert to ms
                        unit="milliseconds",
                        timestamp=time.time(),
                        category="database"
                    ))
                    
                    db_metrics.append(PerformanceMetric(
                        name=f"db_{query_name}_rows",
                        value=len(results),
                        unit="rows",
                        timestamp=time.time(),
                        category="database"
                    ))
                    
                except Exception as e:
                    print(f"Error executing query {query_name}: {e}")
                    
            conn.close()
            
        except Exception as e:
            print(f"Error profiling database: {e}")
            
        return db_metrics
    
    def profile_network_performance(self, url: str) -> List[PerformanceMetric]:
        """Profile network request performance"""
        network_metrics = []
        
        try:
            start_time = time.time()
            import requests
            
            response = requests.get(url, timeout=10)
            response_time = time.time() - start_time
            
            network_metrics.append(PerformanceMetric(
                name="http_response_time",
                value=response_time * 1000,  # Convert to ms
                unit="milliseconds",
                timestamp=time.time(),
                category="network"
            ))
            
            network_metrics.append(PerformanceMetric(
                name="http_status_code",
                value=response.status_code,
                unit="status",
                timestamp=time.time(),
                category="network"
            ))
            
            network_metrics.append(PerformanceMetric(
                name="http_content_length",
                value=len(response.content),
                unit="bytes",
                timestamp=time.time(),
                category="network"
            ))
            
        except Exception as e:
            print(f"Error profiling network: {e}")
            
        return network_metrics
    
    def profile_function_performance(self, func, *args, **kwargs) -> Dict[str, Any]:
        """Profile a specific function's performance"""
        # CPU profiling
        pr = cProfile.Profile()
        pr.enable()
        
        start_time = time.time()
        result = func(*args, **kwargs)
        execution_time = time.time() - start_time
        
        pr.disable()
        
        # Memory profiling
        mem_usage = memory_profiler.memory_usage((func, args, kwargs))
        
        # Get profiling stats
        s = io.StringIO()
        ps = pstats.Stats(pr, stream=s)
        ps.sort_stats('cumulative')
        ps.print_stats(10)  # Top 10 functions
        
        return {
            'execution_time': execution_time,
            'memory_usage': max(mem_usage) - min(mem_usage),
            'profile_stats': s.getvalue(),
            'result': result
        }
    
    def analyze_performance_issues(self) -> List[PerformanceIssue]:
        """Analyze collected metrics for performance issues"""
        issues = []
        
        # Analyze CPU usage
        cpu_metrics = [m for m in self.metrics if m.category == "cpu"]
        if cpu_metrics:
            avg_cpu = sum(m.value for m in cpu_metrics) / len(cpu_metrics)
            max_cpu = max(m.value for m in cpu_metrics)
            
            if avg_cpu > 80:
                issues.append(PerformanceIssue(
                    severity="high",
                    category="cpu",
                    description=f"High average CPU usage: {avg_cpu:.1f}%",
                    impact="System may become unresponsive",
                    recommendation="Optimize CPU-intensive operations, consider caching"
                ))
            
            if max_cpu > 95:
                issues.append(PerformanceIssue(
                    severity="critical",
                    category="cpu",
                    description=f"Peak CPU usage: {max_cpu:.1f}%",
                    impact="System may freeze or crash",
                    recommendation="Immediate optimization required"
                ))
        
        # Analyze memory usage
        memory_metrics = [m for m in self.metrics if m.category == "memory" and m.name == "memory_usage"]
        if memory_metrics:
            avg_memory = sum(m.value for m in memory_metrics) / len(memory_metrics)
            max_memory = max(m.value for m in memory_metrics)
            
            if avg_memory > 85:
                issues.append(PerformanceIssue(
                    severity="high",
                    category="memory",
                    description=f"High average memory usage: {avg_memory:.1f}%",
                    impact="System may run out of memory",
                    recommendation="Implement memory optimization and garbage collection"
                ))
        
        # Analyze database performance
        db_metrics = [m for m in self.metrics if m.category == "database"]
        if db_metrics:
            slow_queries = [m for m in db_metrics if "time" in m.name and m.value > 100]  # > 100ms
            
            if slow_queries:
                issues.append(PerformanceIssue(
                    severity="medium",
                    category="database",
                    description=f"Slow database queries detected: {len(slow_queries)} queries > 100ms",
                    impact="Poor user experience, high response times",
                    recommendation="Add database indexes, optimize queries, implement caching"
                ))
        
        # Analyze network performance
        network_metrics = [m for m in self.metrics if m.category == "network"]
        if network_metrics:
            response_times = [m for m in network_metrics if m.name == "http_response_time"]
            if response_times:
                avg_response_time = sum(m.value for m in response_times) / len(response_times)
                
                if avg_response_time > 1000:  # > 1 second
                    issues.append(PerformanceIssue(
                        severity="high",
                        category="network",
                        description=f"Slow network response: {avg_response_time:.1f}ms average",
                        impact="Poor user experience",
                        recommendation="Optimize network requests, implement caching, use CDN"
                    ))
        
        return issues
    
    def generate_performance_optimizations(self) -> List[Dict[str, str]]:
        """Generate performance optimization recommendations"""
        optimizations = [
            {
                "category": "Database",
                "optimization": "Add database indexes",
                "description": "Create indexes on frequently queried columns",
                "impact": "High",
                "effort": "Medium",
                "code_example": """
# Add indexes to improve query performance
CREATE INDEX idx_products_category ON products(category);
CREATE INDEX idx_products_name ON products(name);
CREATE INDEX idx_orders_user_id ON orders(user_id);
"""
            },
            {
                "category": "Caching",
                "optimization": "Implement Redis caching",
                "description": "Cache frequently accessed data",
                "impact": "High",
                "effort": "Medium",
                "code_example": """
# Redis caching implementation
import redis
import json

redis_client = redis.Redis(host='localhost', port=6379, db=0)

def get_cached_products():
    cached = redis_client.get('products')
    if cached:
        return json.loads(cached)
    
    products = db.query(Product).all()
    redis_client.setex('products', 300, json.dumps(products))
    return products
"""
            },
            {
                "category": "Async Operations",
                "optimization": "Implement async/await",
                "description": "Use async operations for I/O bound tasks",
                "impact": "High",
                "effort": "High",
                "code_example": """
# Async database operations
import asyncio
import asyncpg

async def get_products_async():
    conn = await asyncpg.connect("postgresql://...")
    products = await conn.fetch("SELECT * FROM products")
    await conn.close()
    return products
"""
            },
            {
                "category": "Connection Pooling",
                "optimization": "Database connection pooling",
                "description": "Reuse database connections",
                "impact": "Medium",
                "effort": "Low",
                "code_example": """
# Connection pooling
from sqlalchemy.pool import QueuePool

engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True
)
"""
            },
            {
                "category": "Memory",
                "optimization": "Lazy loading",
                "description": "Load data only when needed",
                "impact": "Medium",
                "effort": "Medium",
                "code_example": """
# Lazy loading with generators
def get_products_lazy():
    for product in db.query(Product).yield_per(100):
        yield product
"""
            }
        ]
        
        return optimizations
    
    def generate_performance_report(self) -> str:
        """Generate comprehensive performance report"""
        issues = self.analyze_performance_issues()
        optimizations = self.generate_performance_optimizations()
        
        # Calculate summary statistics
        total_metrics = len(self.metrics)
        critical_issues = len([i for i in issues if i.severity == "critical"])
        high_issues = len([i for i in issues if i.severity == "high"])
        
        report = f"""
# Performance Analysis Report

## Executive Summary
This report provides a comprehensive analysis of application performance, identifying bottlenecks and providing optimization recommendations.

## Performance Metrics Summary
- **Total Metrics Collected**: {total_metrics}
- **Critical Issues**: {critical_issues}
- **High Priority Issues**: {high_issues}
- **Medium Priority Issues**: {len([i for i in issues if i.severity == "medium"])}
- **Low Priority Issues**: {len([i for i in issues if i.severity == "low"])}

## Performance Issues

### Critical Issues ({critical_issues})
"""
        for issue in issues:
            if issue.severity == "critical":
                report += f"""
#### {issue.description}
- **Category**: {issue.category.title()}
- **Impact**: {issue.impact}
- **Recommendation**: {issue.recommendation}
"""
                if issue.file_path:
                    report += f"- **Location**: {issue.file_path}:{issue.line_number}\n"

        report += f"""
### High Priority Issues ({high_issues})
"""
        for issue in issues:
            if issue.severity == "high":
                report += f"""
#### {issue.description}
- **Category**: {issue.category.title()}
- **Impact**: {issue.impact}
- **Recommendation**: {issue.recommendation}
"""
                if issue.file_path:
                    report += f"- **Location**: {issue.file_path}:{issue.line_number}\n"

        report += """
## Performance Optimizations

### Recommended Optimizations
"""
        for opt in optimizations:
            report += f"""
#### {opt['optimization']}
- **Category**: {opt['category']}
- **Impact**: {opt['impact']}
- **Effort**: {opt['effort']}
- **Description**: {opt['description']}

```python
{opt['code_example']}
```
"""

        report += """
## Performance Monitoring Recommendations

### Key Metrics to Monitor
1. **Response Time**: Target < 200ms for API endpoints
2. **CPU Usage**: Keep average below 70%
3. **Memory Usage**: Keep average below 80%
4. **Database Query Time**: Target < 50ms for simple queries
5. **Error Rate**: Keep below 1%

### Monitoring Tools
1. **Application Performance Monitoring (APM)**: New Relic, DataDog
2. **Database Monitoring**: pg_stat_statements, slow query logs
3. **Infrastructure Monitoring**: Prometheus, Grafana
4. **Log Analysis**: ELK Stack, Splunk

### Performance Testing
1. **Load Testing**: Use tools like JMeter, Locust
2. **Stress Testing**: Test system limits
3. **Volume Testing**: Test with large datasets
4. **Spike Testing**: Test sudden traffic increases

## Implementation Priority

### Immediate (Week 1)
1. Fix all critical performance issues
2. Add database indexes
3. Implement basic caching

### Short-term (Month 1)
1. Implement async operations
2. Add connection pooling
3. Optimize database queries

### Long-term (Quarter 1)
1. Implement comprehensive monitoring
2. Add performance testing to CI/CD
3. Optimize based on real-world usage patterns

## Next Steps
1. Prioritize issues by impact and effort
2. Create performance optimization roadmap
3. Implement monitoring and alerting
4. Schedule regular performance reviews
"""
        return report
    
    def create_performance_visualizations(self) -> List[str]:
        """Create performance visualization charts"""
        chart_paths = []
        
        try:
            # CPU Usage Chart
            cpu_metrics = [m for m in self.metrics if m.category == "cpu"]
            if cpu_metrics:
                plt.figure(figsize=(12, 6))
                timestamps = [m.timestamp for m in cpu_metrics]
                values = [m.value for m in cpu_metrics]
                
                plt.plot(timestamps, values, label='CPU Usage %')
                plt.title('CPU Usage Over Time')
                plt.xlabel('Time')
                plt.ylabel('CPU Usage (%)')
                plt.legend()
                plt.grid(True, alpha=0.3)
                
                cpu_chart_path = Path("reports") / "cpu_usage.png"
                cpu_chart_path.parent.mkdir(exist_ok=True)
                plt.savefig(cpu_chart_path, dpi=300, bbox_inches='tight')
                plt.close()
                chart_paths.append(str(cpu_chart_path))
            
            # Memory Usage Chart
            memory_metrics = [m for m in self.metrics if m.category == "memory" and m.name == "memory_usage"]
            if memory_metrics:
                plt.figure(figsize=(12, 6))
                timestamps = [m.timestamp for m in memory_metrics]
                values = [m.value for m in memory_metrics]
                
                plt.plot(timestamps, values, label='Memory Usage %', color='orange')
                plt.title('Memory Usage Over Time')
                plt.xlabel('Time')
                plt.ylabel('Memory Usage (%)')
                plt.legend()
                plt.grid(True, alpha=0.3)
                
                memory_chart_path = Path("reports") / "memory_usage.png"
                memory_chart_path.parent.mkdir(exist_ok=True)
                plt.savefig(memory_chart_path, dpi=300, bbox_inches='tight')
                plt.close()
                chart_paths.append(str(memory_chart_path))
            
            # Database Performance Chart
            db_metrics = [m for m in self.metrics if m.category == "database" and "time" in m.name]
            if db_metrics:
                plt.figure(figsize=(12, 6))
                query_names = [m.name.replace("db_", "").replace("_time", "") for m in db_metrics]
                values = [m.value for m in db_metrics]
                
                plt.bar(query_names, values, color='green', alpha=0.7)
                plt.title('Database Query Performance')
                plt.xlabel('Query Type')
                plt.ylabel('Execution Time (ms)')
                plt.xticks(rotation=45)
                plt.grid(True, alpha=0.3)
                
                db_chart_path = Path("reports") / "database_performance.png"
                db_chart_path.parent.mkdir(exist_ok=True)
                plt.savefig(db_chart_path, dpi=300, bbox_inches='tight')
                plt.close()
                chart_paths.append(str(db_chart_path))
            
        except Exception as e:
            print(f"Error creating visualizations: {e}")
            
        return chart_paths
    
    def run_performance_analysis(self, duration: int = 30) -> Dict[str, Any]:
        """Run complete performance analysis"""
        print("⚡ Starting Performance Analysis...")
        
        # Collect metrics
        print("📊 Collecting CPU metrics...")
        self.metrics.extend(self.measure_cpu_usage(duration))
        
        print("🧠 Collecting memory metrics...")
        self.metrics.extend(self.measure_memory_usage(duration))
        
        print("🗄️  Profiling database performance...")
        self.metrics.extend(self.profile_database_performance("legacy_shop.db"))
        
        print("🌐 Profiling network performance...")
        self.metrics.extend(self.profile_network_performance("http://localhost:5000/api/products"))
        
        # Analyze issues
        print("🔍 Analyzing performance issues...")
        issues = self.analyze_performance_issues()
        
        # Generate optimizations
        print("💡 Generating optimization recommendations...")
        optimizations = self.generate_performance_optimizations()
        
        # Generate report
        print("📄 Generating performance report...")
        report_content = self.generate_performance_report()
        
        # Save report
        report_path = Path("reports") / "performance_analysis.md"
        report_path.parent.mkdir(exist_ok=True)
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        # Create visualizations
        print("📊 Creating performance visualizations...")
        chart_paths = self.create_performance_visualizations()
        
        return {
            'metrics': [asdict(m) for m in self.metrics],
            'issues': [asdict(i) for i in issues],
            'optimizations': optimizations,
            'reports': {
                'main': str(report_path),
                'charts': chart_paths
            }
        }

def main():
    """Main function to run performance analysis"""
    print("🚀 Starting Performance Tuning Analysis...")
    
    profiler = PerformanceProfiler()
    results = profiler.run_performance_analysis(duration=10)  # 10 seconds for demo
    
    print("✅ Performance analysis completed!")
    print(f"📊 Metrics collected: {len(results['metrics'])}")
    print(f"⚠️  Issues found: {len(results['issues'])}")
    print(f"💡 Optimizations suggested: {len(results['optimizations'])}")
    print(f"📄 Reports generated: {len(results['reports']['charts']) + 1}")
    
    for report_type, path in results['reports'].items():
        if isinstance(path, list):
            for p in path:
                print(f"  - {report_type}: {p}")
        else:
            print(f"  - {report_type}: {path}")

if __name__ == "__main__":
    main()
