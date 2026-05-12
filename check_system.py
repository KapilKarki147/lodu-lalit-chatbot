"""
Complete System Test & Verification Script
Run this to check if your setup is correct
"""

import subprocess
import sys
import os
from pathlib import Path

def check_python():
    """Check Python version"""
    try:
        version = sys.version_info
        if version.major >= 3 and version.minor >= 8:
            print("✅ Python 3.8+ found:", sys.version)
            return True
        else:
            print("❌ Python 3.8+ required. Current:", sys.version)
            return False
    except Exception as e:
        print("❌ Python check failed:", e)
        return False

def check_node():
    """Check Node.js installation"""
    try:
        result = subprocess.run(['npm', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ npm found:", result.stdout.strip())
            return True
        else:
            print("❌ npm not found")
            return False
    except Exception as e:
        print("❌ Node.js check failed:", e)
        return False

def check_pandas():
    """Check pandas installation"""
    try:
        import pandas
        print("✅ pandas found:", pandas.__version__)
        return True
    except ImportError:
        print("❌ pandas not installed. Run: pip install pandas")
        return False

def check_excel_file():
    """Check if Excel file exists"""
    excel_file = Path("Library Book title List 2025-26 .xlsx")
    if excel_file.exists():
        print(f"✅ Excel file found: {excel_file}")
        return True
    else:
        print(f"❌ Excel file not found: {excel_file}")
        return False

def check_directories():
    """Check if required directories exist"""
    dirs = [
        "backend/app",
        "backend/dataset",
        "frontend/src/components",
        "frontend/src/pages",
        "frontend/src/services",
        "frontend/src/styles"
    ]
    
    all_exist = True
    for dir_path in dirs:
        if Path(dir_path).exists():
            print(f"✅ {dir_path}")
        else:
            print(f"❌ {dir_path} - missing")
            all_exist = False
    
    return all_exist

def check_files():
    """Check if critical files exist"""
    files = [
        "backend/requirements.txt",
        "backend/app/main.py",
        "backend/app/chatbot_engine.py",
        "backend/app/nlp_processor.py",
        "backend/app/data_manager.py",
        "frontend/package.json",
        "frontend/vite.config.js",
        "frontend/src/App.jsx",
        "frontend/src/pages/Chatbot.jsx",
        "convert_data.py",
        "README.md"
    ]
    
    all_exist = True
    for file_path in files:
        if Path(file_path).exists():
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} - missing")
            all_exist = False
    
    return all_exist

def main():
    print("=" * 60)
    print("AIDS Library Chatbot - System Verification")
    print("=" * 60)
    print()
    
    checks = [
        ("Python Version", check_python),
        ("Node.js/npm", check_node),
        ("Pandas Library", check_pandas),
        ("Excel File", check_excel_file),
        ("Directories", check_directories),
        ("Files", check_files),
    ]
    
    results = []
    for name, check_func in checks:
        print(f"\n📋 Checking {name}...")
        print("-" * 40)
        results.append((name, check_func()))
    
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {name}")
    
    all_passed = all(result for _, result in results)
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✅ All checks passed! Ready to run.")
        print("\nNext steps:")
        print("1. python convert_data.py")
        print("2. cd backend && python -m uvicorn app.main:app --reload")
        print("3. cd frontend && npm run dev")
        print("4. Open http://localhost:5173")
    else:
        print("❌ Some checks failed. Please fix the issues above.")
    print("=" * 60)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
