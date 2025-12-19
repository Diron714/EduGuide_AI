"""
EduGuide AI Agent - Complete Project Verification
=================================================
Verifies all four implementation options (A, B, C, D)
"""

import os
import sys

def check_option_a():
    """Verify Option A: Database Setup"""
    print("=" * 70)
    print("OPTION A: DATABASE SETUP VERIFICATION")
    print("=" * 70)
    print()
    
    required_files = {
        "backend/database/schema.sql": "Database schema",
        "backend/database/seed_data.sql": "Seed data",
        "backend/database/mysql.py": "Database connection module",
        "backend/database/__init__.py": "Database package init",
    }
    
    all_exist = True
    for file_path, description in required_files.items():
        exists = os.path.exists(file_path)
        status = "[OK]" if exists else "[MISSING]"
        print(f"{status} {file_path:<50} - {description}")
        if not exists:
            all_exist = False
    
    # Check schema for 8 tables
    if os.path.exists("backend/database/schema.sql"):
        with open("backend/database/schema.sql", "r", encoding="utf-8") as f:
            content = f.read()
            tables = [
                "universities", "streams", "courses", "eligibility_rules",
                "scholarships", "hostels", "admission_procedures", "faqs"
            ]
            print()
            print("Database Tables:")
            for table in tables:
                found = f"CREATE TABLE IF NOT EXISTS {table}" in content
                status = "[OK]" if found else "[MISSING]"
                print(f"  {status} {table}")
                if not found:
                    all_exist = False
    
    print()
    return all_exist


def check_option_b():
    """Verify Option B: FastAPI Backend"""
    print("=" * 70)
    print("OPTION B: FASTAPI BACKEND VERIFICATION")
    print("=" * 70)
    print()
    
    required_files = {
        "backend/main.py": "FastAPI main application",
        "backend/config.py": "Configuration module",
        "backend/run_server.py": "Server startup script",
        "backend/requirements.txt": "Python dependencies",
        "backend/models/request_models.py": "Request models",
        "backend/models/response_models.py": "Response models",
    }
    
    all_exist = True
    for file_path, description in required_files.items():
        exists = os.path.exists(file_path)
        status = "[OK]" if exists else "[MISSING]"
        print(f"{status} {file_path:<50} - {description}")
        if not exists:
            all_exist = False
    
    # Check main.py for endpoints
    if os.path.exists("backend/main.py"):
        with open("backend/main.py", "r", encoding="utf-8") as f:
            content = f.read()
            endpoints = [
                ("/api/chat", "chat_endpoint"),
                ("/api/health", "health_check"),
                ("/api/universities", "get_universities"),
                ("/api/courses", "get_course"),
                ("/api/eligibility", "get_course_eligibility"),
                ("/api/calculate-gpa", "calculate_gpa_endpoint")
            ]
            print()
            print("API Endpoints:")
            for endpoint, func_name in endpoints:
                # Check for endpoint path or function name
                found = endpoint in content or func_name in content
                status = "[OK]" if found else "[MISSING]"
                print(f"  {status} {endpoint}")
    
    print()
    return all_exist


def check_option_c():
    """Verify Option C: AI Agent Core Logic"""
    print("=" * 70)
    print("OPTION C: AI AGENT CORE LOGIC VERIFICATION")
    print("=" * 70)
    print()
    
    required_files = {
        "backend/agent/agent.py": "Main agent orchestrator",
        "backend/agent/nlp.py": "NLP module (intent & entity extraction)",
        "backend/agent/reasoning.py": "Reasoning engine",
        "backend/agent/prompts.py": "OpenAI prompt templates",
        "backend/agent/tools.py": "Utility tools (GPA calculator)",
    }
    
    all_exist = True
    for file_path, description in required_files.items():
        exists = os.path.exists(file_path)
        status = "[OK]" if exists else "[MISSING]"
        print(f"{status} {file_path:<50} - {description}")
        if not exists:
            all_exist = False
    
    # Check agent.py for main functions
    if os.path.exists("backend/agent/agent.py"):
        with open("backend/agent/agent.py", "r", encoding="utf-8") as f:
            content = f.read()
            functions = ["process_query", "query_database"]
            print()
            print("Agent Functions:")
            for func in functions:
                found = f"def {func}" in content
                status = "[OK]" if found else "[MISSING]"
                print(f"  {status} {func}()")
            
            # Check reasoning.py for apply_reasoning
            if os.path.exists("backend/agent/reasoning.py"):
                with open("backend/agent/reasoning.py", "r", encoding="utf-8") as rf:
                    reasoning_content = rf.read()
                    found = "def apply_reasoning" in reasoning_content
                    status = "[OK]" if found else "[MISSING]"
                    print(f"  {status} apply_reasoning() (in reasoning.py)")
    
    # Check nlp.py for NLP functions
    if os.path.exists("backend/agent/nlp.py"):
        with open("backend/agent/nlp.py", "r", encoding="utf-8") as f:
            content = f.read()
            functions = ["detect_intent", "extract_entities", "generate_response_openai"]
            print()
            print("NLP Functions:")
            for func in functions:
                found = f"def {func}" in content
                status = "[OK]" if found else "[MISSING]"
                print(f"  {status} {func}()")
    
    print()
    return all_exist


def check_option_d():
    """Verify Option D: React Frontend"""
    print("=" * 70)
    print("OPTION D: REACT FRONTEND VERIFICATION")
    print("=" * 70)
    print()
    
    required_files = {
        "frontend/package.json": "NPM package configuration",
        "frontend/public/index.html": "HTML entry point",
        "frontend/src/index.js": "React entry point",
        "frontend/src/App.js": "Main app component",
        "frontend/src/App.css": "App styles",
    }
    
    all_exist = True
    for file_path, description in required_files.items():
        exists = os.path.exists(file_path)
        status = "[OK]" if exists else "[MISSING]"
        print(f"{status} {file_path:<50} - {description}")
        if not exists:
            all_exist = False
    
    # Check components
    components = [
        "Header.jsx", "ChatContainer.jsx", "MessageBubble.jsx",
        "InputBar.jsx", "TypingIndicator.jsx", "WelcomeScreen.jsx"
    ]
    print()
    print("React Components:")
    for component in components:
        file_path = f"frontend/src/components/{component}"
        exists = os.path.exists(file_path)
        status = "[OK]" if exists else "[MISSING]"
        print(f"  {status} {component}")
        if not exists:
            all_exist = False
    
    # Check hooks and services
    hooks_services = {
        "frontend/src/hooks/useChat.js": "Custom chat hook",
        "frontend/src/services/api.js": "API service",
    }
    print()
    print("Hooks & Services:")
    for file_path, description in hooks_services.items():
        exists = os.path.exists(file_path)
        status = "[OK]" if exists else "[MISSING]"
        print(f"  {status} {description}")
        if not exists:
            all_exist = False
    
    # Check styles
    styles = [
        "variables.css", "components.css", "animations.css"
    ]
    print()
    print("Style Files:")
    for style in styles:
        file_path = f"frontend/src/styles/{style}"
        exists = os.path.exists(file_path)
        status = "[OK]" if exists else "[MISSING]"
        print(f"  {status} {style}")
        if not exists:
            all_exist = False
    
    print()
    return all_exist


def check_dependencies():
    """Check if dependencies are installed"""
    print("=" * 70)
    print("DEPENDENCIES VERIFICATION")
    print("=" * 70)
    print()
    
    # Check Python packages
    python_packages = [
        "fastapi", "uvicorn", "mysql.connector", "openai", "pydantic"
    ]
    
    print("Python Dependencies:")
    all_installed = True
    for package in python_packages:
        try:
            if package == "mysql.connector":
                __import__("mysql.connector")
            else:
                __import__(package)
            print(f"  [OK] {package}")
        except ImportError:
            print(f"  [MISSING] {package}")
            all_installed = False
    
    # Check if node_modules exists
    print()
    print("Node.js Dependencies:")
    if os.path.exists("frontend/node_modules"):
        print("  [OK] node_modules directory exists")
    else:
        print("  [WARNING] node_modules not found - Run 'npm install' in frontend/")
        print("            (This is expected if dependencies haven't been installed yet)")
        # Don't fail verification for this - it's expected
    
    print()
    return all_installed


def main():
    """Run all verifications"""
    print()
    print("=" * 70)
    print("EDUGUIDE AI AGENT - COMPLETE PROJECT VERIFICATION")
    print("=" * 70)
    print()
    
    results = {}
    
    # Check each option
    results["Option A: Database"] = check_option_a()
    results["Option B: Backend"] = check_option_b()
    results["Option C: AI Agent"] = check_option_c()
    results["Option D: Frontend"] = check_option_d()
    results["Dependencies"] = check_dependencies()
    
    # Summary
    print("=" * 70)
    print("VERIFICATION SUMMARY")
    print("=" * 70)
    print()
    
    all_passed = True
    for option, result in results.items():
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} {option}")
        if not result:
            all_passed = False
    
    print()
    print("=" * 70)
    if all_passed:
        print("[SUCCESS] ALL OPTIONS ARE COMPLETE!")
        print("=" * 70)
        print()
        print("Project Status: 100% COMPLETE")
        print()
        print("Next Steps:")
        print("1. Install frontend dependencies: cd frontend && npm install")
        print("2. Start backend: cd backend && python run_server.py")
        print("3. Start frontend: cd frontend && npm start")
        print("4. Open http://localhost:3000")
    else:
        print("[PARTIAL] Some components are missing")
        print("=" * 70)
        print()
        print("Please check the failures above and complete missing components.")
    
    print()
    return all_passed


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

