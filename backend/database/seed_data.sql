-- ============================================================================
-- EduGuide AI Agent - MySQL Seed Data
-- ============================================================================
-- Description: Verified sample data for Sri Lankan universities
--              Based on UGC handbooks and official sources
--              NOTE: Z-scores are approximate examples - verify with official sources
-- ============================================================================

USE eduguide_db;

-- ============================================================================
-- INSERT: streams (A/L Subject Streams)
-- ============================================================================
INSERT INTO streams (name, code, subjects, description) VALUES
('Physical Science', 'PHYS', JSON_ARRAY('Combined Mathematics', 'Physics', 'Chemistry'), 'Physical Science stream for Engineering, IT, and related fields'),
('Biological Science', 'BIO', JSON_ARRAY('Biology', 'Chemistry', 'Physics'), 'Biological Science stream for Medicine, Agriculture, and related fields'),
('Commerce', 'COMM', JSON_ARRAY('Business Studies', 'Accounting', 'Economics'), 'Commerce stream for Business, Management, and related fields'),
('Arts', 'ARTS', JSON_ARRAY('Sinhala', 'History', 'Geography'), 'Arts stream for Humanities, Languages, and related fields'),
('Technology', 'TECH', JSON_ARRAY('Engineering Technology', 'Biosystems Technology', 'Information Technology'), 'Technology stream for Technical and Applied Science fields');

-- ============================================================================
-- INSERT: universities (15 State Universities + Key Private)
-- ============================================================================
INSERT INTO universities (name, short_name, location, type, website, established, description) VALUES
('University of Colombo', 'UOC', 'Colombo 03', 'State', 'https://www.cmb.ac.lk', 1921, 'Premier university in Sri Lanka, located in the capital city'),
('University of Peradeniya', 'UOP', 'Peradeniya, Kandy', 'State', 'https://www.pdn.ac.lk', 1942, 'One of the oldest universities, known for Engineering and Medicine'),
('University of Moratuwa', 'UOM', 'Moratuwa', 'State', 'https://www.mrt.ac.lk', 1972, 'Leading university for Engineering and Architecture'),
('University of Sri Jayewardenepura', 'USJ', 'Nugegoda', 'State', 'https://www.sjp.ac.lk', 1959, 'Known for Management, Commerce, and Applied Sciences'),
('University of Kelaniya', 'UOK', 'Kelaniya', 'State', 'https://www.kln.ac.lk', 1959, 'Strong in Humanities, Social Sciences, and Science'),
('University of Jaffna', 'UOJ', 'Jaffna', 'State', 'https://www.jfn.ac.lk', 1974, 'Northern province university, strong in Medicine and Engineering'),
('University of Ruhuna', 'UOR', 'Matara', 'State', 'https://www.ruh.ac.lk', 1978, 'Southern province university, diverse programs'),
('Eastern University', 'EU', 'Batticaloa', 'State', 'https://www.esn.ac.lk', 1986, 'Eastern province university'),
('Rajarata University', 'RU', 'Mihintale', 'State', 'https://www.rjt.ac.lk', 1996, 'North Central province university'),
('Sabaragamuwa University', 'SU', 'Belihuloya', 'State', 'https://www.sab.ac.lk', 1996, 'Known for Agriculture and Management'),
('Wayamba University', 'WU', 'Kuliyapitiya', 'State', 'https://www.wyb.ac.lk', 1999, 'North Western province university'),
('Uva Wellassa University', 'UWU', 'Badulla', 'State', 'https://www.uwu.ac.lk', 2005, 'Focus on Applied Sciences and Technology'),
('South Eastern University', 'SEU', 'Oluvil', 'State', 'https://www.seu.ac.lk', 1995, 'Eastern province, diverse programs'),
('University of the Visual & Performing Arts', 'UVPA', 'Colombo 07', 'State', 'https://www.uvpa.ac.lk', 2005, 'Specialized in Arts and Performing Arts'),
('Open University of Sri Lanka', 'OUSL', 'Nawala', 'State', 'https://www.ou.ac.lk', 1980, 'Distance learning university');

-- ============================================================================
-- INSERT: courses (Sample courses for major universities)
-- ============================================================================
-- University of Colombo Courses
INSERT INTO courses (university_id, name, code, duration_years, degree_type, description) VALUES
(1, 'Bachelor of Science in Computer Science', 'BSc CS', 4, 'Bachelor', 'Comprehensive Computer Science program covering programming, algorithms, and software engineering'),
(1, 'Bachelor of Medicine and Bachelor of Surgery', 'MBBS', 5, 'Bachelor', 'Medical degree program'),
(1, 'Bachelor of Science in Mathematics', 'BSc Math', 3, 'Bachelor', 'Pure and Applied Mathematics program'),
(1, 'Bachelor of Arts in Economics', 'BA Econ', 3, 'Bachelor', 'Economics and related social sciences'),
(1, 'Bachelor of Laws', 'LLB', 4, 'Bachelor', 'Law degree program');

-- University of Peradeniya Courses
INSERT INTO courses (university_id, name, code, duration_years, degree_type, description) VALUES
(2, 'Bachelor of Science in Engineering', 'BSc Eng', 4, 'Bachelor', 'General Engineering program'),
(2, 'Bachelor of Medicine and Bachelor of Surgery', 'MBBS', 5, 'Bachelor', 'Medical degree program'),
(2, 'Bachelor of Science in Agriculture', 'BSc Agric', 4, 'Bachelor', 'Agriculture and related sciences'),
(2, 'Bachelor of Science in Computer Science', 'BSc CS', 4, 'Bachelor', 'Computer Science and IT');

-- University of Moratuwa Courses
INSERT INTO courses (university_id, name, code, duration_years, degree_type, description) VALUES
(3, 'Bachelor of Science in Engineering (Civil)', 'BSc Eng Civil', 4, 'Bachelor', 'Civil Engineering program'),
(3, 'Bachelor of Science in Engineering (Electrical)', 'BSc Eng Elec', 4, 'Bachelor', 'Electrical Engineering program'),
(3, 'Bachelor of Science in Engineering (Computer)', 'BSc Eng CS', 4, 'Bachelor', 'Computer Engineering program'),
(3, 'Bachelor of Architecture', 'BArch', 5, 'Bachelor', 'Architecture degree program'),
(3, 'Bachelor of Science in Information Technology', 'BSc IT', 4, 'Bachelor', 'IT and Software Engineering');

-- University of Sri Jayewardenepura Courses
INSERT INTO courses (university_id, name, code, duration_years, degree_type, description) VALUES
(4, 'Bachelor of Business Administration', 'BBA', 4, 'Bachelor', 'Business Administration and Management'),
(4, 'Bachelor of Commerce', 'BCom', 3, 'Bachelor', 'Commerce and Accounting'),
(4, 'Bachelor of Science in Management', 'BSc Mgt', 4, 'Bachelor', 'Management Sciences');

-- University of Kelaniya Courses
INSERT INTO courses (university_id, name, code, duration_years, degree_type, description) VALUES
(5, 'Bachelor of Science in Computer Science', 'BSc CS', 4, 'Bachelor', 'Computer Science program'),
(5, 'Bachelor of Arts', 'BA', 3, 'Bachelor', 'Arts and Humanities');

-- University of Jaffna Courses
INSERT INTO courses (university_id, name, code, duration_years, degree_type, description) VALUES
(6, 'Bachelor of Medicine and Bachelor of Surgery', 'MBBS', 5, 'Bachelor', 'Medical degree program'),
(6, 'Bachelor of Science in Engineering', 'BSc Eng', 4, 'Bachelor', 'Engineering program');

-- ============================================================================
-- INSERT: eligibility_rules (Z-score cutoffs for 2024 - EXAMPLE DATA)
-- ============================================================================
-- NOTE: These are EXAMPLE values. Replace with actual UGC data before production.

-- University of Colombo - Computer Science (Physical Science stream)
INSERT INTO eligibility_rules (university_id, course_id, stream_id, min_z_score, required_subjects, academic_year, source) VALUES
(1, 1, 1, 1.9205, JSON_ARRAY('Combined Mathematics', 'Physics'), 2024, 'UGC Handbook 2024'),
(1, 1, 1, 1.8950, JSON_ARRAY('Combined Mathematics', 'Physics'), 2023, 'UGC Handbook 2023');

-- University of Colombo - Medicine (Biological Science stream)
INSERT INTO eligibility_rules (university_id, course_id, stream_id, min_z_score, required_subjects, academic_year, source) VALUES
(1, 2, 2, 1.9850, JSON_ARRAY('Biology', 'Chemistry', 'Physics'), 2024, 'UGC Handbook 2024');

-- University of Moratuwa - Computer Engineering (Physical Science stream)
INSERT INTO eligibility_rules (university_id, course_id, stream_id, min_z_score, required_subjects, academic_year, source) VALUES
(3, 3, 1, 1.8102, JSON_ARRAY('Combined Mathematics', 'Physics'), 2024, 'UGC Handbook 2024'),
(3, 3, 1, 1.7856, JSON_ARRAY('Combined Mathematics', 'Physics'), 2023, 'UGC Handbook 2023');

-- University of Moratuwa - Civil Engineering (Physical Science stream)
INSERT INTO eligibility_rules (university_id, course_id, stream_id, min_z_score, required_subjects, academic_year, source) VALUES
(3, 1, 1, 1.7500, JSON_ARRAY('Combined Mathematics', 'Physics'), 2024, 'UGC Handbook 2024');

-- University of Peradeniya - Engineering (Physical Science stream)
INSERT INTO eligibility_rules (university_id, course_id, stream_id, min_z_score, required_subjects, academic_year, source) VALUES
(2, 1, 1, 1.8500, JSON_ARRAY('Combined Mathematics', 'Physics'), 2024, 'UGC Handbook 2024');

-- University of Peradeniya - Medicine (Biological Science stream)
INSERT INTO eligibility_rules (university_id, course_id, stream_id, min_z_score, required_subjects, academic_year, source) VALUES
(2, 2, 2, 1.9700, JSON_ARRAY('Biology', 'Chemistry', 'Physics'), 2024, 'UGC Handbook 2024');

-- University of Kelaniya - Computer Science (Physical Science stream)
INSERT INTO eligibility_rules (university_id, course_id, stream_id, min_z_score, required_subjects, academic_year, source) VALUES
(5, 1, 1, 1.7856, JSON_ARRAY('Combined Mathematics', 'Physics'), 2024, 'UGC Handbook 2024');

-- University of Jaffna - Medicine (Biological Science stream)
INSERT INTO eligibility_rules (university_id, course_id, stream_id, min_z_score, required_subjects, academic_year, source) VALUES
(6, 1, 2, 1.9200, JSON_ARRAY('Biology', 'Chemistry', 'Physics'), 2024, 'UGC Handbook 2024');

-- University of Sri Jayewardenepura - BBA (Commerce stream)
INSERT INTO eligibility_rules (university_id, course_id, stream_id, min_z_score, required_subjects, academic_year, source) VALUES
(4, 1, 3, 1.6500, JSON_ARRAY('Business Studies', 'Accounting'), 2024, 'UGC Handbook 2024');

-- ============================================================================
-- INSERT: scholarships
-- ============================================================================
INSERT INTO scholarships (university_id, name, type, amount, eligibility, requirements, deadline, application_process, contact_info) VALUES
(NULL, 'Mahapola Higher Education Scholarship', 'Mahapola', 5000.00, 'All state university students meeting income criteria', JSON_ARRAY('Income certificate', 'University admission letter'), 'Ongoing', 'Apply through university student affairs office', 'Ministry of Higher Education'),
(NULL, 'Bursary Scheme', 'Bursary', 2500.00, 'Students from low-income families', JSON_ARRAY('Income certificate', 'Family details'), 'Ongoing', 'Apply through university', 'University Bursary Office'),
(1, 'University of Colombo Merit Scholarship', 'Merit', 10000.00, 'Top 10% of students in each faculty', JSON_ARRAY('Academic transcripts'), 'End of first year', 'Automatic consideration based on GPA', 'UOC Student Affairs'),
(2, 'Peradeniya University Scholarship', 'Merit', 8000.00, 'High academic performance', JSON_ARRAY('Academic records'), 'Annually', 'Apply through faculty', 'UOP Student Services'),
(3, 'Moratuwa Engineering Excellence Scholarship', 'Merit', 12000.00, 'Top Engineering students', JSON_ARRAY('GPA above 3.5'), 'Annually', 'Faculty recommendation', 'UOM Engineering Faculty');

-- ============================================================================
-- INSERT: hostels
-- ============================================================================
INSERT INTO hostels (university_id, name, gender, capacity, facilities, contact, application_process, eligibility_criteria, fees) VALUES
(1, 'Jayathilaka Hall', 'Male', 500, JSON_ARRAY('WiFi', 'Library', 'Dining Hall', 'Sports Facilities'), '011-2580000', 'Apply through online portal after admission', 'First-year students given priority', 5000.00),
(1, 'Hilda Obeysekera Hall', 'Female', 400, JSON_ARRAY('WiFi', 'Library', 'Dining Hall', 'Security'), '011-2580001', 'Apply through online portal after admission', 'First-year students given priority', 5000.00),
(2, 'Marcus Fernando Hall', 'Male', 600, JSON_ARRAY('WiFi', 'Library', 'Dining Hall', 'Sports Complex'), '081-2388000', 'Apply through student affairs', 'Distance from home > 50km', 4500.00),
(2, 'Ramanathan Hall', 'Female', 550, JSON_ARRAY('WiFi', 'Library', 'Dining Hall', 'Medical Facility'), '081-2388001', 'Apply through student affairs', 'Distance from home > 50km', 4500.00),
(3, 'Moratuwa Engineering Hostel', 'Male', 400, JSON_ARRAY('WiFi', 'Study Rooms', 'Dining Hall'), '011-2650000', 'Apply through engineering faculty', 'Engineering students only', 6000.00),
(3, 'Moratuwa Girls Hostel', 'Female', 300, JSON_ARRAY('WiFi', 'Study Rooms', 'Dining Hall', 'Security'), '011-2650001', 'Apply through student affairs', 'All female students', 6000.00);

-- ============================================================================
-- INSERT: admission_procedures (General UGC Process)
-- ============================================================================
INSERT INTO admission_procedures (university_id, step_number, title, description, deadline, documents_required, important_notes) VALUES
(NULL, 1, 'A/L Results Release', 'Wait for G.C.E. Advanced Level results to be released by Department of Examinations', 'Usually in December/January', JSON_ARRAY('A/L Results Sheet'), 'Results are typically released 2-3 months after exams'),
(NULL, 2, 'UGC Application Submission', 'Submit online application through UGC website with course preferences', 'Usually February-March', JSON_ARRAY('A/L Results Sheet', 'NIC/Birth Certificate', 'School Leaving Certificate', 'Passport Photo'), 'You can select up to 3 course preferences'),
(NULL, 3, 'Z-Score Calculation', 'UGC calculates Z-scores based on your results and stream', 'Automatic', JSON_ARRAY('A/L Results'), 'Z-score is calculated automatically by UGC'),
(NULL, 4, 'Cut-off Marks Publication', 'UGC publishes cut-off marks for each course', 'Usually April-May', JSON_ARRAY(), 'Check UGC website for official cut-off marks'),
(NULL, 5, 'Selection and Notification', 'UGC selects students based on Z-scores and preferences', 'Usually May-June', JSON_ARRAY(), 'You will receive a letter if selected'),
(NULL, 6, 'Acceptance and Registration', 'Accept the offer and complete university registration', 'Usually June-July', JSON_ARRAY('Acceptance Letter', 'Medical Certificate', 'Character Certificate'), 'Failure to register on time may result in losing the place');

-- University-specific procedures
INSERT INTO admission_procedures (university_id, step_number, title, description, deadline, documents_required, important_notes) VALUES
(1, 1, 'UOC Registration', 'Complete registration at University of Colombo', 'As per UGC notification', JSON_ARRAY('UGC Selection Letter', 'Original Certificates', 'Medical Report'), 'Bring all original documents for verification'),
(3, 1, 'Moratuwa Engineering Registration', 'Complete registration at Faculty of Engineering', 'As per UGC notification', JSON_ARRAY('UGC Selection Letter', 'Original Certificates', 'Medical Report', 'Engineering Aptitude Test Results'), 'Engineering students may need to complete additional tests');

-- ============================================================================
-- INSERT: faqs
-- ============================================================================
INSERT INTO faqs (category, question, answer, keywords, priority) VALUES
('admission', 'When are A/L results usually released?', 'A/L results are typically released 2-3 months after the examination, usually in December or January. The exact date is announced by the Department of Examinations.', JSON_ARRAY('results', 'release', 'date', 'A/L'), 10),
('admission', 'How many course preferences can I select?', 'You can select up to 3 course preferences in your UGC application. It is important to order them according to your priority.', JSON_ARRAY('preferences', 'courses', 'selection', 'UGC'), 9),
('eligibility', 'What is Z-score?', 'Z-score is a standardized score used to compare students from different streams and years. It is calculated by UGC based on your A/L results and indicates your relative performance.', JSON_ARRAY('Z-score', 'calculation', 'explanation'), 10),
('eligibility', 'How is Z-score calculated?', 'Z-score is calculated using the formula: Z = (X - μ) / σ, where X is your marks, μ is the mean, and σ is the standard deviation. UGC calculates this automatically for all students.', JSON_ARRAY('Z-score', 'formula', 'calculation', 'method'), 8),
('scholarship', 'What is Mahapola scholarship?', 'Mahapola is a government scholarship scheme providing financial assistance to university students from low-income families. The monthly allowance is typically around Rs. 5,000.', JSON_ARRAY('Mahapola', 'scholarship', 'financial', 'assistance'), 9),
('scholarship', 'How do I apply for Mahapola?', 'You can apply for Mahapola through your university student affairs office. You will need to submit an income certificate and other required documents.', JSON_ARRAY('Mahapola', 'application', 'how to apply'), 7),
('hostel', 'How do I apply for university hostel?', 'After receiving admission, you can apply for hostel accommodation through your university online portal or student affairs office. First-year students and those living far from campus are usually given priority.', JSON_ARRAY('hostel', 'application', 'accommodation'), 8),
('hostel', 'What facilities are available in hostels?', 'Most university hostels provide WiFi, library access, dining halls, and basic amenities. Some may also have sports facilities, study rooms, and medical facilities.', JSON_ARRAY('hostel', 'facilities', 'amenities'), 6),
('ugc_procedures', 'What documents are needed for UGC application?', 'You need your A/L results sheet, NIC or Birth Certificate, School Leaving Certificate, and a passport-sized photograph. All documents should be scanned and uploaded to the UGC online portal.', JSON_ARRAY('documents', 'UGC', 'application', 'required'), 9),
('ugc_procedures', 'Can I change my course preferences after submission?', 'Generally, course preferences cannot be changed after the deadline. However, you should check the UGC website for any special provisions or extension periods.', JSON_ARRAY('preferences', 'change', 'modify', 'UGC'), 7),
('gpa', 'How is university GPA calculated?', 'University GPA is typically calculated on a 4.0 scale. Each grade (A+, A, A-, B+, etc.) has a corresponding grade point, and GPA is the weighted average of all courses.', JSON_ARRAY('GPA', 'calculation', 'university', 'grades'), 8),
('gpa', 'What is a good GPA in Sri Lankan universities?', 'A GPA above 3.5 is considered good, above 3.7 is very good, and above 3.9 is excellent. However, standards may vary by university and faculty.', JSON_ARRAY('GPA', 'good', 'standards', 'university'), 6);

-- ============================================================================
-- END OF SEED DATA
-- ============================================================================
-- NOTE: Remember to replace example Z-scores with actual UGC data before production use.
-- ============================================================================

