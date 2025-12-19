"""
EduGuide AI Agent - Request Models
==================================
Pydantic models for validating incoming API requests.
"""

from pydantic import BaseModel, Field, field_validator
from typing import Optional, List, Dict, Any


class ChatRequest(BaseModel):
    """
    Request model for /api/chat endpoint.
    Validates user query and optional conversation context.
    """
    message: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="User's natural language query"
    )
    context: Optional[List[Dict[str, str]]] = Field(
        default=[],
        description="Previous conversation messages for context (optional)"
    )
    
    @field_validator('message')
    @classmethod
    def validate_message(cls, v: str) -> str:
        """Sanitize and validate message."""
        if not v or not v.strip():
            raise ValueError("Message cannot be empty")
        return v.strip()
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "Am I eligible for University of Colombo Computer Science with Z-score 1.85?",
                "context": []
            }
        }


class GPACalculationRequest(BaseModel):
    """
    Request model for /api/calculate-gpa endpoint.
    Validates grade inputs for GPA calculation.
    """
    grades: List[Dict[str, Any]] = Field(
        ...,
        min_length=1,
        description="List of courses with grades"
    )
    
    @field_validator('grades')
    @classmethod
    def validate_grades(cls, v: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Validate grade structure."""
        if not v:
            raise ValueError("Grades list cannot be empty")
        
        required_fields = ['course', 'credits', 'grade']
        for grade in v:
            for field in required_fields:
                if field not in grade:
                    raise ValueError(f"Missing required field: {field}")
        
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "grades": [
                    {"course": "Computer Science 101", "credits": 3, "grade": "A"},
                    {"course": "Mathematics 201", "credits": 4, "grade": "B+"}
                ]
            }
        }


class EligibilityCheckRequest(BaseModel):
    """
    Request model for eligibility checking (alternative to chat).
    """
    university_name: str = Field(..., description="University name")
    course_name: str = Field(..., description="Course name")
    stream: str = Field(..., description="A/L stream (e.g., Physical Science)")
    z_score: float = Field(..., ge=0.0, le=5.0, description="Student's Z-score")
    academic_year: Optional[int] = Field(None, description="Academic year (optional)")
    
    class Config:
        json_schema_extra = {
            "example": {
                "university_name": "University of Colombo",
                "course_name": "Computer Science",
                "stream": "Physical Science",
                "z_score": 1.85,
                "academic_year": 2024
            }
        }

