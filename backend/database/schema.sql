-- ============================================================================
-- EduGuide AI Agent - MySQL Database Schema
-- ============================================================================
-- Description: Complete database schema for Sri Lankan university admission
--              guidance system. All tables are normalized with proper foreign
--              keys and constraints.
-- ============================================================================

-- Create database (uncomment if needed)
-- CREATE DATABASE IF NOT EXISTS eduguide_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
-- USE eduguide_db;

-- ============================================================================
-- TABLE: universities
-- Purpose: Stores all Sri Lankan universities (state + key private)
-- ============================================================================
CREATE TABLE IF NOT EXISTS universities (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL UNIQUE,
    short_name VARCHAR(100),
    location VARCHAR(255) NOT NULL,
    type ENUM('State', 'Private', 'Other') NOT NULL DEFAULT 'State',
    website VARCHAR(255),
    established YEAR,
    description TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_name (name),
    INDEX idx_location (location),
    INDEX idx_type (type)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- TABLE: streams
-- Purpose: A/L subject streams (Physical Science, Bio Science, etc.)
-- ============================================================================
CREATE TABLE IF NOT EXISTS streams (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    code VARCHAR(20) NOT NULL UNIQUE,
    subjects JSON NOT NULL COMMENT 'Array of subject names',
    description TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_code (code)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- TABLE: courses
-- Purpose: Academic degree programs offered by universities
-- ============================================================================
CREATE TABLE IF NOT EXISTS courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    university_id INT NOT NULL,
    name VARCHAR(255) NOT NULL,
    code VARCHAR(50),
    duration_years INT NOT NULL DEFAULT 4,
    degree_type ENUM('Bachelor', 'Diploma', 'Certificate', 'Other') NOT NULL DEFAULT 'Bachelor',
    description TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (university_id) REFERENCES universities(id) ON DELETE CASCADE,
    INDEX idx_university (university_id),
    INDEX idx_name (name),
    INDEX idx_code (code),
    UNIQUE KEY unique_course (university_id, name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- TABLE: eligibility_rules
-- Purpose: Z-score cutoffs and eligibility requirements per course per year
-- ============================================================================
CREATE TABLE IF NOT EXISTS eligibility_rules (
    id INT AUTO_INCREMENT PRIMARY KEY,
    university_id INT NOT NULL,
    course_id INT NOT NULL,
    stream_id INT NOT NULL,
    min_z_score DECIMAL(6,4) NOT NULL COMMENT 'Minimum Z-score required',
    required_subjects JSON COMMENT 'Array of required A/L subjects',
    district_quota BOOLEAN DEFAULT FALSE COMMENT 'Has district quota',
    academic_year YEAR NOT NULL,
    source VARCHAR(255) COMMENT 'Data source (e.g., UGC Handbook 2024)',
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (university_id) REFERENCES universities(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,
    FOREIGN KEY (stream_id) REFERENCES streams(id) ON DELETE CASCADE,
    INDEX idx_university_course (university_id, course_id),
    INDEX idx_stream (stream_id),
    INDEX idx_year (academic_year),
    INDEX idx_z_score (min_z_score),
    UNIQUE KEY unique_eligibility (university_id, course_id, stream_id, academic_year)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- TABLE: scholarships
-- Purpose: Scholarship information (Mahapola, Bursaries, Merit-based)
-- ============================================================================
CREATE TABLE IF NOT EXISTS scholarships (
    id INT AUTO_INCREMENT PRIMARY KEY,
    university_id INT NULL COMMENT 'NULL for national scholarships',
    name VARCHAR(255) NOT NULL,
    type ENUM('Mahapola', 'Bursary', 'Merit', 'Need-Based', 'Other') NOT NULL,
    amount DECIMAL(10,2) COMMENT 'Monthly or annual amount',
    eligibility TEXT NOT NULL COMMENT 'Eligibility criteria',
    requirements JSON COMMENT 'Required documents or conditions',
    deadline VARCHAR(100) COMMENT 'Application deadline',
    application_process TEXT,
    contact_info VARCHAR(255),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (university_id) REFERENCES universities(id) ON DELETE SET NULL,
    INDEX idx_university (university_id),
    INDEX idx_type (type),
    INDEX idx_name (name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- TABLE: hostels
-- Purpose: University hostel/accommodation information
-- ============================================================================
CREATE TABLE IF NOT EXISTS hostels (
    id INT AUTO_INCREMENT PRIMARY KEY,
    university_id INT NOT NULL,
    name VARCHAR(255) NOT NULL,
    gender ENUM('Male', 'Female', 'Mixed') NOT NULL,
    capacity INT COMMENT 'Number of students',
    facilities JSON COMMENT 'Array of facilities (WiFi, Library, etc.)',
    contact VARCHAR(255),
    application_process TEXT,
    eligibility_criteria TEXT,
    fees DECIMAL(10,2) COMMENT 'Monthly or annual fees',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (university_id) REFERENCES universities(id) ON DELETE CASCADE,
    INDEX idx_university (university_id),
    INDEX idx_gender (gender)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- TABLE: admission_procedures
-- Purpose: Step-by-step UGC admission process and procedures
-- ============================================================================
CREATE TABLE IF NOT EXISTS admission_procedures (
    id INT AUTO_INCREMENT PRIMARY KEY,
    university_id INT NULL COMMENT 'NULL for general UGC procedures',
    step_number INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    deadline VARCHAR(100) COMMENT 'Deadline for this step',
    documents_required JSON COMMENT 'Array of required documents',
    important_notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (university_id) REFERENCES universities(id) ON DELETE SET NULL,
    INDEX idx_university (university_id),
    INDEX idx_step (step_number),
    UNIQUE KEY unique_step (university_id, step_number)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- TABLE: faqs
-- Purpose: Frequently asked questions with verified answers
-- ============================================================================
CREATE TABLE IF NOT EXISTS faqs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(100) NOT NULL COMMENT 'admission, eligibility, scholarship, etc.',
    question TEXT NOT NULL,
    answer TEXT NOT NULL,
    keywords JSON COMMENT 'Array of keywords for search',
    priority INT DEFAULT 0 COMMENT 'Higher priority shown first',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_category (category),
    INDEX idx_priority (priority),
    FULLTEXT INDEX idx_search (question, answer)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- END OF SCHEMA
-- ============================================================================

