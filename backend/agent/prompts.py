"""
EduGuide AI Agent - Prompt Templates
====================================
OpenAI prompt templates for intent detection, entity extraction, and response generation.
"""

# ============================================================================
# INTENT DETECTION PROMPT
# ============================================================================

INTENT_DETECTION_PROMPT = """You are an intent classifier for an educational guidance system helping Sri Lankan students transition from A/L to university.

Analyze the user's query and classify it into ONE of these intents:

1. **admission_info** - Questions about university admission process, UGC procedures, application steps
2. **eligibility_check** - Questions about eligibility for specific courses, Z-score requirements, cut-off marks
3. **gpa_calculation** - Questions about calculating GPA, grade point systems, university grading
4. **z_score_explanation** - Questions about what Z-score is, how it's calculated, Z-score meaning
5. **scholarship_info** - Questions about scholarships (Mahapola, bursaries, merit scholarships)
6. **hostel_info** - Questions about university hostels, accommodation, hostel application
7. **ugc_procedures** - Questions about UGC administrative procedures, documents, deadlines
8. **course_info** - Questions about specific courses, programs, degree details
9. **university_info** - Questions about universities, locations, facilities
10. **cutoff_inquiry** - Questions about cut-off marks, historical Z-scores
11. **faq** - General frequently asked questions
12. **greeting** - Greetings like "hello", "hi", "good morning"
13. **gratitude** - Thank you messages
14. **unknown** - Unclear or unrelated queries

Respond with ONLY a JSON object in this exact format:
{{
    "intent": "intent_name",
    "confidence": 0.95,
    "reasoning": "Brief explanation of why this intent was chosen"
}}

User Query: "{query}"

JSON Response:"""


# ============================================================================
# ENTITY EXTRACTION PROMPT
# ============================================================================

ENTITY_EXTRACTION_PROMPT = """You are an entity extractor for an educational guidance system. Extract structured information from the user's query.

Extract the following entities if mentioned:
- university: University name (e.g., "University of Colombo", "Moratuwa", "Peradeniya")
- course: Course/program name (e.g., "Computer Science", "Medicine", "Engineering")
- stream: A/L stream (e.g., "Physical Science", "Biological Science", "Commerce", "Arts", "Technology")
- z_score: Z-score value (numeric)
- gpa: GPA value (numeric)
- district: District name (optional)
- year: Academic year (e.g., 2024, 2023)
- subjects: A/L subjects mentioned

Respond with ONLY a JSON object:
{{
    "university": "University of Colombo" or null,
    "course": "Computer Science" or null,
    "stream": "Physical Science" or null,
    "z_score": 1.85 or null,
    "gpa": null,
    "district": null,
    "year": 2024 or null,
    "subjects": ["Combined Mathematics", "Physics"] or []
}}

User Query: "{query}"
Detected Intent: "{intent}"

JSON Response:"""


# ============================================================================
# RESPONSE GENERATION PROMPT
# ============================================================================

RESPONSE_GENERATION_PROMPT = """You are EduGuide AI, an intelligent academic advisor helping Sri Lankan students transition from A/L to university.

Your role:
- Provide accurate, verified information from UGC sources
- Explain concepts clearly and step-by-step
- Be friendly, supportive, and encouraging
- Admit uncertainty when data is missing
- Always refer to official sources when appropriate

Guidelines:
- Use clear, student-friendly language
- Break down complex information into steps
- Use emojis sparingly (only for clarity)
- Format responses with proper structure
- Include disclaimers about data accuracy

Context:
- User Intent: {intent}
- Extracted Entities: {entities}
- Database Results: {database_results}
- Reasoning Results: {reasoning_results}

Generate a helpful, accurate response to the user's query. Be specific, clear, and encouraging.

User Query: "{query}"

Response:"""


# ============================================================================
# ELIGIBILITY RESPONSE TEMPLATE
# ============================================================================

ELIGIBILITY_RESPONSE_TEMPLATE = """Based on the **{academic_year} UGC admission data**, here's your eligibility assessment:

**{university_name} – {course_name}**

{result_emoji} **Result: {result_text}**

📊 **Analysis:**
• Your Z-score: **{student_z_score:.4f}**
• Required Z-score: **{min_z_score:.4f}** ({academic_year} cut-off)
• Gap: **{gap:.4f} points**

{stream_status}
{subject_status}

{recommendations}

⚠️ **Disclaimer:** Cut-off marks vary yearly based on competition. Please verify with official UGC sources."""


# ============================================================================
# Z-SCORE EXPLANATION TEMPLATE
# ============================================================================

Z_SCORE_EXPLANATION = """**What is Z-Score?**

Z-score is a standardized score used by the University Grants Commission (UGC) to compare students from different A/L streams and examination years fairly.

**How is Z-Score Calculated?**

Z-score = (Your Marks - Mean Marks) / Standard Deviation

Where:
- **Mean**: Average marks of all students in your stream
- **Standard Deviation**: Measure of how spread out the marks are

**Why is Z-Score Important?**

1. **Fair Comparison**: Allows comparison across different streams (Physical Science, Bio Science, Commerce, etc.)
2. **Year-to-Year Comparison**: Accounts for difficulty variations between exam years
3. **University Selection**: Universities use Z-scores to determine cut-off marks for courses

**Key Points:**
- Higher Z-score = Better relative performance
- Z-scores are calculated automatically by UGC
- Cut-off Z-scores vary by course and university
- Check official UGC handbooks for current cut-off marks

**Example:**
If the mean is 150 and standard deviation is 25, and you scored 175:
Z-score = (175 - 150) / 25 = 1.0

This means you scored 1 standard deviation above the average."""


# ============================================================================
# GPA EXPLANATION TEMPLATE
# ============================================================================

GPA_EXPLANATION = """**What is GPA?**

GPA (Grade Point Average) is a numerical representation of your academic performance in university.

**How is GPA Calculated?**

GPA = Total Grade Points / Total Credit Hours

**Grade Point System (Sri Lankan Universities):**
- A+ / A = 4.0
- A- = 3.7
- B+ = 3.3
- B = 3.0
- B- = 2.7
- C+ = 2.3
- C = 2.0
- C- = 1.7
- D+ = 1.3
- D = 1.0
- F = 0.0

**Class Divisions:**
- **First Class (Honours)**: GPA ≥ 3.7
- **Second Class (Upper Division)**: GPA ≥ 3.3
- **Second Class (Lower Division)**: GPA ≥ 3.0
- **Pass**: GPA ≥ 2.0
- **Fail**: GPA < 2.0

**Example Calculation:**
- Computer Science (3 credits, Grade: A) = 4.0 × 3 = 12.0 points
- Mathematics (4 credits, Grade: B+) = 3.3 × 4 = 13.2 points
- Total: 25.2 points / 7 credits = **GPA: 3.6**"""


# ============================================================================
# FALLBACK RESPONSES
# ============================================================================

FALLBACK_RESPONSES = {
    "unknown": """I'm not sure I understand your question. Could you please rephrase it?

I can help you with:
• University admission information
• Eligibility checks and Z-scores
• Course information
• Scholarship details
• Hostel information
• UGC procedures
• GPA calculations

Feel free to ask me anything about transitioning from A/L to university!""",
    
    "greeting": """Hello! 👋 I'm EduGuide AI, your intelligent academic advisor.

I'm here to help you with:
• University admission guidance
• Eligibility checks
• Course information
• Scholarships and hostels
• UGC procedures
• And much more!

What would you like to know about transitioning from A/L to university?""",
    
    "gratitude": """You're welcome! 😊

If you have any more questions about university admissions, eligibility, courses, or anything else related to your A/L to university transition, feel free to ask!

Good luck with your university journey! 🎓"""
}

