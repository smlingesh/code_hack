#!/usr/bin/env python3
"""
Service Starter Script
Starts all services for the demo
"""

import subprocess
import time
import signal
import sys
from pathlib import Path

class ServiceManager:
    """Manages demo services"""
    
    def __init__(self):
        self.processes = []
        self.project_root = Path(__file__).parent.parent
        
    def start_redis(self):
        """Start Redis server"""
        print("🔄 Starting Redis server...")
        try:
            # Try to start Redis
            process = subprocess.Popen(['redis-server'], 
                                     stdout=subprocess.DEVNULL, 
                                     stderr=subprocess.DEVNULL)
            self.processes.append(('redis-server', process))
            time.sleep(2)  # Give Redis time to start
            print("   ✅ Redis started")
            return True
        except FileNotFoundError:
            print("   ⚠️  Redis not found. Install Redis or use Docker.")
            return False
    
    def start_legacy_system(self):
        """Start legacy Flask system"""
        print("🔄 Starting legacy Flask system...")
        try:
            process = subprocess.Popen([
                sys.executable, 'legacy/app.py'
            ], cwd=self.project_root, 
               stdout=subprocess.DEVNULL, 
               stderr=subprocess.DEVNULL)
            self.processes.append(('legacy-flask', process))
            time.sleep(3)  # Give Flask time to start
            print("   ✅ Legacy system started on http://localhost:5000")
            return True
        except Exception as e:
            print(f"   ❌ Failed to start legacy system: {e}")
            return False
    
    def start_modern_system(self):
        """Start modern FastAPI system"""
        print("🔄 Starting modern FastAPI system...")
        try:
            process = subprocess.Popen([
                sys.executable, '-m', 'uvicorn', 'modern.main:app', 
                '--host', '0.0.0.0', '--port', '8000', '--reload'
            ], cwd=self.project_root,
               stdout=subprocess.DEVNULL,
               stderr=subprocess.DEVNULL)
            self.processes.append(('modern-fastapi', process))
            time.sleep(3)  # Give FastAPI time to start
            print("   ✅ Modern system started on http://localhost:8000")
            return True
        except Exception as e:
            print(f"   ❌ Failed to start modern system: {e}")
            return False
    
    def start_dashboard(self):
        """Start dashboard server"""
        print("🔄 Starting dashboard server...")
        try:
            # Simple HTTP server for the dashboard
            process = subprocess.Popen([
                sys.executable, '-m', 'http.server', '8080'
            ], cwd=self.project_root / 'reports',
               stdout=subprocess.DEVNULL,
               stderr=subprocess.DEVNULL)
            self.processes.append(('dashboard', process))
            time.sleep(1)
            print("   ✅ Dashboard started on http://localhost:8080")
            return True
        except Exception as e:
            print(f"   ❌ Failed to start dashboard: {e}")
            return False
    
    def stop_all_services(self):
        """Stop all running services"""
        print("\n🛑 Stopping all services...")
        for name, process in self.processes:
            try:
                process.terminate()
                process.wait(timeout=5)
                print(f"   ✅ {name} stopped")
            except subprocess.TimeoutExpired:
                process.kill()
                print(f"   ⚠️  {name} force killed")
            except Exception as e:
                print(f"   ❌ Error stopping {name}: {e}")
        
        self.processes.clear()
    
    def signal_handler(self, signum, frame):
        """Handle interrupt signals"""
        print(f"\n🛑 Received signal {signum}")
        self.stop_all_services()
        sys.exit(0)
    
    def run_demo_services(self):
        """Run all demo services"""
        print("🚀 Starting Code Modernization Demo Services")
        print("=" * 50)
        
        # Set up signal handlers
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
        
        # Start services
        services_started = 0
        
        if self.start_redis():
            services_started += 1
        
        if self.start_legacy_system():
            services_started += 1
        
        if self.start_modern_system():
            services_started += 1
        
        if self.start_dashboard():
            services_started += 1
        
        print(f"\n✅ {services_started} services started successfully!")
        print("\n🌐 Available Services:")
        print("   • Legacy System: http://localhost:5000")
        print("   • Modern System: http://localhost:8000")
        print("   • API Docs: http://localhost:8000/docs")
        print("   • Dashboard: http://localhost:8080")
        
        print("\n📋 Demo Commands:")
        print("   # Test legacy system")
        print("   curl http://localhost:5000/api/products")
        print("")
        print("   # Test modern system")
        print("   curl http://localhost:8000/api/products")
        print("")
        print("   # Register user")
        print("   curl -X POST http://localhost:8000/api/auth/register \\")
        print("     -H 'Content-Type: application/json' \\")
        print("     -d '{\"username\":\"test\",\"email\":\"test@example.com\",\"password\":\"password123\"}'")
        print("")
        print("   # Login")
        print("   curl -X POST http://localhost:8000/api/auth/login \\")
        print("     -H 'Content-Type: application/json' \\")
        print("     -d '{\"username\":\"test\",\"password\":\"password123\"}'")
        
        print(f"\n⏳ Services running... Press Ctrl+C to stop")
        
        try:
            # Keep services running
            while True:
                time.sleep(1)
                
                # Check if any process died
                for name, process in self.processes[:]:
                    if process.poll() is not None:
                        print(f"⚠️  {name} process died")
                        self.processes.remove((name, process))
                        
        except KeyboardInterrupt:
            pass
        finally:
            self.stop_all_services()

def main():
    """Main function"""
    manager = ServiceManager()
    manager.run_demo_services()

if __name__ == "__main__":
    main()
