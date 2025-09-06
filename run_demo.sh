#!/bin/bash

# Code Modernization Hackathon Demo Runner
# This script sets up and runs the complete demo

set -e  # Exit on any error

echo "🚀 Code Modernization Hackathon Demo Setup"
echo "=========================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

# Check if Python is installed
check_python() {
    if command -v python3 &> /dev/null; then
        PYTHON_CMD="python3"
    elif command -v python &> /dev/null; then
        PYTHON_CMD="python"
    else
        print_error "Python is not installed. Please install Python 3.8+"
        exit 1
    fi
    
    # Check Python version
    PYTHON_VERSION=$($PYTHON_CMD --version 2>&1 | cut -d' ' -f2)
    print_status "Python $PYTHON_VERSION found"
}

# Check if pip is installed
check_pip() {
    if ! command -v pip3 &> /dev/null && ! command -v pip &> /dev/null; then
        print_error "pip is not installed. Please install pip"
        exit 1
    fi
    print_status "pip found"
}

# Install dependencies
install_dependencies() {
    print_info "Installing dependencies..."
    
    if [ -f "requirements.txt" ]; then
        $PYTHON_CMD -m pip install -r requirements.txt --quiet
        print_status "Dependencies installed"
    else
        print_warning "requirements.txt not found, skipping dependency installation"
    fi
}

# Create necessary directories
create_directories() {
    print_info "Creating necessary directories..."
    
    mkdir -p reports
    mkdir -p docs
    mkdir -p logs
    
    print_status "Directories created"
}

# Make scripts executable
make_executable() {
    print_info "Making scripts executable..."
    
    chmod +x demo/*.py
    chmod +x tools/*.py
    
    print_status "Scripts made executable"
}

# Check for Redis (optional)
check_redis() {
    if command -v redis-server &> /dev/null; then
        print_status "Redis found"
        return 0
    else
        print_warning "Redis not found. Some features may not work properly."
        print_info "To install Redis:"
        print_info "  macOS: brew install redis"
        print_info "  Ubuntu: sudo apt install redis-server"
        print_info "  Docker: docker run -d -p 6379:6379 redis"
        return 1
    fi
}

# Run the demo
run_demo() {
    print_info "Starting Code Modernization Demo..."
    echo ""
    
    # Ask user which demo to run
    echo "Select demo type:"
    echo "1) Full Demo (15-20 minutes)"
    echo "2) Quick Demo (5-10 minutes)"
    echo "3) Start Services Only"
    echo "4) Individual Tool Demo"
    echo ""
    read -p "Enter your choice (1-4): " choice
    
    case $choice in
        1)
            print_info "Running Full Demo..."
            $PYTHON_CMD demo/run_demo.py
            ;;
        2)
            print_info "Running Quick Demo..."
            $PYTHON_CMD demo/quick_demo.py
            ;;
        3)
            print_info "Starting Services..."
            $PYTHON_CMD demo/start_services.py
            ;;
        4)
            run_individual_demo
            ;;
        *)
            print_error "Invalid choice. Running Full Demo by default."
            $PYTHON_CMD demo/run_demo.py
            ;;
    esac
}

# Run individual tool demo
run_individual_demo() {
    echo ""
    echo "Select tool to demo:"
    echo "1) Code Modernization"
    echo "2) Security Scanner"
    echo "3) Architecture Review"
    echo "4) Performance Tuning"
    echo "5) Complexity Reduction"
    echo "6) Document Generation"
    echo "7) Report Management"
    echo ""
    read -p "Enter your choice (1-7): " tool_choice
    
    case $tool_choice in
        1)
            print_info "Running Code Modernization..."
            $PYTHON_CMD tools/modernize.py
            ;;
        2)
            print_info "Running Security Scanner..."
            $PYTHON_CMD tools/security_scanner.py
            ;;
        3)
            print_info "Running Architecture Review..."
            $PYTHON_CMD tools/architecture_review.py
            ;;
        4)
            print_info "Running Performance Tuning..."
            $PYTHON_CMD tools/performance_tuning.py
            ;;
        5)
            print_info "Running Complexity Reduction..."
            $PYTHON_CMD tools/complexity_reducer.py
            ;;
        6)
            print_info "Running Document Generation..."
            $PYTHON_CMD tools/document_generator.py
            ;;
        7)
            print_info "Running Report Management..."
            $PYTHON_CMD tools/report_manager.py
            ;;
        *)
            print_error "Invalid choice. Running Security Scanner by default."
            $PYTHON_CMD tools/security_scanner.py
            ;;
    esac
}

# Show results
show_results() {
    echo ""
    print_info "Demo completed! Here's what was generated:"
    echo ""
    
    if [ -d "reports" ]; then
        echo "📊 Reports generated:"
        ls -la reports/*.md 2>/dev/null | while read line; do
            echo "   • $line"
        done
        echo ""
    fi
    
    if [ -d "docs" ]; then
        echo "📚 Documentation generated:"
        ls -la docs/*.md 2>/dev/null | while read line; do
            echo "   • $line"
        done
        echo ""
    fi
    
    if [ -f "reports/index.html" ]; then
        echo "🌐 Interactive Dashboard:"
        echo "   • Open reports/index.html in your browser"
        echo ""
    fi
    
    echo "🎯 Next Steps:"
    echo "   1. Review the generated reports"
    echo "   2. Check the documentation"
    echo "   3. Open the interactive dashboard"
    echo "   4. Explore the CI/CD pipeline"
    echo "   5. Run the modern system: uvicorn modern.main:app --reload"
}

# Main execution
main() {
    echo ""
    print_info "Setting up Code Modernization Demo..."
    echo ""
    
    # Pre-flight checks
    check_python
    check_pip
    check_redis
    
    # Setup
    create_directories
    make_executable
    install_dependencies
    
    echo ""
    print_status "Setup completed successfully!"
    echo ""
    
    # Run demo
    run_demo
    
    # Show results
    show_results
    
    echo ""
    print_status "Demo completed! Thank you for exploring Code Modernization! 🚀"
}

# Run main function
main "$@"
