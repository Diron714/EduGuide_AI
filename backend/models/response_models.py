"""
EduGuide AI Agent - Response Models
===================================
Pydantic models for API responses.
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class ChatResponse(BaseModel):
    """
    Response model for /api/chat endpoint.
    """
    response: str = Field(..., description="AI agent's response")
    intent: str = Field(..., description="Detected user intent")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Intent detection confidence")
    entities: Optional[Dict[str, Any]] = Field(None, description="Extracted entities")
    timestamp: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "response": "Based on the 2024 UGC admission data...",
                "intent": "eligibility_check",
                "confidence": 0.93,
                "entities": {
                    "university": "University of Colombo",
                    "course": "Computer Science",
                    "z_score": 1.85
                },
                "timestamp": "2024-12-19T10:30:00"
            }
        }


class HealthResponse(BaseModel):
    """
    Response model for /api/health endpoint.
    """
    status: str = Field(..., description="Service status")
    database: str = Field(..., description="Database connection status")
    version: str = Field(..., description="API version")
    timestamp: datetime = Field(default_factory=datetime.now)


class UniversityResponse(BaseModel):
    """
    Response model for university data.
    """
    id: int
    name: str
    short_name: Optional[str] = None
    location: str
    type: str
    website: Optional[str] = None
    established: Optional[int] = None
    description: Optional[str] = None


class CourseResponse(BaseModel):
    """
    Response model for course data.
    """
    id: int
    name: str
    code: Optional[str] = None
    duration_years: int
    degree_type: str
    description: Optional[str] = None
    university_name: Optional[str] = None


class EligibilityResponse(BaseModel):
    """
    Response model for eligibility check.
    """
    eligible: bool
    min_z_score: float
    student_z_score: float
    gap: float
    required_subjects: List[str]
    academic_year: int
    university_name: str
    course_name: str
    stream_name: str
    source: Optional[str] = None


class GPAResponse(BaseModel):
    """
    Response model for GPA calculation.
    """
    gpa: float = Field(..., ge=0.0, le=4.0, description="Calculated GPA")
    total_credits: int = Field(..., description="Total credit hours")
    grade_points: float = Field(..., description="Total grade points")
    class_division: str = Field(..., description="Class division (e.g., First Class)")
    breakdown: Optional[List[Dict[str, Any]]] = Field(None, description="Grade breakdown")


class ErrorResponse(BaseModel):
    """
    Response model for errors.
    """
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Error details")
    timestamp: datetime = Field(default_factory=datetime.now)

