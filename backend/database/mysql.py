"""
EduGuide AI Agent - MySQL Database Connection Module
====================================================
This module handles all database connections and query operations.
Uses mysql-connector-python for MySQL connectivity.
"""

import mysql.connector
from mysql.connector import Error, pooling
from typing import Optional, List, Dict, Any
import os
from contextlib import contextmanager


class DatabaseConnection:
    """
    Database connection manager with connection pooling.
    Handles MySQL connections efficiently for the EduGuide AI Agent.
    """
    
    def __init__(self):
        """Initialize database connection pool."""
        self.config = {
            'host': os.getenv('MYSQL_HOST', 'localhost'),
            'port': int(os.getenv('MYSQL_PORT', 3306)),
            'user': os.getenv('MYSQL_USER', 'root'),
            'password': os.getenv('MYSQL_PASSWORD', ''),
            'database': os.getenv('MYSQL_DATABASE', 'eduguide_db'),
            'charset': 'utf8mb4',
            'collation': 'utf8mb4_unicode_ci',
            'autocommit': False
        }
        
        self.pool = None
        self._initialize_pool()
    
    def _initialize_pool(self):
        """Create connection pool for efficient database access."""
        try:
            pool_config = {
                **self.config,
                'pool_name': 'eduguide_pool',
                'pool_size': 5,
                'pool_reset_session': True
            }
            
            self.pool = pooling.MySQLConnectionPool(**pool_config)
            print("[OK] Database connection pool created successfully")
        except Error as e:
            print(f"[ERROR] Error creating connection pool: {e}")
            raise
    
    @contextmanager
    def get_connection(self):
        """
        Context manager for database connections.
        Automatically handles connection acquisition and release.
        
        Usage:
            db = get_db()
        with db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM universities")
                results = cursor.fetchall()
        """
        conn = None
        try:
            conn = self.pool.get_connection()
            yield conn
            conn.commit()
        except Error as e:
            if conn:
                conn.rollback()
            print(f"❌ Database error: {e}")
            raise
        finally:
            if conn and conn.is_connected():
                conn.close()
    
    def test_connection(self) -> bool:
        """
        Test database connection.
        
        Returns:
            bool: True if connection successful, False otherwise
        """
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT 1")
                cursor.fetchone()
                print("[OK] Database connection test successful")
                return True
        except Error as e:
            print(f"[ERROR] Database connection test failed: {e}")
            return False


# Global database instance (lazy initialization)
_db_instance = None

def get_db():
    """
    Get database instance (lazy initialization).
    Creates connection pool only when first accessed.
    """
    global _db_instance
    if _db_instance is None:
        try:
            _db_instance = DatabaseConnection()
        except Exception as e:
            print(f"[WARNING] Could not initialize database: {e}")
            print("[INFO] Database features will be unavailable until MySQL is configured")
            # Return a dummy object that handles errors gracefully
            class DummyDB:
                def test_connection(self):
                    return False
                @contextmanager
                def get_connection(self):
                    raise Exception("Database not configured. Please set up MySQL and configure .env file.")
            _db_instance = DummyDB()
    return _db_instance

# For backward compatibility - use get_db() instead
db = None  # Will be set on first access


# ============================================================================
# QUERY FUNCTIONS - Universities
# ============================================================================

def get_all_universities() -> List[Dict[str, Any]]:
    """
    Retrieve all universities from database.
    
    Returns:
        List of university dictionaries
    """
    try:
        db = get_db()
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT id, name, short_name, location, type, website, established, description
                FROM universities
                ORDER BY name
            """
            cursor.execute(query)
            return cursor.fetchall()
    except Error as e:
        print(f"Error fetching universities: {e}")
        return []


def get_university_by_id(university_id: int) -> Optional[Dict[str, Any]]:
    """
    Get university details by ID.
    
    Args:
        university_id: University ID
        
    Returns:
        University dictionary or None
    """
    try:
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT id, name, short_name, location, type, website, established, description
                FROM universities
                WHERE id = %s
            """
            cursor.execute(query, (university_id,))
            return cursor.fetchone()
    except Error as e:
        print(f"Error fetching university: {e}")
        return None


def search_universities(search_term: str) -> List[Dict[str, Any]]:
    """
    Search universities by name or location.
    
    Args:
        search_term: Search keyword
        
    Returns:
        List of matching universities
    """
    try:
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT id, name, short_name, location, type
                FROM universities
                WHERE name LIKE %s OR location LIKE %s
                ORDER BY name
            """
            search_pattern = f"%{search_term}%"
            cursor.execute(query, (search_pattern, search_pattern))
            return cursor.fetchall()
    except Error as e:
        print(f"Error searching universities: {e}")
        return []


# ============================================================================
# QUERY FUNCTIONS - Courses
# ============================================================================

def get_courses_by_university(university_id: int) -> List[Dict[str, Any]]:
    """
    Get all courses offered by a university.
    
    Args:
        university_id: University ID
        
    Returns:
        List of course dictionaries
    """
    try:
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT id, name, code, duration_years, degree_type, description
                FROM courses
                WHERE university_id = %s
                ORDER BY name
            """
            cursor.execute(query, (university_id,))
            return cursor.fetchall()
    except Error as e:
        print(f"Error fetching courses: {e}")
        return []


def get_course_by_id(course_id: int) -> Optional[Dict[str, Any]]:
    """
    Get course details by ID.
    
    Args:
        course_id: Course ID
        
    Returns:
        Course dictionary or None
    """
    try:
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT c.id, c.name, c.code, c.duration_years, c.degree_type, c.description,
                       u.name as university_name
                FROM courses c
                JOIN universities u ON c.university_id = u.id
                WHERE c.id = %s
            """
            cursor.execute(query, (course_id,))
            return cursor.fetchone()
    except Error as e:
        print(f"Error fetching course: {e}")
        return None


def search_courses(search_term: str) -> List[Dict[str, Any]]:
    """
    Search courses by name.
    
    Args:
        search_term: Search keyword
        
    Returns:
        List of matching courses
    """
    try:
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT c.id, c.name, c.code, u.name as university_name
                FROM courses c
                JOIN universities u ON c.university_id = u.id
                WHERE c.name LIKE %s
                ORDER BY c.name
            """
            search_pattern = f"%{search_term}%"
            cursor.execute(query, (search_pattern,))
            return cursor.fetchall()
    except Error as e:
        print(f"Error searching courses: {e}")
        return []


# ============================================================================
# QUERY FUNCTIONS - Eligibility Rules
# ============================================================================

def get_eligibility_rules(university_id: Optional[int] = None,
                         course_id: Optional[int] = None,
                         stream_id: Optional[int] = None,
                         academic_year: Optional[int] = None) -> List[Dict[str, Any]]:
    """
    Get eligibility rules with optional filters.
    
    Args:
        university_id: Filter by university (optional)
        course_id: Filter by course (optional)
        stream_id: Filter by stream (optional)
        academic_year: Filter by year (optional, defaults to latest)
        
    Returns:
        List of eligibility rule dictionaries
    """
    try:
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            
            # Build dynamic query
            query = """
                SELECT er.id, er.min_z_score, er.required_subjects, er.district_quota,
                       er.academic_year, er.source, er.notes,
                       u.name as university_name, c.name as course_name, s.name as stream_name
                FROM eligibility_rules er
                JOIN universities u ON er.university_id = u.id
                JOIN courses c ON er.course_id = c.id
                JOIN streams s ON er.stream_id = s.id
                WHERE 1=1
            """
            params = []
            
            if university_id:
                query += " AND er.university_id = %s"
                params.append(university_id)
            
            if course_id:
                query += " AND er.course_id = %s"
                params.append(course_id)
            
            if stream_id:
                query += " AND er.stream_id = %s"
                params.append(stream_id)
            
            if academic_year:
                query += " AND er.academic_year = %s"
                params.append(academic_year)
            else:
                # Default to latest year
                query += " AND er.academic_year = (SELECT MAX(academic_year) FROM eligibility_rules)"
            
            query += " ORDER BY er.min_z_score DESC"
            
            cursor.execute(query, tuple(params))
            return cursor.fetchall()
    except Error as e:
        print(f"Error fetching eligibility rules: {e}")
        return []


def check_eligibility(university_name: str, course_name: str, 
                     stream_name: str, z_score: float,
                     academic_year: Optional[int] = None) -> Optional[Dict[str, Any]]:
    """
    Check if a student is eligible for a specific course.
    
    Args:
        university_name: University name (partial match)
        course_name: Course name (partial match)
        stream_name: Stream name
        z_score: Student's Z-score
        academic_year: Academic year (optional, defaults to latest)
        
    Returns:
        Eligibility result dictionary with 'eligible' boolean and details
    """
    try:
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            
            year_filter = ""
            params = [f"%{university_name}%", f"%{course_name}%", stream_name]
            
            if academic_year:
                year_filter = "AND er.academic_year = %s"
                params.append(academic_year)
            else:
                year_filter = "AND er.academic_year = (SELECT MAX(academic_year) FROM eligibility_rules)"
            
            query = f"""
                SELECT er.min_z_score, er.required_subjects, er.academic_year,
                       u.name as university_name, c.name as course_name, s.name as stream_name,
                       er.source
                FROM eligibility_rules er
                JOIN universities u ON er.university_id = u.id
                JOIN courses c ON er.course_id = c.id
                JOIN streams s ON er.stream_id = s.id
                WHERE u.name LIKE %s
                  AND c.name LIKE %s
                  AND s.name LIKE %s
                  {year_filter}
                ORDER BY er.min_z_score ASC
                LIMIT 1
            """
            
            cursor.execute(query, tuple(params))
            rule = cursor.fetchone()
            
            if not rule:
                return None
            
            # Determine eligibility
            is_eligible = z_score >= float(rule['min_z_score'])
            gap = float(rule['min_z_score']) - z_score if not is_eligible else 0
            
            return {
                'eligible': is_eligible,
                'min_z_score': float(rule['min_z_score']),
                'student_z_score': z_score,
                'gap': gap,
                'required_subjects': rule['required_subjects'],
                'academic_year': rule['academic_year'],
                'university_name': rule['university_name'],
                'course_name': rule['course_name'],
                'stream_name': rule['stream_name'],
                'source': rule['source']
            }
    except Error as e:
        print(f"Error checking eligibility: {e}")
        return None


# ============================================================================
# QUERY FUNCTIONS - Scholarships
# ============================================================================

def get_all_scholarships(university_id: Optional[int] = None) -> List[Dict[str, Any]]:
    """
    Get all scholarships, optionally filtered by university.
    
    Args:
        university_id: Filter by university (optional, None for all)
        
    Returns:
        List of scholarship dictionaries
    """
    try:
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            
            if university_id:
                query = """
                    SELECT id, name, type, amount, eligibility, requirements, deadline,
                           application_process, contact_info
                    FROM scholarships
                    WHERE university_id = %s OR university_id IS NULL
                    ORDER BY type, name
                """
                cursor.execute(query, (university_id,))
            else:
                query = """
                    SELECT id, name, type, amount, eligibility, requirements, deadline,
                           application_process, contact_info
                    FROM scholarships
                    ORDER BY type, name
                """
                cursor.execute(query)
            
            return cursor.fetchall()
    except Error as e:
        print(f"Error fetching scholarships: {e}")
        return []


# ============================================================================
# QUERY FUNCTIONS - Hostels
# ============================================================================

def get_hostels_by_university(university_id: int) -> List[Dict[str, Any]]:
    """
    Get all hostels for a university.
    
    Args:
        university_id: University ID
        
    Returns:
        List of hostel dictionaries
    """
    try:
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT id, name, gender, capacity, facilities, contact,
                       application_process, eligibility_criteria, fees
                FROM hostels
                WHERE university_id = %s
                ORDER BY name
            """
            cursor.execute(query, (university_id,))
            return cursor.fetchall()
    except Error as e:
        print(f"Error fetching hostels: {e}")
        return []


# ============================================================================
# QUERY FUNCTIONS - Admission Procedures
# ============================================================================

def get_admission_procedures(university_id: Optional[int] = None) -> List[Dict[str, Any]]:
    """
    Get admission procedures, optionally filtered by university.
    
    Args:
        university_id: Filter by university (None for general UGC procedures)
        
    Returns:
        List of procedure dictionaries ordered by step_number
    """
    try:
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            
            if university_id:
                query = """
                    SELECT step_number, title, description, deadline, documents_required, important_notes
                    FROM admission_procedures
                    WHERE university_id = %s OR university_id IS NULL
                    ORDER BY university_id DESC, step_number ASC
                """
                cursor.execute(query, (university_id,))
            else:
                query = """
                    SELECT step_number, title, description, deadline, documents_required, important_notes
                    FROM admission_procedures
                    WHERE university_id IS NULL
                    ORDER BY step_number ASC
                """
                cursor.execute(query)
            
            return cursor.fetchall()
    except Error as e:
        print(f"Error fetching admission procedures: {e}")
        return []


# ============================================================================
# QUERY FUNCTIONS - FAQs
# ============================================================================

def get_faqs(category: Optional[str] = None, search_term: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Get FAQs with optional category or search filter.
    
    Args:
        category: Filter by category (optional)
        search_term: Search in question/answer (optional)
        
    Returns:
        List of FAQ dictionaries ordered by priority
    """
    try:
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            
            query = "SELECT id, category, question, answer, keywords FROM faqs WHERE 1=1"
            params = []
            
            if category:
                query += " AND category = %s"
                params.append(category)
            
            if search_term:
                query += " AND (question LIKE %s OR answer LIKE %s)"
                search_pattern = f"%{search_term}%"
                params.extend([search_pattern, search_pattern])
            
            query += " ORDER BY priority DESC, id ASC"
            
            cursor.execute(query, tuple(params))
            return cursor.fetchall()
    except Error as e:
        print(f"Error fetching FAQs: {e}")
        return []


# ============================================================================
# QUERY FUNCTIONS - Streams
# ============================================================================

def get_all_streams() -> List[Dict[str, Any]]:
    """
    Get all A/L streams.
    
    Returns:
        List of stream dictionaries
    """
    try:
        db = get_db()
        with db.get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT id, name, code, subjects, description
                FROM streams
                ORDER BY id
            """
            cursor.execute(query)
            return cursor.fetchall()
    except Error as e:
        print(f"Error fetching streams: {e}")
        return []


# ============================================================================
# END OF MODULE
# ============================================================================

