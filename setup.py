#!/usr/bin/env python3
"""
Setup script for AI-Driven Logistics Optimization Dashboard
"""

import subprocess
import sys
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False

def create_env_file():
    """Create .env file from template"""
    env_template = Path("env_example.txt")
    env_file = Path(".env")
    
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    if env_template.exists():
        print("📝 Creating .env file from template...")
        try:
            with open(env_template, 'r') as f:
                content = f.read()
            
            with open(env_file, 'w') as f:
                f.write(content)
            
            print("✅ .env file created successfully")
            print("⚠️  Please edit .env file with your database credentials")
            return True
        except Exception as e:
            print(f"❌ Error creating .env file: {e}")
            return False
    else:
        print("⚠️  env_example.txt not found, creating basic .env file...")
        try:
            with open(env_file, 'w') as f:
                f.write("""# Database Configuration
DB_HOST=localhost
DB_PORT=3306
DB_NAME=logistics_dashboard
DB_USER=root
DB_PASSWORD=your_password

# Application Configuration
DEBUG=True
HOST=0.0.0.0
PORT=8050
""")
            print("✅ Basic .env file created")
            print("⚠️  Please edit .env file with your database credentials")
            return True
        except Exception as e:
            print(f"❌ Error creating .env file: {e}")
            return False

def setup_database():
    """Set up database (optional)"""
    print("\n🗄️  Database Setup")
    print("Note: This step is optional. The dashboard can run with sample data.")
    
    response = input("Do you want to set up MySQL database? (y/N): ").lower().strip()
    
    if response in ['y', 'yes']:
        try:
            print("🔧 Setting up database...")
            subprocess.check_call([sys.executable, "database/setup.py"])
            print("✅ Database setup completed")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Error setting up database: {e}")
            print("⚠️  You can still run the dashboard with sample data")
            return False
    else:
        print("⏭️  Skipping database setup")
        return True

def run_tests():
    """Run basic tests"""
    print("\n🧪 Running basic tests...")
    
    try:
        # Test imports
        import dash
        import pandas as pd
        import plotly
        import numpy as np
        print("✅ All required packages imported successfully")
        
        # Test data generation
        from utils.data_generator import LogisticsDataGenerator
        generator = LogisticsDataGenerator()
        data = generator.generate_real_time_delivery_data(10)
        print(f"✅ Sample data generated: {len(data)} records")
        
        print("✅ All tests passed")
        return True
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 AI-Driven Logistics Optimization Dashboard Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    # Create .env file
    if not create_env_file():
        sys.exit(1)
    
    # Setup database (optional)
    setup_database()
    
    # Run tests
    if not run_tests():
        print("⚠️  Some tests failed, but you can still try running the dashboard")
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Edit .env file with your database credentials (if using MySQL)")
    print("2. Run the dashboard: python app.py")
    print("3. Open your browser and go to: http://localhost:8050")
    print("\n📚 For more information, see README.md")

if __name__ == "__main__":
    main()
