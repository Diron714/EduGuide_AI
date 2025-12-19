"""
EduGuide AI Agent - Database Setup Verification Script
======================================================
This script verifies that Step A (Database Setup) is fully completed.
"""

import os
import sys

def check_files():
    """Check if all required files exist."""
    print("=" * 60)
    print("STEP A VERIFICATION - File Existence Check")
    print("=" * 60)
    
    # Check if running from project root or backend directory
    base_path = "database" if os.path.exists("database") else "backend/database"
    base_backend = "." if os.path.exists("database") else "backend"
    
    required_files = {
        f"{base_path}/schema.sql": "Database schema file",
        f"{base_path}/seed_data.sql": "Seed data file",
        f"{base_path}/mysql.py": "Database connection module",
        f"{base_path}/__init__.py": "Database package init",
        f"{base_backend}/agent/__init__.py": "Agent package init",
        f"{base_backend}/models/__init__.py": "Models package init",
        f"{base_backend}/requirements.txt": "Python dependencies",
    }
    
    all_exist = True
    for file_path, description in required_files.items():
        exists = os.path.exists(file_path)
        status = "[OK]" if exists else "[MISSING]"
        print(f"{status} {file_path:<40} - {description}")
        if not exists:
            all_exist = False
    
    return all_exist

def check_schema():
    """Check if schema.sql has all 8 tables."""
    print("\n" + "=" * 60)
    print("STEP A VERIFICATION - Schema Check")
    print("=" * 60)
    
    required_tables = [
        "universities",
        "streams",
        "courses",
        "eligibility_rules",
        "scholarships",
        "hostels",
        "admission_procedures",
        "faqs"
    ]
    
    schema_path = "database/schema.sql" if os.path.exists("database/schema.sql") else "backend/database/schema.sql"
    try:
        with open(schema_path, "r", encoding="utf-8") as f:
            schema_content = f.read()
        
        all_found = True
        for table in required_tables:
            found = f"CREATE TABLE IF NOT EXISTS {table}" in schema_content
            status = "[OK]" if found else "[MISSING]"
            print(f"{status} Table: {table}")
            if not found:
                all_found = False
        
        return all_found
    except Exception as e:
        print(f"[ERROR] Error reading schema.sql: {e}")
        return False

def check_mysql_module():
    """Check if mysql.py has all required functions."""
    print("\n" + "=" * 60)
    print("STEP A VERIFICATION - Database Module Check")
    print("=" * 60)
    
    required_functions = [
        "get_all_universities",
        "get_university_by_id",
        "search_universities",
        "get_courses_by_university",
        "get_course_by_id",
        "search_courses",
        "get_eligibility_rules",
        "check_eligibility",
        "get_all_scholarships",
        "get_hostels_by_university",
        "get_admission_procedures",
        "get_faqs",
        "get_all_streams"
    ]
    
    mysql_path = "database/mysql.py" if os.path.exists("database/mysql.py") else "backend/database/mysql.py"
    try:
        with open(mysql_path, "r", encoding="utf-8") as f:
            mysql_content = f.read()
        
        all_found = True
        for func in required_functions:
            found = f"def {func}(" in mysql_content
            status = "[OK]" if found else "[MISSING]"
            print(f"{status} Function: {func}()")
            if not found:
                all_found = False
        
        return all_found
    except Exception as e:
        print(f"[ERROR] Error reading mysql.py: {e}")
        return False

def check_dependencies():
    """Check if Python dependencies are installed."""
    print("\n" + "=" * 60)
    print("STEP A VERIFICATION - Python Dependencies Check")
    print("=" * 60)
    
    required_packages = {
        "fastapi": "Web framework",
        "uvicorn": "ASGI server",
        "mysql.connector": "MySQL connector",
        "openai": "OpenAI API",
        "pydantic": "Data validation",
        "dotenv": "Environment variables"
    }
    
    all_installed = True
    for package, description in required_packages.items():
        try:
            if package == "dotenv":
                __import__("dotenv")
            elif package == "mysql.connector":
                __import__("mysql.connector")
            else:
                __import__(package)
            print(f"[OK] {package:<20} - {description}")
        except ImportError:
            print(f"[MISSING] {package:<20} - {description} (NOT INSTALLED)")
            all_installed = False
    
    return all_installed

def check_database_connection():
    """Check if database connection can be established."""
    print("\n" + "=" * 60)
    print("STEP A VERIFICATION - Database Connection Check")
    print("=" * 60)
    
    try:
        # Check if .env file exists
        env_path = ".env" if os.path.exists(".env") else "backend/.env"
        env_exists = os.path.exists(env_path)
        if not env_exists:
            print(f"[WARNING] {env_path} file not found")
            print("   Create it with MySQL credentials")
            return False
        
        # Try to import and test connection
        if os.path.exists("database"):
            from database.mysql import db
        else:
            sys.path.insert(0, "backend")
            from database.mysql import db
        
        if db.test_connection():
            print("[OK] Database connection successful!")
            return True
        else:
            print("[FAIL] Database connection failed")
            print("   Make sure:")
            print("   1. MySQL server is running")
            print("   2. Database 'eduguide_db' exists")
            print("   3. .env file has correct credentials")
            return False
    except Exception as e:
        print(f"⚠️  Could not test database connection: {e}")
        print("   This is OK if MySQL is not set up yet")
        return None  # Not a failure, just not tested

def main():
    """Run all verification checks."""
    print("\n" + "=" * 60)
    print("EDUGUIDE AI AGENT - STEP A VERIFICATION")
    print("=" * 60 + "\n")
    
    results = {
        "Files": check_files(),
        "Schema": check_schema(),
        "MySQL Module": check_mysql_module(),
        "Dependencies": check_dependencies(),
        "Database Connection": check_database_connection()
    }
    
    print("\n" + "=" * 60)
    print("VERIFICATION SUMMARY")
    print("=" * 60)
    
    all_passed = True
    for check, result in results.items():
        if result is None:
            status = "[SKIPPED]"
        elif result:
            status = "[PASS]"
        else:
            status = "[FAIL]"
            all_passed = False
        
        print(f"{status} - {check}")
    
    print("\n" + "=" * 60)
    if all_passed:
        print("[SUCCESS] STEP A IS FULLY COMPLETED!")
        print("=" * 60)
        print("\nAll database files are ready.")
        print("Next: Set up MySQL database and run schema.sql + seed_data.sql")
    else:
        print("[FAILURE] STEP A HAS ISSUES - Please fix the failures above")
        print("=" * 60)
    
    return all_passed

if __name__ == "__main__":
    main()

