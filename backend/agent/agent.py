"""
EduGuide AI Agent - Main Agent Module
======================================
Main orchestrator for the AI agent pipeline.
Coordinates NLP, reasoning, database queries, and response generation.
"""

from typing import Dict, Any, List, Optional
from agent.nlp import detect_intent, extract_entities, generate_response_openai
from agent.reasoning import apply_reasoning, validate_entities
from agent.prompts import FALLBACK_RESPONSES, ELIGIBILITY_RESPONSE_TEMPLATE, Z_SCORE_EXPLANATION, GPA_EXPLANATION
from database.mysql import (
    get_db,
    get_all_universities,
    get_courses_by_university,
    get_eligibility_rules,
    get_all_scholarships,
    get_hostels_by_university,
    get_admission_procedures,
    get_faqs,
    get_all_streams
)


# ============================================================================
# DATABASE QUERY HANDLERS
# ============================================================================

def query_database(intent: str, entities: Dict[str, Any]) -> Dict[str, Any]:
    """
    Query database based on intent and entities.
    
    Args:
        intent: Detected user intent
        entities: Extracted entities
        
    Returns:
        Dictionary with database query results
    """
    results = {
        "intent": intent,
        "data": {},
        "found": False
    }
    
    try:
        db = get_db()
        
        # Intent-specific database queries
        if intent == "eligibility_check":
            university = entities.get("university")
            course = entities.get("course")
            stream = entities.get("stream")
            z_score = entities.get("z_score")
            
            if university and course and stream and z_score:
                # Eligibility check will be done in reasoning engine
                results["data"]["eligibility_query"] = {
                    "university": university,
                    "course": course,
                    "stream": stream,
                    "z_score": z_score
                }
                results["found"] = True
        
        elif intent == "university_info":
            if entities.get("university"):
                # Search for university
                universities = get_all_universities()
                uni_name = entities.get("university").lower()
                for uni in universities:
                    if uni_name in uni["name"].lower():
                        results["data"]["university"] = uni
                        results["found"] = True
                        break
            else:
                # Return all universities
                results["data"]["universities"] = get_all_universities()
                results["found"] = True
        
        elif intent == "course_info":
            university_id = entities.get("university_id")
            if university_id:
                results["data"]["courses"] = get_courses_by_university(university_id)
                results["found"] = True
        
        elif intent == "scholarship_info":
            scholarships = get_all_scholarships()
            results["data"]["scholarships"] = scholarships
            results["found"] = True
        
        elif intent == "hostel_info":
            university_id = entities.get("university_id")
            if university_id:
                results["data"]["hostels"] = get_hostels_by_university(university_id)
                results["found"] = True
        
        elif intent == "admission_info" or intent == "ugc_procedures":
            procedures = get_admission_procedures()
            results["data"]["procedures"] = procedures
            results["found"] = True
        
        elif intent == "faq":
            faqs = get_faqs()
            results["data"]["faqs"] = faqs
            results["found"] = True
        
        elif intent == "cutoff_inquiry":
            course_id = entities.get("course_id")
            year = entities.get("year")
            if course_id:
                rules = get_eligibility_rules(course_id=course_id, academic_year=year)
                results["data"]["cutoffs"] = rules
                results["found"] = True
        
        elif intent == "z_score_explanation":
            # No database query needed
            results["found"] = True
        
        elif intent == "gpa_calculation":
            # No database query needed (handled by tools)
            results["found"] = True
    
    except Exception as e:
        print(f"[ERROR] Database query failed: {e}")
        results["error"] = str(e)
    
    return results


# ============================================================================
# RESPONSE GENERATION HELPERS
# ============================================================================

def generate_eligibility_response(reasoning_results: Dict[str, Any], entities: Dict[str, Any]) -> str:
    """Generate formatted eligibility response."""
    if not reasoning_results.get("results"):
        return "I couldn't find eligibility information for your query. Please check the university and course names."
    
    results = reasoning_results["results"]
    is_eligible = results.get("eligible", False)
    
    template_data = {
        "academic_year": results.get("academic_year", 2024),
        "university_name": entities.get("university", "University"),
        "course_name": entities.get("course", "Course"),
        "result_emoji": "✅" if is_eligible else "❌",
        "result_text": "Eligible" if is_eligible else "Not Currently Eligible",
        "student_z_score": results.get("student_z_score", 0.0),
        "min_z_score": results.get("min_z_score", 0.0),
        "gap": abs(results.get("gap", 0.0)),
        "stream_status": f"✅ Your stream ({entities.get('stream', 'N/A')}) meets requirements",
        "subject_status": "✅ Subject requirements met" if results.get("required_subjects") else "",
        "recommendations": ""
    }
    
    # Add recommendations
    suggestions = results.get("suggestions", [])
    if suggestions:
        template_data["recommendations"] = "\n\n💡 **Suggestions:**\n" + "\n".join(f"{i+1}. {s}" for i, s in enumerate(suggestions[:3]))
    
    return ELIGIBILITY_RESPONSE_TEMPLATE.format(**template_data)


def generate_simple_response(intent: str, entities: Dict[str, Any], database_results: Dict[str, Any]) -> str:
    """Generate simple responses for intents that don't need complex reasoning."""
    
    if intent == "z_score_explanation":
        return Z_SCORE_EXPLANATION
    
    elif intent == "gpa_calculation":
        return GPA_EXPLANATION + "\n\nUse the GPA calculator tool to calculate your specific GPA."
    
    elif intent == "greeting":
        return FALLBACK_RESPONSES["greeting"]
    
    elif intent == "gratitude":
        return FALLBACK_RESPONSES["gratitude"]
    
    elif intent == "unknown":
        return FALLBACK_RESPONSES["unknown"]
    
    elif intent == "university_info":
        if database_results.get("found") and database_results.get("data", {}).get("universities"):
            universities = database_results["data"]["universities"]
            if len(universities) == 1:
                uni = universities[0]
                return f"""**{uni['name']}**

📍 **Location:** {uni.get('location', 'N/A')}
🌐 **Type:** {uni.get('type', 'N/A')}
🔗 **Website:** {uni.get('website', 'N/A')}
📅 **Established:** {uni.get('established', 'N/A')}

{uni.get('description', '')}

For more information, visit: {uni.get('website', 'UGC website')}"""
            else:
                return f"I found {len(universities)} universities. Here are some:\n\n" + "\n".join(f"• {u['name']}" for u in universities[:10])
        return "I couldn't find information about that university. Please check the name and try again."
    
    elif intent == "scholarship_info":
        if database_results.get("found") and database_results.get("data", {}).get("scholarships"):
            scholarships = database_results["data"]["scholarships"]
            response = "**Available Scholarships:**\n\n"
            for sch in scholarships[:5]:
                response += f"**{sch['name']}** ({sch['type']})\n"
                response += f"Amount: Rs. {sch.get('amount', 'N/A')}\n"
                response += f"Eligibility: {sch.get('eligibility', 'N/A')[:100]}...\n\n"
            return response
        return "I couldn't find scholarship information. Please check the UGC website for the latest information."
    
    elif intent == "admission_info" or intent == "ugc_procedures":
        if database_results.get("found") and database_results.get("data", {}).get("procedures"):
            procedures = database_results["data"]["procedures"]
            response = "**UGC Admission Process:**\n\n"
            for proc in procedures[:6]:
                response += f"**Step {proc['step_number']}: {proc['title']}**\n"
                response += f"{proc['description'][:150]}...\n\n"
            return response
        return "I couldn't find admission procedure information. Please check the official UGC website."
    
    return "I'm processing your query. Please wait..."


# ============================================================================
# MAIN AGENT PIPELINE
# ============================================================================

def process_query(message: str, context: List[Dict[str, str]] = None) -> Dict[str, Any]:
    """
    Main AI agent pipeline - processes user query through complete workflow.
    
    Steps:
    1. Intent Detection (NLP)
    2. Entity Extraction (NLP)
    3. Database Query
    4. Reasoning Engine
    5. Response Generation
    
    Args:
        message: User's natural language query
        context: Previous conversation messages (optional)
        
    Returns:
        Dictionary with response, intent, confidence, and entities
    """
    try:
        # Step 1: Intent Detection
        intent_result = detect_intent(message)
        intent = intent_result.get("intent", "unknown")
        confidence = intent_result.get("confidence", 0.0)
        
        # Step 2: Entity Extraction
        entities = extract_entities(message, intent)
        entities = validate_entities(entities, intent)
        
        # Step 3: Database Query
        database_results = query_database(intent, entities)
        
        # Step 4: Reasoning Engine
        reasoning_results = apply_reasoning(intent, entities, database_results)
        
        # Step 5: Response Generation
        response = None
        
        # Use specialized response generators for specific intents
        if intent == "eligibility_check" and reasoning_results.get("reasoning_applied"):
            response = generate_eligibility_response(reasoning_results, entities)
        elif intent in ["z_score_explanation", "gpa_calculation", "greeting", "gratitude", "unknown", 
                       "university_info", "scholarship_info", "admission_info", "ugc_procedures"]:
            response = generate_simple_response(intent, entities, database_results)
        
        # Fallback to OpenAI generation if no specialized response
        if not response:
            response = generate_response_openai(
                query=message,
                intent=intent,
                entities=entities,
                database_results=database_results,
                reasoning_results=reasoning_results
            )
        
        # Final fallback
        if not response:
            response = FALLBACK_RESPONSES.get(intent, FALLBACK_RESPONSES["unknown"])
        
        return {
            "response": response,
            "intent": intent,
            "confidence": confidence,
            "entities": entities,
            "reasoning_applied": reasoning_results.get("reasoning_applied", False),
            "database_found": database_results.get("found", False)
        }
    
    except Exception as e:
        print(f"[ERROR] Error processing query: {e}")
        return {
            "response": "I'm sorry, I encountered an error processing your query. Please try again or rephrase your question.",
            "intent": "unknown",
            "confidence": 0.0,
            "entities": {},
            "error": str(e)
        }
