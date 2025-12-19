"""
EduGuide AI Agent - Test Script
================================
Test the complete AI agent pipeline.
"""

import sys
import os

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent.agent import process_query


def test_agent():
    """Test the AI agent with sample queries."""
    
    print("=" * 60)
    print("EDUGUIDE AI AGENT - TEST SUITE")
    print("=" * 60)
    print()
    
    test_cases = [
        {
            "query": "Hello",
            "expected_intent": "greeting"
        },
        {
            "query": "What is Z-score?",
            "expected_intent": "z_score_explanation"
        },
        {
            "query": "Am I eligible for University of Colombo Computer Science with Z-score 1.85?",
            "expected_intent": "eligibility_check"
        },
        {
            "query": "Tell me about Mahapola scholarship",
            "expected_intent": "scholarship_info"
        },
        {
            "query": "How do I apply for university?",
            "expected_intent": "admission_info"
        }
    ]
    
    results = []
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test {i}/{len(test_cases)}: {test_case['query']}")
        print("-" * 60)
        
        try:
            result = process_query(test_case['query'])
            
            intent = result.get('intent', 'unknown')
            confidence = result.get('confidence', 0.0)
            response = result.get('response', 'No response')
            entities = result.get('entities', {})
            
            # Check if intent matches expected
            intent_match = intent == test_case['expected_intent']
            status = "[PASS]" if intent_match else "[PARTIAL]"
            
            print(f"Intent: {intent} (expected: {test_case['expected_intent']}) {status}")
            print(f"Confidence: {confidence:.2f}")
            print(f"Entities: {entities}")
            print(f"Response length: {len(response)} characters")
            print(f"Reasoning applied: {result.get('reasoning_applied', False)}")
            print()
            
            results.append({
                "test": i,
                "query": test_case['query'],
                "intent_match": intent_match,
                "confidence": confidence,
                "success": True
            })
        
        except Exception as e:
            print(f"[FAIL] Error: {e}")
            print()
            results.append({
                "test": i,
                "query": test_case['query'],
                "intent_match": False,
                "success": False,
                "error": str(e)
            })
    
    # Summary
    print("=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for r in results if r.get('intent_match', False))
    total = len(results)
    
    print(f"Tests passed: {passed}/{total}")
    print(f"Success rate: {(passed/total)*100:.1f}%")
    print()
    
    for result in results:
        status = "[PASS]" if result.get('intent_match') else "[FAIL]"
        print(f"{status} Test {result['test']}: {result['query'][:50]}...")
    
    print()
    print("=" * 60)
    
    if passed == total:
        print("[SUCCESS] All tests passed!")
    else:
        print(f"[PARTIAL] {passed}/{total} tests passed")
    
    return passed == total


if __name__ == "__main__":
    success = test_agent()
    sys.exit(0 if success else 1)

