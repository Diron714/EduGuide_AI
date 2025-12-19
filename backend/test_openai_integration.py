"""
EduGuide AI Agent - OpenAI Integration Test
===========================================
Test that OpenAI API is properly configured and being used.
"""

import sys
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import settings
from agent.nlp import detect_intent, extract_entities
from agent.agent import process_query


def test_openai_config():
    """Test OpenAI configuration."""
    print("=" * 60)
    print("OPENAI INTEGRATION TEST")
    print("=" * 60)
    print()
    
    # Check configuration
    print("1. Configuration Check")
    print("-" * 60)
    print(f"OPENAI_API_KEY: {'Set' if settings.OPENAI_API_KEY else 'Not Set'}")
    print(f"OPENAI_MODEL: {settings.OPENAI_MODEL}")
    print(f"OPENAI_MAX_TOKENS: {settings.OPENAI_MAX_TOKENS}")
    print(f"OPENAI_TEMPERATURE: {settings.OPENAI_TEMPERATURE}")
    print()
    
    if not settings.OPENAI_API_KEY:
        print("[WARNING] OPENAI_API_KEY not found in .env file")
        print("The agent will use rule-based fallback.")
        return False
    
    if settings.OPENAI_API_KEY == "sk-your-key-here":
        print("[WARNING] OPENAI_API_KEY appears to be a placeholder")
        print("Please update it with your actual API key.")
        return False
    
    print("[OK] OpenAI API key is configured")
    print()
    return True


def test_openai_client():
    """Test OpenAI client initialization."""
    print("2. OpenAI Client Test")
    print("-" * 60)
    
    try:
        from openai import OpenAI
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        
        # Test with a simple request
        print("Testing OpenAI API connection...")
        response = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are a test assistant."},
                {"role": "user", "content": "Say 'OK' if you can read this."}
            ],
            max_tokens=10
        )
        
        result = response.choices[0].message.content.strip()
        print(f"[OK] OpenAI API is working! Response: {result}")
        print()
        return True
    
    except Exception as e:
        print(f"[ERROR] OpenAI API test failed: {e}")
        print()
        return False


def test_intent_detection():
    """Test intent detection with OpenAI."""
    print("3. Intent Detection Test (OpenAI)")
    print("-" * 60)
    
    test_query = "Am I eligible for University of Colombo Computer Science with Z-score 1.85?"
    print(f"Query: {test_query}")
    print()
    
    try:
        result = detect_intent(test_query)
        
        intent = result.get("intent", "unknown")
        confidence = result.get("confidence", 0.0)
        method = result.get("method", "unknown")
        
        print(f"Intent: {intent}")
        print(f"Confidence: {confidence:.2f}")
        print(f"Method: {method}")
        print()
        
        if method == "openai":
            print("[OK] Using OpenAI for intent detection!")
            return True
        else:
            print("[WARNING] Using rule-based fallback instead of OpenAI")
            print("This might indicate an issue with OpenAI API.")
            return False
    
    except Exception as e:
        print(f"[ERROR] Intent detection failed: {e}")
        print()
        return False


def test_entity_extraction():
    """Test entity extraction with OpenAI."""
    print("4. Entity Extraction Test (OpenAI)")
    print("-" * 60)
    
    test_query = "Am I eligible for University of Colombo Computer Science with Z-score 1.85?"
    intent = "eligibility_check"
    
    print(f"Query: {test_query}")
    print(f"Intent: {intent}")
    print()
    
    try:
        entities = extract_entities(test_query, intent)
        
        print("Extracted Entities:")
        for key, value in entities.items():
            if value:  # Only show non-empty values
                print(f"  {key}: {value}")
        print()
        
        # Check if key entities were extracted
        if entities.get("university") or entities.get("course") or entities.get("z_score"):
            print("[OK] Entities extracted successfully!")
            return True
        else:
            print("[WARNING] No entities extracted")
            return False
    
    except Exception as e:
        print(f"[ERROR] Entity extraction failed: {e}")
        print()
        return False


def test_full_agent():
    """Test full agent pipeline with OpenAI."""
    print("5. Full Agent Pipeline Test")
    print("-" * 60)
    
    test_query = "What is Z-score and how is it calculated?"
    print(f"Query: {test_query}")
    print()
    
    try:
        result = process_query(test_query)
        
        intent = result.get("intent", "unknown")
        confidence = result.get("confidence", 0.0)
        response = result.get("response", "")
        
        print(f"Intent: {intent}")
        print(f"Confidence: {confidence:.2f}")
        print(f"Response length: {len(response)} characters")
        print()
        print("Response preview:")
        print(response[:200] + "..." if len(response) > 200 else response)
        print()
        
        if confidence >= 0.7:
            print("[OK] High confidence response generated!")
            return True
        else:
            print("[WARNING] Low confidence - might be using fallback")
            return False
    
    except Exception as e:
        print(f"[ERROR] Agent pipeline failed: {e}")
        print()
        return False


def main():
    """Run all tests."""
    print()
    print("=" * 60)
    print("EDUGUIDE AI AGENT - OPENAI INTEGRATION TEST")
    print("=" * 60)
    print()
    
    results = []
    
    # Test 1: Configuration
    results.append(("Configuration", test_openai_config()))
    
    if not results[0][1]:
        print("[STOPPING] OpenAI not configured. Skipping remaining tests.")
        print()
        print("To enable OpenAI:")
        print("1. Create backend/.env file")
        print("2. Add: OPENAI_API_KEY=sk-your-actual-key")
        print("3. Restart the application")
        return
    
    # Test 2: Client
    results.append(("OpenAI Client", test_openai_client()))
    
    if not results[1][1]:
        print("[WARNING] OpenAI API connection failed.")
        print("The agent will use rule-based fallback.")
        print()
        return
    
    # Test 3: Intent Detection
    results.append(("Intent Detection", test_intent_detection()))
    
    # Test 4: Entity Extraction
    results.append(("Entity Extraction", test_entity_extraction()))
    
    # Test 5: Full Pipeline
    results.append(("Full Pipeline", test_full_agent()))
    
    # Summary
    print("=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    print()
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} {name}")
    
    print()
    print(f"Tests passed: {passed}/{total}")
    print()
    
    if passed == total:
        print("[SUCCESS] OpenAI integration is working perfectly!")
        print("The agent will now use OpenAI for better accuracy.")
    elif passed >= 3:
        print("[PARTIAL] OpenAI is partially working.")
        print("Some features may use fallback methods.")
    else:
        print("[WARNING] OpenAI integration has issues.")
        print("The agent will use rule-based fallback.")


if __name__ == "__main__":
    main()

