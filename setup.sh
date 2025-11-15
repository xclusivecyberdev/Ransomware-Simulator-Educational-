#!/bin/bash

# Educational Ransomware Simulator - Setup Script
# This script sets up the environment for safe educational use

set -e  # Exit on error

echo "=================================================================="
echo "   Educational Ransomware Simulator - Setup"
echo "=================================================================="
echo ""
echo "⚠️  This tool is for EDUCATIONAL PURPOSES ONLY"
echo ""

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored messages
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

# Check Python version
echo "Checking Python version..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
    REQUIRED_VERSION="3.8"

    if awk "BEGIN {exit !($PYTHON_VERSION >= $REQUIRED_VERSION)}"; then
        print_success "Python $PYTHON_VERSION found (>= 3.8 required)"
    else
        print_error "Python $PYTHON_VERSION found, but >= 3.8 required"
        exit 1
    fi
else
    print_error "Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi

# Create virtual environment
echo ""
echo "Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    print_success "Virtual environment created"
else
    print_warning "Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate
print_success "Virtual environment activated"

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
print_success "pip upgraded"

# Install dependencies
echo ""
echo "Installing dependencies..."
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    print_success "Dependencies installed"
else
    print_error "requirements.txt not found"
    exit 1
fi

# Create sandbox directory
echo ""
echo "Setting up sandbox environment..."
if [ ! -d "sandbox" ]; then
    mkdir -p sandbox
    print_success "Sandbox directory created"
else
    print_warning "Sandbox directory already exists"
fi

# Create sandbox marker
echo ""
echo "Creating sandbox marker..."
touch .sandbox_marker
touch sandbox/.sandbox_marker
print_success "Sandbox markers created"

# Create reports directory
if [ ! -d "sandbox/reports" ]; then
    mkdir -p sandbox/reports
    print_success "Reports directory created"
fi

# Set execute permissions
echo ""
echo "Setting file permissions..."
chmod +x ransomware_simulator.py
chmod +x setup.sh
print_success "Permissions set"

# Verify installation
echo ""
echo "Verifying installation..."
if python3 -c "import cryptography" 2>/dev/null; then
    print_success "Cryptography module verified"
else
    print_error "Cryptography module not found"
    exit 1
fi

# Display completion message
echo ""
echo "=================================================================="
echo "   Setup Complete!"
echo "=================================================================="
echo ""
print_success "Environment is ready for educational use"
echo ""
echo "To get started:"
echo "  1. Activate virtual environment:"
echo "     source venv/bin/activate"
echo ""
echo "  2. Run the simulator:"
echo "     python ransomware_simulator.py"
echo ""
echo "  3. Or read the documentation:"
echo "     - README.md (full documentation)"
echo "     - QUICK_START.md (quick guide)"
echo "     - TRAINING_SCENARIOS.md (training exercises)"
echo ""
print_warning "IMPORTANT: Only use this tool in isolated, authorized environments!"
echo ""
echo "=================================================================="
