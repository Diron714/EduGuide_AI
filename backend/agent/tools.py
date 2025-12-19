"""
EduGuide AI Agent - Tools Module
=================================
Utility functions for GPA calculation and other tools.
"""

from typing import List, Dict, Any


# Grade point mapping (Sri Lankan university standard)
GRADE_POINTS = {
    "A+": 4.0,
    "A": 4.0,
    "A-": 3.7,
    "B+": 3.3,
    "B": 3.0,
    "B-": 2.7,
    "C+": 2.3,
    "C": 2.0,
    "C-": 1.7,
    "D+": 1.3,
    "D": 1.0,
    "F": 0.0
}


def calculate_gpa(grades: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Calculate GPA from course grades.
    
    Args:
        grades: List of dictionaries with 'course', 'credits', and 'grade' keys
        
    Returns:
        Dictionary with GPA, total credits, grade points, and class division
    """
    total_grade_points = 0.0
    total_credits = 0
    breakdown = []
    
    for grade_entry in grades:
        course = grade_entry.get("course", "Unknown")
        credits = int(grade_entry.get("credits", 0))
        grade = grade_entry.get("grade", "F").upper()
        
        # Get grade point
        grade_point = GRADE_POINTS.get(grade, 0.0)
        points = grade_point * credits
        
        total_grade_points += points
        total_credits += credits
        
        breakdown.append({
            "course": course,
            "credits": credits,
            "grade": grade,
            "grade_point": grade_point,
            "points": points
        })
    
    # Calculate GPA
    if total_credits > 0:
        gpa = total_grade_points / total_credits
    else:
        gpa = 0.0
    
    # Determine class division
    if gpa >= 3.7:
        class_division = "First Class (Honours)"
    elif gpa >= 3.3:
        class_division = "Second Class (Upper Division)"
    elif gpa >= 3.0:
        class_division = "Second Class (Lower Division)"
    elif gpa >= 2.0:
        class_division = "Pass"
    else:
        class_division = "Fail"
    
    return {
        "gpa": round(gpa, 2),
        "total_credits": total_credits,
        "grade_points": round(total_grade_points, 2),
        "class_division": class_division,
        "breakdown": breakdown
    }

