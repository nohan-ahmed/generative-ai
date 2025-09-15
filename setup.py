#!/usr/bin/env python3
"""
Setup script for LangChain Practice Repository
Run this script to set up your development environment
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        sys.exit(1)

def setup_environment():
    """Set up environment variables"""
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if not env_file.exists() and env_example.exists():
        print("🔧 Setting up environment variables...")
        env_file.write_text(env_example.read_text())
        print("✅ Created .env file from template")
        print("⚠️  Please edit .env file and add your API keys")
    elif env_file.exists():
        print("✅ Environment file already exists")
    else:
        print("❌ No .env.example file found")

def create_directories():
    """Create necessary directories"""
    directories = [
        "data",
        "logs",
        "tests",
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    
    print("✅ Created necessary directories")

def test_setup():
    """Test if setup is working"""
    print("🧪 Testing setup...")
    
    # Check if we can import required packages
    try:
        import langchain
        import environs
        print("✅ Core packages imported successfully")
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    
    # Check if .env file has required keys
    env_file = Path(".env")
    if env_file.exists():
        content = env_file.read_text()
        required_keys = ["GOOGLE_API_KEY", "OPENAI_API_KEY", "HUGGINGFACEHUB_API_TOKEN"]
        missing_keys = []
        
        for key in required_keys:
            if f'{key}="your_' in content or key not in content:
                missing_keys.append(key)
        
        if missing_keys:
            print(f"⚠️  Please set these API keys in .env: {', '.join(missing_keys)}")
        else:
            print("✅ API keys appear to be configured")
    
    return True

def main():
    """Main setup function"""
    print("🚀 Setting up LangChain Practice Repository")
    print("=" * 50)
    
    check_python_version()
    install_dependencies()
    setup_environment()
    create_directories()
    
    if test_setup():
        print("\n🎉 Setup completed successfully!")
        print("\nNext steps:")
        print("1. Edit .env file and add your API keys")
        print("2. Run a test example: python examples/basic/test.py")
        print("3. Check out docs/LEARNING_PATH.md for guided learning")
    else:
        print("\n❌ Setup completed with warnings")
        print("Please check the issues above before proceeding")

if __name__ == "__main__":
    main()