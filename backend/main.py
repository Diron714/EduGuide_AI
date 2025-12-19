"""
EduGuide AI Agent - FastAPI Main Application
============================================
Main FastAPI application with all API endpoints.
This is the entry point for the backend server.
"""

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import sys
import os

# Add backend directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import settings
from models.request_models import ChatRequest, GPACalculationRequest, EligibilityCheckRequest
from models.response_models import (
    ChatResponse,
    HealthResponse,
    UniversityResponse,
    CourseResponse,
    EligibilityResponse,
    GPAResponse,
    ErrorResponse
)

# Import database functions
from database.mysql import (
    get_db,
    get_all_universities,
    get_university_by_id,
    get_courses_by_university,
    get_course_by_id,
    get_eligibility_rules,
    check_eligibility,
    get_all_scholarships,
    get_hostels_by_university,
    get_admission_procedures,
    get_faqs,
    get_all_streams
)

# Import agent modules (will be implemented in Option C)
# For now, we'll create placeholder functions
try:
    from agent.agent import process_query
    from agent.tools import calculate_gpa
except ImportError:
    # Placeholder functions until agent is implemented
    def process_query(message: str, context: list = None):
        """Placeholder for AI agent query processing."""
        return {
            "response": "AI Agent is not yet implemented. This is a placeholder response.",
            "intent": "unknown",
            "confidence": 0.0,
            "entities": {}
        }
    
    def calculate_gpa(grades: list):
        """Placeholder for GPA calculation."""
        return {
            "gpa": 0.0,
            "total_credits": 0,
            "grade_points": 0.0,
            "class_division": "N/A"
        }


# ============================================================================
# LIFECYCLE EVENTS
# ============================================================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan events.
    Runs on startup and shutdown.
    """
    # Startup
    print("=" * 60)
    print(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    print("=" * 60)
    
    # Test database connection
    try:
        db = get_db()
        if db.test_connection():
            print("[OK] Database connection successful")
        else:
            print("[WARNING] Database connection failed - some features may not work")
    except Exception as e:
        print(f"[WARNING] Could not test database: {e}")
    
    yield
    
    # Shutdown
    print("\n" + "=" * 60)
    print("Shutting down application...")
    print("=" * 60)


# ============================================================================
# FASTAPI APPLICATION
# ============================================================================

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="An Intelligent Assistant for A/L to University Transition in Sri Lanka",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# ============================================================================
# CORS MIDDLEWARE
# ============================================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc: HTTPException):
    """Handle HTTP exceptions."""
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error=exc.detail,
            detail=f"Status code: {exc.status_code}"
        ).model_dump()
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc: Exception):
    """Handle general exceptions."""
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=ErrorResponse(
            error="Internal server error",
            detail=str(exc) if settings.DEBUG else "An unexpected error occurred"
        ).model_dump()
    )


# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.get("/", tags=["Root"])
async def root():
    """Root endpoint - API information."""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "docs": "/docs",
        "api_prefix": settings.API_PREFIX
    }


@app.get(f"{settings.API_PREFIX}/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """
    Health check endpoint.
    Returns service status and database connection status.
    """
    try:
        db = get_db()
        db_status = "connected" if db.test_connection() else "disconnected"
    except Exception:
        db_status = "error"
    
    return HealthResponse(
        status="healthy",
        database=db_status,
        version=settings.APP_VERSION
    )


@app.post(f"{settings.API_PREFIX}/chat", response_model=ChatResponse, tags=["AI Agent"])
async def chat_endpoint(request: ChatRequest):
    """
    Main chat endpoint for AI agent interaction.
    
    This is the primary endpoint where users send queries and receive
    intelligent, reasoning-based responses from the EduGuide AI Agent.
    
    The agent:
    1. Understands user intent
    2. Extracts entities (university, course, Z-score, etc.)
    3. Queries database for verified data
    4. Applies reasoning logic
    5. Generates student-friendly response
    """
    try:
        # Process query through AI agent
        result = process_query(
            message=request.message,
            context=request.context or []
        )
        
        return ChatResponse(
            response=result.get("response", "I'm sorry, I couldn't process that query."),
            intent=result.get("intent", "unknown"),
            confidence=result.get("confidence", 0.0),
            entities=result.get("entities", {})
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing query: {str(e)}"
        )


@app.get(f"{settings.API_PREFIX}/universities", response_model=list[UniversityResponse], tags=["Data"])
async def get_universities():
    """
    Get all universities.
    Returns list of all Sri Lankan universities in the database.
    """
    try:
        universities = get_all_universities()
        return [UniversityResponse(**uni) for uni in universities]
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching universities: {str(e)}"
        )


@app.get(f"{settings.API_PREFIX}/universities/{{university_id}}", response_model=UniversityResponse, tags=["Data"])
async def get_university(university_id: int):
    """
    Get university by ID.
    Returns detailed information about a specific university.
    """
    try:
        university = get_university_by_id(university_id)
        if not university:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"University with ID {university_id} not found"
            )
        return UniversityResponse(**university)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching university: {str(e)}"
        )


@app.get(f"{settings.API_PREFIX}/universities/{{university_id}}/courses", response_model=list[CourseResponse], tags=["Data"])
async def get_university_courses(university_id: int):
    """
    Get all courses offered by a university.
    """
    try:
        courses = get_courses_by_university(university_id)
        return [CourseResponse(**course) for course in courses]
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching courses: {str(e)}"
        )


@app.get(f"{settings.API_PREFIX}/courses/{{course_id}}", response_model=CourseResponse, tags=["Data"])
async def get_course(course_id: int):
    """
    Get course details by ID.
    """
    try:
        course = get_course_by_id(course_id)
        if not course:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Course with ID {course_id} not found"
            )
        return CourseResponse(**course)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching course: {str(e)}"
        )


@app.get(f"{settings.API_PREFIX}/eligibility/{{course_id}}", response_model=list[dict], tags=["Data"])
async def get_course_eligibility(course_id: int, academic_year: int = None):
    """
    Get eligibility rules for a course.
    Returns Z-score cutoffs and requirements.
    """
    try:
        rules = get_eligibility_rules(course_id=course_id, academic_year=academic_year)
        return rules
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching eligibility rules: {str(e)}"
        )


@app.post(f"{settings.API_PREFIX}/check-eligibility", response_model=EligibilityResponse, tags=["Tools"])
async def check_eligibility_endpoint(request: EligibilityCheckRequest):
    """
    Check student eligibility for a specific course.
    Alternative to chat endpoint for direct eligibility checking.
    """
    try:
        result = check_eligibility(
            university_name=request.university_name,
            course_name=request.course_name,
            stream_name=request.stream,
            z_score=request.z_score,
            academic_year=request.academic_year
        )
        
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Eligibility rule not found for the specified criteria"
            )
        
        return EligibilityResponse(**result)
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error checking eligibility: {str(e)}"
        )


@app.post(f"{settings.API_PREFIX}/calculate-gpa", response_model=GPAResponse, tags=["Tools"])
async def calculate_gpa_endpoint(request: GPACalculationRequest):
    """
    Calculate GPA from course grades.
    Supports standard university grading systems.
    """
    try:
        result = calculate_gpa(request.grades)
        return GPAResponse(**result)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error calculating GPA: {str(e)}"
        )


@app.get(f"{settings.API_PREFIX}/scholarships", response_model=list[dict], tags=["Data"])
async def get_scholarships(university_id: int = None):
    """
    Get all scholarships, optionally filtered by university.
    """
    try:
        scholarships = get_all_scholarships(university_id=university_id)
        return scholarships
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching scholarships: {str(e)}"
        )


@app.get(f"{settings.API_PREFIX}/universities/{{university_id}}/hostels", response_model=list[dict], tags=["Data"])
async def get_university_hostels(university_id: int):
    """
    Get all hostels for a university.
    """
    try:
        hostels = get_hostels_by_university(university_id)
        return hostels
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching hostels: {str(e)}"
        )


@app.get(f"{settings.API_PREFIX}/admission-procedures", response_model=list[dict], tags=["Data"])
async def get_admission_procedures_endpoint(university_id: int = None):
    """
    Get admission procedures, optionally filtered by university.
    """
    try:
        procedures = get_admission_procedures(university_id=university_id)
        return procedures
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching admission procedures: {str(e)}"
        )


@app.get(f"{settings.API_PREFIX}/faqs", response_model=list[dict], tags=["Data"])
async def get_faqs_endpoint(category: str = None, search: str = None):
    """
    Get FAQs, optionally filtered by category or search term.
    """
    try:
        faqs = get_faqs(category=category, search_term=search)
        return faqs
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching FAQs: {str(e)}"
        )


@app.get(f"{settings.API_PREFIX}/streams", response_model=list[dict], tags=["Data"])
async def get_streams():
    """
    Get all A/L subject streams.
    """
    try:
        streams = get_all_streams()
        return streams
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching streams: {str(e)}"
        )


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level="info"
    )

