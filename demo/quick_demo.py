#!/usr/bin/env python3
"""
Quick Demo Script
Fast demonstration of key modernization capabilities
"""

import sys
import time
from pathlib import Path

# Add tools directory to path
tools_dir = Path(__file__).parent.parent / "tools"
sys.path.insert(0, str(tools_dir))

def quick_demo():
    """Run a quick demonstration"""
    print("🚀 Code Modernization Quick Demo")
    print("=" * 50)
    
    # Import and run key tools
    try:
        print("\n1. 🔍 Running Security Scan...")
        from security_scanner import SecurityScanner
        scanner = SecurityScanner(".")
        security_results = scanner.run_security_scan()
        print(f"   Found {security_results['summary']['total']} vulnerabilities")
        
        print("\n2. 🏗️ Running Architecture Review...")
        from architecture_review import ArchitectureAnalyzer
        analyzer = ArchitectureAnalyzer(".")
        arch_results = analyzer.run_analysis()
        print(f"   Analyzed {len(arch_results['dependencies']['modules'])} modules")
        
        print("\n3. ⚡ Running Performance Analysis...")
        from performance_tuning import PerformanceProfiler
        profiler = PerformanceProfiler()
        perf_results = profiler.run_performance_analysis(duration=5)  # Quick 5-second analysis
        print(f"   Collected {len(perf_results['metrics'])} performance metrics")
        
        print("\n4. 🧮 Running Complexity Analysis...")
        from complexity_reducer import ComplexityReducer
        reducer = ComplexityReducer(".")
        complexity_results = reducer.run_complexity_analysis()
        print(f"   Found {complexity_results['summary']['total_issues']} complexity issues")
        
        print("\n5. 📊 Generating Reports...")
        from report_manager import ReportManager
        manager = ReportManager()
        
        # Register reports
        manager.register_report(
            "security_scan", "security", "Security Analysis",
            "Comprehensive security vulnerability scan", "reports/security_report.md",
            security_results['summary']
        )
        
        manager.register_report(
            "architecture_review", "architecture", "Architecture Analysis",
            "Code architecture and dependency analysis", "reports/architecture_review.md",
            {"modules": len(arch_results['dependencies']['modules'])}
        )
        
        manager.register_report(
            "performance_analysis", "performance", "Performance Analysis",
            "Application performance profiling", "reports/performance_analysis.md",
            {"metrics": len(perf_results['metrics'])}
        )
        
        manager.register_report(
            "complexity_analysis", "complexity", "Complexity Analysis",
            "Code complexity reduction analysis", "reports/complexity_analysis.md",
            complexity_results['summary']
        )
        
        report_results = manager.run_report_management()
        print(f"   Generated dashboard: {report_results['dashboard']}")
        
        print("\n✅ Quick Demo Completed!")
        print(f"📊 Overall Modernization Score: {report_results['summary']['overall_metrics']['modernization_score']:.1f}%")
        print(f"🌐 Dashboard: {report_results['dashboard']}")
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        return False
    
    return True

if __name__ == "__main__":
    quick_demo()
