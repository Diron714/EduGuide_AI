"""
EduGuide AI Agent - Reasoning Engine
====================================
Rule-based reasoning engine for eligibility checks and decision making.
"""

from typing import Dict, Any, Optional, List
from database.mysql import get_db, get_eligibility_rules, check_eligibility, get_all_streams


# ============================================================================
# ELIGIBILITY REASONING
# ============================================================================

def check_eligibility_reasoning(
    university_name: str,
    course_name: str,
    stream_name: str,
    z_score: float,
    academic_year: Optional[int] = None
) -> Dict[str, Any]:
    """
    Check eligibility using rule-based reasoning.
    
    Args:
        university_name: University name
        course_name: Course name
        stream_name: A/L stream
        z_score: Student's Z-score
        academic_year: Academic year (optional)
        
    Returns:
        Dictionary with eligibility result and reasoning
    """
    try:
        db = get_db()
        
        # Get eligibility rules from database
        eligibility_result = check_eligibility(
            university_name=university_name,
            course_name=course_name,
            stream_name=stream_name,
            z_score=z_score,
            academic_year=academic_year
        )
        
        if not eligibility_result:
            return {
                "eligible": False,
                "reason": "No eligibility rule found for the specified criteria",
                "suggestions": [
                    "Check if university and course names are correct",
                    "Verify the stream matches your A/L subjects",
                    "Contact UGC for latest admission information"
                ]
            }
        
        # Extract reasoning details
        is_eligible = eligibility_result.get("eligible", False)
        min_z_score = eligibility_result.get("min_z_score", 0.0)
        gap = eligibility_result.get("gap", 0.0)
        required_subjects = eligibility_result.get("required_subjects", [])
        
        # Build reasoning explanation
        reasoning_steps = []
        passed_rules = []
        failed_rules = []
        
        # Rule 1: Z-score threshold
        if z_score >= min_z_score:
            reasoning_steps.append(f"✅ Z-score check: Your Z-score ({z_score:.4f}) meets the requirement ({min_z_score:.4f})")
            passed_rules.append("z_score_threshold")
        else:
            reasoning_steps.append(f"❌ Z-score check: Your Z-score ({z_score:.4f}) is below the requirement ({min_z_score:.4f}) by {gap:.4f} points")
            failed_rules.append("z_score_threshold")
        
        # Rule 2: Stream compatibility (already checked in database query)
        reasoning_steps.append(f"✅ Stream check: Your stream ({stream_name}) is compatible")
        passed_rules.append("stream_match")
        
        # Rule 3: Subject requirements
        if required_subjects:
            reasoning_steps.append(f"✅ Subject requirements: {', '.join(required_subjects)}")
            passed_rules.append("subject_requirements")
        
        # Final decision
        if is_eligible:
            final_reason = "All eligibility criteria are met"
        else:
            final_reason = f"Z-score below threshold (gap: {gap:.4f} points)"
        
        # Generate suggestions
        suggestions = []
        if not is_eligible:
            # Suggest alternative universities/courses
            suggestions.append(f"Consider checking other universities offering {course_name}")
            suggestions.append("Review your 2nd and 3rd preferences in UGC application")
            suggestions.append("Consider private pathway options if available")
        
        return {
            "eligible": is_eligible,
            "reason": final_reason,
            "reasoning_steps": reasoning_steps,
            "passed_rules": passed_rules,
            "failed_rules": failed_rules,
            "min_z_score": min_z_score,
            "student_z_score": z_score,
            "gap": gap,
            "required_subjects": required_subjects,
            "suggestions": suggestions,
            "academic_year": eligibility_result.get("academic_year"),
            "source": eligibility_result.get("source")
        }
    
    except Exception as e:
        return {
            "eligible": False,
            "reason": f"Error checking eligibility: {str(e)}",
            "suggestions": ["Please verify your information and try again"]
        }


# ============================================================================
# GENERAL REASONING
# ============================================================================

def apply_reasoning(intent: str, entities: Dict[str, Any], database_results: Dict[str, Any]) -> Dict[str, Any]:
    """
    Apply rule-based reasoning based on intent and entities.
    
    Args:
        intent: Detected user intent
        entities: Extracted entities
        database_results: Results from database queries
        
    Returns:
        Dictionary with reasoning results
    """
    reasoning_results = {
        "intent": intent,
        "reasoning_applied": False,
        "results": {}
    }
    
    # Eligibility check reasoning
    if intent == "eligibility_check":
        university = entities.get("university")
        course = entities.get("course")
        stream = entities.get("stream")
        z_score = entities.get("z_score")
        
        if university and course and stream and z_score:
            reasoning_results["reasoning_applied"] = True
            reasoning_results["results"] = check_eligibility_reasoning(
                university_name=university,
                course_name=course,
                stream_name=stream,
                z_score=z_score,
                academic_year=entities.get("year")
            )
    
    # GPA calculation reasoning (handled in tools.py)
    elif intent == "gpa_calculation":
        reasoning_results["reasoning_applied"] = True
        reasoning_results["results"] = {
            "message": "GPA calculation will be performed using standard grading system"
        }
    
    return reasoning_results


# ============================================================================
# DATA VALIDATION
# ============================================================================

def validate_entities(entities: Dict[str, Any], intent: str) -> Dict[str, Any]:
    """
    Validate and normalize extracted entities.
    
    Args:
        entities: Extracted entities
        intent: Detected intent
        
    Returns:
        Validated entities dictionary
    """
    validated = entities.copy()
    
    # Normalize university names
    if validated.get("university"):
        uni = validated["university"].lower()
        university_mappings = {
            "colombo": "University of Colombo",
            "peradeniya": "University of Peradeniya",
            "moratuwa": "University of Moratuwa",
            "jayewardenepura": "University of Sri Jayewardenepura",
            "kelaniya": "University of Kelaniya",
            "jaffna": "University of Jaffna",
            "ruhuna": "University of Ruhuna"
        }
        
        for key, value in university_mappings.items():
            if key in uni:
                validated["university"] = value
                break
    
    # Normalize stream names
    if validated.get("stream"):
        stream = validated["stream"].lower()
        stream_mappings = {
            "physical science": "Physical Science",
            "physical": "Physical Science",
            "maths": "Physical Science",
            "math": "Physical Science",
            "biological science": "Biological Science",
            "bio science": "Biological Science",
            "bio": "Biological Science",
            "commerce": "Commerce",
            "arts": "Arts",
            "technology": "Technology"
        }
        
        for key, value in stream_mappings.items():
            if key in stream:
                validated["stream"] = value
                break
    
    # Validate Z-score range
    if validated.get("z_score"):
        z_score = validated["z_score"]
        if z_score < 0 or z_score > 5:
            validated["z_score"] = None  # Invalid range
    
    # Validate GPA range
    if validated.get("gpa"):
        gpa = validated["gpa"]
        if gpa < 0 or gpa > 4:
            validated["gpa"] = None  # Invalid range
    
    return validated

