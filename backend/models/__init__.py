"""
EduGuide AI Agent - Models Package
===================================
This package contains Pydantic request/response models.
"""

from .request_models import ChatRequest, GPACalculationRequest, EligibilityCheckRequest
from .response_models import (
    ChatResponse,
    HealthResponse,
    UniversityResponse,
    CourseResponse,
    EligibilityResponse,
    GPAResponse,
    ErrorResponse
)

__all__ = [
    'ChatRequest',
    'GPACalculationRequest',
    'EligibilityCheckRequest',
    'ChatResponse',
    'HealthResponse',
    'UniversityResponse',
    'CourseResponse',
    'EligibilityResponse',
    'GPAResponse',
    'ErrorResponse'
]

