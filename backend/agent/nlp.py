"""
EduGuide AI Agent - Natural Language Processing Module
======================================================
Handles intent detection and entity extraction using OpenAI API with rule-based fallback.
"""

import os
import json
import re
from typing import Dict, Any, Optional, List
from openai import OpenAI
from config import settings

# Initialize OpenAI client
client = None
if settings.OPENAI_API_KEY:
    try:
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
    except Exception as e:
        print(f"[WARNING] Could not initialize OpenAI client: {e}")


# ============================================================================
# INTENT DETECTION
# ============================================================================

def detect_intent_openai(query: str) -> Optional[Dict[str, Any]]:
    """
    Detect user intent using OpenAI API.
    
    Args:
        query: User's natural language query
        
    Returns:
        Dictionary with intent, confidence, and reasoning, or None if failed
    """
    if not client:
        return None
    
    try:
        from agent.prompts import INTENT_DETECTION_PROMPT
        
        prompt = INTENT_DETECTION_PROMPT.format(query=query)
        
        response = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are an intent classifier. Respond with JSON only."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,  # Lower temperature for more consistent classification
            max_tokens=200
        )
        
        content = response.choices[0].message.content.strip()
        
        # Extract JSON from response
        json_match = re.search(r'\{[^}]+\}', content, re.DOTALL)
        if json_match:
            result = json.loads(json_match.group())
            return {
                "intent": result.get("intent", "unknown"),
                "confidence": float(result.get("confidence", 0.0)),
                "reasoning": result.get("reasoning", ""),
                "method": "openai"
            }
    except Exception as e:
        error_msg = str(e)
        if "quota" in error_msg.lower() or "429" in error_msg:
            print(f"[WARNING] OpenAI API quota exceeded. Using rule-based fallback.")
        elif "401" in error_msg or "invalid" in error_msg.lower():
            print(f"[WARNING] OpenAI API key invalid. Using rule-based fallback.")
        else:
            print(f"[WARNING] OpenAI intent detection failed: {e}")
        return None
    
    return None


def detect_intent_rules(query: str) -> Dict[str, Any]:
    """
    Detect intent using rule-based keyword matching (fallback).
    
    Args:
        query: User's natural language query
        
    Returns:
        Dictionary with intent and confidence
    """
    query_lower = query.lower()
    
    # Intent keyword mappings
    intent_keywords = {
        "eligibility_check": [
            "eligible", "eligibility", "can i apply", "qualify", "cut-off", "cutoff",
            "z-score", "z score", "minimum", "requirement"
        ],
        "admission_info": [
            "admission", "apply", "application", "how to", "process", "procedure",
            "steps", "deadline", "documents"
        ],
        "gpa_calculation": [
            "gpa", "grade point", "calculate", "calculation", "grades", "cgpa"
        ],
        "z_score_explanation": [
            "what is z-score", "z-score", "z score", "explain z", "how z-score",
            "meaning of z-score"
        ],
        "scholarship_info": [
            "scholarship", "mahapola", "bursary", "financial aid", "funding"
        ],
        "hostel_info": [
            "hostel", "accommodation", "dormitory", "residence", "housing"
        ],
        "ugc_procedures": [
            "ugc", "university grants commission", "official", "procedure"
        ],
        "course_info": [
            "course", "program", "degree", "subject", "what courses"
        ],
        "university_info": [
            "university", "college", "institution", "campus", "facilities"
        ],
        "cutoff_inquiry": [
            "cut-off", "cutoff", "last year", "previous year", "historical"
        ],
        "greeting": [
            "hello", "hi", "hey", "good morning", "good afternoon", "good evening"
        ],
        "gratitude": [
            "thank", "thanks", "appreciate", "grateful"
        ]
    }
    
    # Count matches for each intent
    intent_scores = {}
    for intent, keywords in intent_keywords.items():
        score = sum(1 for keyword in keywords if keyword in query_lower)
        if score > 0:
            intent_scores[intent] = score
    
    # Determine intent
    if intent_scores:
        best_intent = max(intent_scores, key=intent_scores.get)
        max_score = intent_scores[best_intent]
        # Normalize confidence (0.6-0.8 range for rule-based)
        confidence = 0.6 + (max_score / len(intent_keywords[best_intent])) * 0.2
        confidence = min(confidence, 0.8)
    else:
        best_intent = "unknown"
        confidence = 0.5
    
    return {
        "intent": best_intent,
        "confidence": confidence,
        "reasoning": f"Rule-based keyword matching (matched {intent_scores.get(best_intent, 0)} keywords)",
        "method": "rules"
    }


def detect_intent(query: str) -> Dict[str, Any]:
    """
    Detect user intent using hybrid approach (OpenAI primary, rules fallback).
    
    Args:
        query: User's natural language query
        
    Returns:
        Dictionary with intent, confidence, reasoning, and method
    """
    # Try OpenAI first
    result = detect_intent_openai(query)
    
    if result and result.get("confidence", 0) >= 0.6:
        return result
    
    # Fallback to rule-based
    print("[INFO] Using rule-based intent detection (OpenAI unavailable or low confidence)")
    return detect_intent_rules(query)


# ============================================================================
# ENTITY EXTRACTION
# ============================================================================

def extract_entities_openai(query: str, intent: str) -> Optional[Dict[str, Any]]:
    """
    Extract entities using OpenAI API.
    
    Args:
        query: User's natural language query
        intent: Detected intent
        
    Returns:
        Dictionary with extracted entities, or None if failed
    """
    if not client:
        return None
    
    try:
        from agent.prompts import ENTITY_EXTRACTION_PROMPT
        
        prompt = ENTITY_EXTRACTION_PROMPT.format(query=query, intent=intent)
        
        response = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are an entity extractor. Respond with JSON only."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            max_tokens=300
        )
        
        content = response.choices[0].message.content.strip()
        
        # Extract JSON
        json_match = re.search(r'\{[^}]+\}', content, re.DOTALL)
        if json_match:
            return json.loads(json_match.group())
    except Exception as e:
        error_msg = str(e)
        if "quota" in error_msg.lower() or "429" in error_msg:
            print(f"[WARNING] OpenAI API quota exceeded. Using rule-based fallback.")
        elif "401" in error_msg or "invalid" in error_msg.lower():
            print(f"[WARNING] OpenAI API key invalid. Using rule-based fallback.")
        else:
            print(f"[WARNING] OpenAI entity extraction failed: {e}")
        return None
    
    return None


def extract_entities_rules(query: str, intent: str) -> Dict[str, Any]:
    """
    Extract entities using rule-based pattern matching (fallback).
    
    Args:
        query: User's natural language query
        intent: Detected intent
        
    Returns:
        Dictionary with extracted entities
    """
    entities = {
        "university": None,
        "course": None,
        "stream": None,
        "z_score": None,
        "gpa": None,
        "district": None,
        "year": None,
        "subjects": []
    }
    
    query_lower = query.lower()
    
    # University names
    universities = [
        "colombo", "peradeniya", "moratuwa", "jayewardenepura", "kelaniya",
        "jaffna", "ruhuna", "eastern", "rajarata", "sabaragamuwa", "wayamba",
        "uva wellassa", "south eastern", "visual", "performing arts", "open university"
    ]
    
    for uni in universities:
        if uni in query_lower:
            entities["university"] = uni.title()
            break
    
    # Course names
    courses = [
        "computer science", "medicine", "engineering", "law", "commerce",
        "business", "arts", "science", "agriculture", "architecture"
    ]
    
    for course in courses:
        if course in query_lower:
            entities["course"] = course.title()
            break
    
    # Streams
    streams = {
        "physical science": "Physical Science",
        "biological science": "Biological Science",
        "bio science": "Biological Science",
        "commerce": "Commerce",
        "arts": "Arts",
        "technology": "Technology"
    }
    
    for key, value in streams.items():
        if key in query_lower:
            entities["stream"] = value
            break
    
    # Z-score extraction (numbers like 1.85, 1.92, etc.)
    z_score_pattern = r'\b(\d+\.?\d*)\s*(?:z-?score|z-?score|z)'
    z_score_match = re.search(z_score_pattern, query_lower)
    if not z_score_match:
        # Try just finding decimal numbers that could be Z-scores
        decimal_pattern = r'\b(1\.\d{2,4}|2\.\d{1,4})\b'
        decimal_match = re.search(decimal_pattern, query)
        if decimal_match:
            z_score_value = float(decimal_match.group(1))
            if 0.5 <= z_score_value <= 3.0:  # Reasonable Z-score range
                entities["z_score"] = z_score_value
    else:
        entities["z_score"] = float(z_score_match.group(1))
    
    # GPA extraction
    gpa_pattern = r'\b(gpa|cgpa)\s*(?:of|is|:)?\s*(\d+\.?\d*)'
    gpa_match = re.search(gpa_pattern, query_lower)
    if gpa_match:
        entities["gpa"] = float(gpa_match.group(2))
    
    # Year extraction
    year_pattern = r'\b(20\d{2})\b'
    year_match = re.search(year_pattern, query)
    if year_match:
        entities["year"] = int(year_match.group(1))
    
    return entities


def extract_entities(query: str, intent: str) -> Dict[str, Any]:
    """
    Extract entities using hybrid approach (OpenAI primary, rules fallback).
    
    Args:
        query: User's natural language query
        intent: Detected intent
        
    Returns:
        Dictionary with extracted entities
    """
    # Try OpenAI first
    result = extract_entities_openai(query, intent)
    
    if result:
        return result
    
    # Fallback to rule-based
    print("[INFO] Using rule-based entity extraction (OpenAI unavailable)")
    return extract_entities_rules(query, intent)


# ============================================================================
# RESPONSE GENERATION
# ============================================================================

def generate_response_openai(
    query: str,
    intent: str,
    entities: Dict[str, Any],
    database_results: Dict[str, Any],
    reasoning_results: Dict[str, Any]
) -> str:
    """
    Generate natural language response using OpenAI.
    
    Args:
        query: Original user query
        intent: Detected intent
        entities: Extracted entities
        database_results: Results from database queries
        reasoning_results: Results from reasoning engine
        
    Returns:
        Generated response text
    """
    if not client:
        return None
    
    try:
        from agent.prompts import RESPONSE_GENERATION_PROMPT
        
        prompt = RESPONSE_GENERATION_PROMPT.format(
            query=query,
            intent=intent,
            entities=json.dumps(entities, indent=2),
            database_results=json.dumps(database_results, indent=2),
            reasoning_results=json.dumps(reasoning_results, indent=2)
        )
        
        response = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are EduGuide AI, a helpful academic advisor."},
                {"role": "user", "content": prompt}
            ],
            temperature=settings.OPENAI_TEMPERATURE,
            max_tokens=settings.OPENAI_MAX_TOKENS
        )
        
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"[WARNING] OpenAI response generation failed: {e}")
        return None

