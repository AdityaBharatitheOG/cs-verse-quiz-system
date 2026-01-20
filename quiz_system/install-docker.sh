#!/bin/bash

echo "🐳 Quiz System - Docker Installation Script"
echo "=========================================="

# Check if running on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ This script is for macOS only"
    exit 1
fi

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check if Homebrew is installed
if ! command_exists brew; then
    echo "📦 Installing Homebrew..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    
    # Add Homebrew to PATH for Apple Silicon Macs
    if [[ $(uname -m) == "arm64" ]]; then
        echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
        eval "$(/opt/homebrew/bin/brew shellenv)"
    fi
else
    echo "✅ Homebrew is already installed"
fi

# Check if Docker is installed
if ! command_exists docker; then
    echo "🐳 Installing Docker Desktop..."
    brew install --cask docker
    
    echo "🚀 Starting Docker Desktop..."
    open /Applications/Docker.app
    
    echo "⏳ Waiting for Docker to start..."
    echo "   Please wait for Docker Desktop to fully start before continuing."
    echo "   You'll see the Docker whale icon in your menu bar when it's ready."
    
    # Wait for Docker daemon to start
    while ! docker system info > /dev/null 2>&1; do
        echo "   Still waiting for Docker to start..."
        sleep 5
    done
    
    echo "✅ Docker is now running!"
else
    echo "✅ Docker is already installed"
fi

# Verify installation
echo ""
echo "🔍 Verifying installation..."
docker --version
docker-compose --version

echo ""
echo "🎉 Installation complete!"
echo ""
echo "Next steps:"
echo "1. Navigate to the quiz_system directory: cd quiz_system"
echo "2. Run the development environment: docker-compose up --build"
echo "3. Access the app at: http://localhost"
echo ""
echo "For more details, see README-Docker.md"