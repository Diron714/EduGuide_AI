"""
EduGuide AI Agent - Agent Package
==================================
This package contains the AI agent core modules.
"""

from .agent import process_query
from .nlp import detect_intent, extract_entities
from .reasoning import apply_reasoning, validate_entities
from .tools import calculate_gpa
from .prompts import (
    INTENT_DETECTION_PROMPT,
    ENTITY_EXTRACTION_PROMPT,
    RESPONSE_GENERATION_PROMPT,
    FALLBACK_RESPONSES
)

__all__ = [
    'process_query',
    'detect_intent',
    'extract_entities',
    'apply_reasoning',
    'validate_entities',
    'calculate_gpa',
    'INTENT_DETECTION_PROMPT',
    'ENTITY_EXTRACTION_PROMPT',
    'RESPONSE_GENERATION_PROMPT',
    'FALLBACK_RESPONSES'
]

