#!/usr/bin/env python3
"""
Simple AI Processing Installation Script
Installs Ollama and all required dependencies for AI audit processing.
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def main():
    """Main installation function"""
    print("🤖 AI Processing Installation Script")
    print("=" * 50)
    print("This will install Ollama and all required dependencies.")
    print()
    
    # Check if we're in the right directory
    if not os.path.exists('backend/requirements.txt'):
        print("❌ Please run this script from the project root directory")
        return False
    
    # Install Python dependencies
    print("📦 Installing Python dependencies...")
    if not run_command("cd backend && pip install -r requirements.txt", "Installing Python packages"):
        return False
    
    # Check if Ollama is installed
    print("🔍 Checking if Ollama is installed...")
    try:
        result = subprocess.run(['ollama', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Ollama is already installed")
        else:
            print("❌ Ollama is not installed")
            print("Please install Ollama from https://ollama.ai")
            print("Then run this script again")
            return False
    except FileNotFoundError:
        print("❌ Ollama is not installed")
        print("Please install Ollama from https://ollama.ai")
        print("Then run this script again")
        return False
    
    # Download the AI model
    print("📥 Downloading AI model (this may take a few minutes)...")
    if not run_command("ollama pull llama3.2:3b", "Downloading llama3.2:3b model"):
        return False
    
    # Start Ollama service
    print("🚀 Starting Ollama service...")
    print("Note: Keep Ollama running with 'ollama serve' in a separate terminal")
    
    print("\n🎉 Installation completed successfully!")
    print("\n📋 Next steps:")
    print("1. Start Ollama: ollama serve")
    print("2. Start your Django application")
    print("3. Upload audit documents and click 'Start AI Analysis'")
    print("\n💡 Keep Ollama running in the background for AI processing to work")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
