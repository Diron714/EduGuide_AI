"""
EduGuide AI Agent - Database Package
=====================================
This package contains all database-related modules.
"""

from .mysql import (
    get_db,
    get_all_universities,
    get_university_by_id,
    search_universities,
    get_courses_by_university,
    get_course_by_id,
    search_courses,
    get_eligibility_rules,
    check_eligibility,
    get_all_scholarships,
    get_hostels_by_university,
    get_admission_procedures,
    get_faqs,
    get_all_streams
)

__all__ = [
    'get_db',
    'get_all_universities',
    'get_university_by_id',
    'search_universities',
    'get_courses_by_university',
    'get_course_by_id',
    'search_courses',
    'get_eligibility_rules',
    'check_eligibility',
    'get_all_scholarships',
    'get_hostels_by_university',
    'get_admission_procedures',
    'get_faqs',
    'get_all_streams'
]

