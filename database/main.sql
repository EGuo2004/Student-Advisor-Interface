BEGIN;

DROP TABLE IF EXISTS Alerts;
DROP TABLE IF EXISTS StudentRequirements;
DROP TABLE IF EXISTS PlanOfStudy;
-- DROP TABLE IF EXISTS Overrides;
DROP TABLE IF EXISTS Requirements;
DROP TABLE IF EXISTS Courses;
DROP TABLE IF EXISTS Students;

CREATE TABLE Students 
(
    RIN INTEGER PRIMARY KEY,
    StudentName VARCHAR(150) NOT NULL,
    DegreeType VARCHAR(100) NOT NULL DEFAULT 'Traditional'
        CHECK (DegreeType IN ('Coterminal', 'Accelerated', 'Traditional')),
    FullTime BOOLEAN NOT NULL DEFAULT TRUE,
    Email VARCHAR(255) NOT NULL UNIQUE,
    TotalCredits INTEGER NOT NULL DEFAULT 0 CHECK (TotalCredits >= 0),
    FocusTrack VARCHAR(150) NOT NULL,
    GraduationSemester VARCHAR(30) NOT NULL
);

CREATE TABLE PlanOfStudy (
    RIN INT PRIMARY KEY,
    file_name VARCHAR(255) NOT NULL,
    file_data BYTEA NOT NULL,
    FOREIGN KEY (RIN) REFERENCES Students(RIN) ON DELETE CASCADE
);

CREATE TABLE Courses (
    CourseCode VARCHAR(20) NOT NULL,
    CourseName VARCHAR(200) NOT NULL,
    CourseCredits INTEGER NOT NULL CHECK (CourseCredits >= 0),
    CourseType VARCHAR(100) NOT NULL,
    CourseCategory VARCHAR(100) NOT NULL,
    PRIMARY KEY (CourseCode, CourseType)
);

CREATE TABLE Requirements (
    RequirementID INT PRIMARY KEY,
    RequirementName VARCHAR(255) NOT NULL,
    RequirementCategory VARCHAR(255)
);

CREATE TABLE StudentRequirements (
    RIN INT,
    RequirementID INT,
    CourseCode VARCHAR(20),
    Semester VARCHAR(30) NOT NULL,
    Year INT NOT NULL CHECK (Year >= 0),
    PRIMARY KEY (RIN, RequirementID),
    UNIQUE (RIN, CourseCode),
    FOREIGN KEY (RIN) REFERENCES Students(RIN) ON DELETE CASCADE,
    FOREIGN KEY (RequirementID) REFERENCES Requirements(RequirementID) ON DELETE CASCADE
);

CREATE TABLE Alerts (
    AlertID SERIAL NOT NULL,
    RIN INT NOT NULL,
    RequirementID INT NOT NULL,
    Reason TEXT NOT NULL,
    PRIMARY KEY (AlertID),
    UNIQUE (RIN, RequirementID),
    FOREIGN KEY (RIN) REFERENCES Students(RIN) ON DELETE CASCADE,
    FOREIGN KEY (RequirementID) REFERENCES Requirements(RequirementID) ON DELETE CASCADE
);

INSERT INTO Requirements
    (RequirementID, RequirementName, RequirementCategory)
VALUES
    (1, 'Database', 'Database'),
    (2, 'Data Analytics', 'Data Analytics'),
    (3, 'Software', 'Software'),
    (4, 'Management', 'Management'),
    (5, 'HCI', 'HCI'),
    (6, 'Focus Track 1', 'Focus Track'),
    (7, 'Focus Track 2', 'Focus Track'),
    (8, 'Focus Track 3', 'Focus Track'),
    (9, 'Capstone', 'Capstone'),
    (10, 'Elective', 'Elective');

INSERT INTO Courses
    (CourseCode, CourseName, CourseCredits, CourseType, CourseCategory)
VALUES
-- ===== CORE: Database =====
('CSCI-4380', 'Database Systems', 4, 'Database', 'Database'),
('ITWS-6250', 'Database Applications and Systems', 3, 'Database', 'Database'),
('CSCI-6390', 'Data Mining', 4, 'Database', 'Database'),
('MGMT-6570', 'Advanced Data Resource Management', 3, 'Database', 'Database'),
-- ===== CORE: Data Analytics =====
('ITWS-6350', 'Data Science', 3, 'Data Analytics', 'Data Analytics'),
('CSCI-6390', 'Data Mining', 4, 'Data Analytics', 'Data Analytics'),
('ITWS-6400', 'X-Informatics', 3, 'Data Analytics', 'Data Analytics'),
('ITWS-6600', 'Data Analytics', 3, 'Data Analytics', 'Data Analytics'),
-- ===== CORE: Software =====
('CSCI-4440', 'Software Design and Documentation', 4, 'Software', 'Software'),
('ITWS-6700', 'Software Development', 3, 'Software', 'Software'),
('ITWS-6400', 'X-Informatics', 3, 'Software', 'Software'),
-- ===== CORE: Management =====
('ITWS-6300', 'Business Issues for Engineers and Scientists', 3, 'Management', 'Management'),
('ITWS-6990', 'Master''s Thesis', 3, 'Management', 'Management'),
('MGMT-6080', 'Networks, Innovation, and Value Creation I', 3, 'Management', 'Management'),
('MGMT-6140', 'Managing Digitization and Transformation', 3, 'Management', 'Management'),
-- ===== CORE: HCI =====
('COMM-6420', 'Foundations of HCI Usability', 3, 'HCI', 'HCI'),
('MGMT-6060', 'Tech Strategy in the Age of AI', 3, 'HCI', 'HCI'),
('COMM-6880', 'Interactive Data Visualization', 3, 'HCI', 'HCI'),
-- ===== CAPSTONE =====
('ITWS-6800', 'Information Technology Master''s Capstone', 3, 'Capstone', 'Capstone'),
('MGMT-6445', 'Business Capstone', 3, 'Capstone', 'Capstone'),
('ITWS-6980', 'Master''s Project', 3, 'Capstone', 'Capstone'),
('ITWS-6990', 'Master''s Thesis', 3, 'Capstone', 'Capstone'),
-- ===== FOCUS TRACK: Cognitive Computing =====
('COGS-6210', 'Cognitive Modeling I', 4, 'Cognitive Computing', 'Focus Track'),
('CSCI-6100', 'Machine Learning from Data', 4, 'Cognitive Computing', 'Focus Track'),
('CSCI-6270', 'Computational Vision', 4, 'Cognitive Computing', 'Focus Track'),
('CSCI-6390', 'Data Mining', 4, 'Cognitive Computing', 'Focus Track'),
('ITWS-6400', 'X-Informatics', 3, 'Cognitive Computing', 'Focus Track'),
('ISYE-4260', 'Human Performance Modeling and Support', 3, 'Cognitive Computing', 'Focus Track'),
('PSYC-4370', 'Cognitive Psychology', 4, 'Cognitive Computing', 'Focus Track'),
-- ===== FOCUS TRACK: Data Science and Analytics =====
('ITWS-6350', 'Data Science', 3, 'Data Science and Analytics', 'Focus Track'),
('ITWS-6400', 'X-Informatics', 3, 'Data Science and Analytics', 'Focus Track'),
('ITWS-6600', 'Data Analytics', 3, 'Data Science and Analytics', 'Focus Track'),
('COMM-6880', 'Interactive Data Visualization', 3, 'Data Science and Analytics', 'Focus Track'),
('CSCI-4150', 'Introduction to AI', 4, 'Data Science and Analytics', 'Focus Track'),
('CSCI-4220', 'Network Programming', 4, 'Data Science and Analytics', 'Focus Track'),
('CSCI-6360', 'Parallel Computing', 4, 'Data Science and Analytics', 'Focus Track'),
('CSCI-6100', 'Machine Learning from Data', 4, 'Data Science and Analytics', 'Focus Track'),
('CSCI-4020', 'Design and Analysis of Algorithms', 4, 'Data Science and Analytics', 'Focus Track'),
('CSCI-6270', 'Computational Vision', 4, 'Data Science and Analytics', 'Focus Track'),
('CSCI-6390', 'Data Mining', 4, 'Data Science and Analytics', 'Focus Track'),
('ISYE-4140', 'Statistical Analysis', 4, 'Data Science and Analytics', 'Focus Track'),
('ISYE-6360', 'Applied Data Science', 3, 'Data Science and Analytics', 'Focus Track'),
('ISYE-6350', 'Systems Engineering and Social Media', 3, 'Data Science and Analytics', 'Focus Track'),
('ITWS-6440', 'Big Data Policy', 3, 'Data Science and Analytics', 'Focus Track'),
('MGMT-6100', 'Foundations of Data Science', 3, 'Data Science and Analytics', 'Focus Track'),
('MGMT-6560', 'Introduction to Machine Learning Applications', 3, 'Data Science and Analytics', 'Focus Track'),
('ITWS-4320', 'Ethical Informatics', 4, 'Data Science and Analytics', 'Focus Track'),
-- ===== FOCUS TRACK: Database and Intelligent Systems =====
('CSCI-4150', 'Introduction to AI', 4, 'Database and Intelligent Systems', 'Focus Track'),
('CSCI-6100', 'Machine Learning from Data', 4, 'Database and Intelligent Systems', 'Focus Track'),
('CSCI-6390', 'Data Mining', 4, 'Database and Intelligent Systems', 'Focus Track'),
('CSCI-6510', 'Distributed Algorithms and Systems', 4, 'Database and Intelligent Systems', 'Focus Track'),
('ITWS-6350', 'Data Science', 3, 'Database and Intelligent Systems', 'Focus Track'),
('ITWS-6600', 'Data Analytics', 3, 'Database and Intelligent Systems', 'Focus Track'),
-- ===== FOCUS TRACK: Financial Engineering =====
('MGMT-7760', 'Risk Analytics and Management', 3, 'Financial Engineering', 'Focus Track'),
('MATP-4700', 'Mathematical Models of Operations Research', 4, 'Financial Engineering', 'Focus Track'),
('MATP-4820', 'Computational Optimization', 4, 'Financial Engineering', 'Focus Track'),
('MGMT-6020', 'Financial Management I', 3, 'Financial Engineering', 'Focus Track'),
('MGMT-6370', 'Advanced Options, Futures and Derivatives Markets', 3, 'Financial Engineering', 'Focus Track'),
('MGMT-6420', 'Student Managed Investment Fund', 3, 'Financial Engineering', 'Focus Track'),
('MGMT-6510', 'Financial Computation & Simulation', 3, 'Financial Engineering', 'Focus Track'),
('MGMT-6520', 'Financial Modeling and Optimization', 3, 'Financial Engineering', 'Focus Track'),
-- ===== FOCUS TRACK: Human Computer Interaction =====
('COMM-4470', 'Information Design', 4, 'Human Computer Interaction', 'Focus Track'),
('COMM-4690', 'AI for UX/UI Design', 4, 'Human Computer Interaction', 'Focus Track'),
('ARTS-4090', 'Art and Code and Interactivity', 4, 'Human Computer Interaction', 'Focus Track'),
('COMM-6880', 'Interactive Data Visualization', 3, 'Human Computer Interaction', 'Focus Track'),
('ISYE-4260', 'Human Performance Modeling and Support', 3, 'Human Computer Interaction', 'Focus Track'),
-- ===== FOCUS TRACK: Information Security =====
('ITWS-6961', 'Cloud Security', 3, 'Information Security', 'Focus Track'),
('CSCI-4210', 'Operating Systems', 4, 'Information Security', 'Focus Track'),
('CSCI-6230', 'Cryptography and Network Security I', 4, 'Information Security', 'Focus Track'),
('ITWS-6370', 'Information System Security', 3, 'Information Security', 'Focus Track'),
('ITWS-4850', 'Modern Binary Exploitation', 4, 'Information Security', 'Focus Track'),
('CSCI-6964', 'Hardware Security', 3, 'Information Security', 'Focus Track'),
('CSCI-6450', 'Principles of Program Analysis', 4, 'Information Security', 'Focus Track'),
('ITWS-6440', 'Big Data Policy', 3, 'Information Security', 'Focus Track'),
('CSCI-4961', 'Network Security and Defense', 4, 'Information Security', 'Focus Track'),
('ITWS-4320', 'Ethical Informatics', 4, 'Information Security', 'Focus Track'),
-- ===== FOCUS TRACK: Information Systems Engineering =====
('CSCI-6390', 'Data Mining', 4, 'Information Systems Engineering', 'Focus Track'),
('ISYE-6610', 'Systems Modeling in Decision Sciences', 3, 'Information Systems Engineering', 'Focus Track'),
('ISYE-6620', 'Discrete-Event Simulation', 3, 'Information Systems Engineering', 'Focus Track'),
('ITWS-6600', 'Data Analytics', 3, 'Information Systems Engineering', 'Focus Track'),
('MGMT-6140', 'Managing Digitization and Transformation', 3, 'Information Systems Engineering', 'Focus Track'),
('MGMT-6570', 'Advanced Data Resource Management', 3, 'Information Systems Engineering', 'Focus Track'),
-- ===== FOCUS TRACK: Management Information Systems =====
('CSCI-6390', 'Data Mining', 4, 'Management Information Systems', 'Focus Track'),
('MGMT-4150', 'IT Project Management', 4, 'Management Information Systems', 'Focus Track'),
('MGMT-6060', 'Tech Strategy in the Age of AI', 3, 'Management Information Systems', 'Focus Track'),
('MGMT-6080', 'Networks, Innovation, and Value Creation I', 3, 'Management Information Systems', 'Focus Track'),
('MGMT-6140', 'Managing Digitization and Transformation', 3, 'Management Information Systems', 'Focus Track'),
('MGMT-6560', 'Intro to Machine Learning Applications', 3, 'Management Information Systems', 'Focus Track'),
('MGMT-6570', 'Advanced Data Resource Management', 3, 'Management Information Systems', 'Focus Track'),
('MGMT-6690', 'Negotiations', 3, 'Management Information Systems', 'Focus Track'),
('MGMT-6720', 'Internet Marketing', 3, 'Management Information Systems', 'Focus Track'),
-- ===== FOCUS TRACK: Networking =====
('CSCI-4220', 'Network Programming', 4, 'Networking', 'Focus Track'),
('CSCI-6360', 'Parallel Computing', 4, 'Networking', 'Focus Track'),
('CSCI-6230', 'Cryptography and Network Security I', 4, 'Networking', 'Focus Track'),
('CSCI-6250', 'Frontiers of Network Science', 4, 'Networking', 'Focus Track'),
('CSCI-6510', 'Distributed Algorithms and Systems', 4, 'Networking', 'Focus Track'),
('ECSE-4670', 'Computer Communication Networks', 3, 'Networking', 'Focus Track'),
-- ===== FOCUS TRACK: Software Design and Engineering =====
('CSCI-4210', 'Operating Systems', 4, 'Software Design and Engineering', 'Focus Track'),
('CSCI-6360', 'Parallel Computing', 4, 'Software Design and Engineering', 'Focus Track'),
('CSCI-4430', 'Programming Languages', 4, 'Software Design and Engineering', 'Focus Track'),
('CSCI-4440', 'Software Design and Documentation', 4, 'Software Design and Engineering', 'Focus Track'),
('CSCI-6510', 'Distributed Algorithms and Systems', 4, 'Software Design and Engineering', 'Focus Track'),
('ITWS-6400', 'X-Informatics', 3, 'Software Design and Engineering', 'Focus Track'),
('ITWS-6700', 'Software Development', 3, 'Software Design and Engineering', 'Focus Track'),
('COMM-4690', 'AI for UX/UI Design', 4, 'Software Design and Engineering', 'Focus Track'),
('COMM-6880', 'Interactive Data Visualization', 3, 'Software Design and Engineering', 'Focus Track'),
-- ===== FOCUS TRACK: Web Science =====
('COMM-4470', 'Information Design', 4, 'Web Science', 'Focus Track'),
('COMM-4580', 'Advertising and Culture', 4, 'Web Science', 'Focus Track'),
('COMM-4690', 'AI for UX/UI Design', 4, 'Web Science', 'Focus Track'),
('COMM-6880', 'Interactive Data Visualization', 3, 'Web Science', 'Focus Track'),
('CSCI-4220', 'Network Programming', 4, 'Web Science', 'Focus Track'),
('CSCI-6510', 'Distributed Algorithms and Systems', 4, 'Web Science', 'Focus Track'),
('ITWS-6400', 'X-Informatics', 3, 'Web Science', 'Focus Track'),
('MGMT-6720', 'Internet Marketing', 3, 'Web Science', 'Focus Track'),
('CSCI-6100', 'Machine Learning from Data', 4, 'Web Science', 'Focus Track'),
('CSCI-6340', 'Ontologies', 4, 'Web Science', 'Focus Track'),
('ITWS-6350', 'Data Science', 3, 'Web Science', 'Focus Track'),
('ITWS-6600', 'Data Analytics', 3, 'Web Science', 'Focus Track');


INSERT INTO Students (RIN, StudentName, DegreeType, FullTime, Email, TotalCredits, FocusTrack, GraduationSemester) VALUES
(987654321, 'John Smith', 'Traditional', TRUE, 'smithj100@rpi.edu', 32, 'Software Design and Engineering', 'Spring 2027'),
(675432987, 'Jen Master',  'Coterminal',  TRUE, 'mastaj56@rpi.edu',   32, 'Information Security',          'Spring 2027'),
(145347869, 'Jane Doe',    'Coterminal',  TRUE, 'doej9@rpi.edu',      32, 'Information Security',          'Spring 2027');


-- INSERT INTO PlanOfStudy (RIN, file_name, file_data) VALUES
-- (987654321, 'John_Smith_Simulated_Plan_of_Study.pdf', pg_read_binary_file('/path/to/John_Smith_Simulated_Plan_of_Study.pdf')),
-- (675432987, 'Jen_Master_Simulated_Plan_of_Study.pdf', pg_read_binary_file('/path/to/Jen_Master_Simulated_Plan_of_Study.pdf')),
-- (145347869, 'Jane_Doe_Simulated_Plan_of_Study.pdf',   pg_read_binary_file('/path/to/Jane_Doe_Simulated_Plan_of_Study.pdf'));


INSERT INTO StudentRequirements (RIN, RequirementID, CourseCode, Semester, Year) VALUES
-- John Smith
(987654321, 1,  'MGMT-6570', 'Fall',   2026),
(987654321, 2,  'ITWS-6350', 'Fall',   2026),
(987654321, 3,  'ITWS-6700', 'Spring', 2027),
(987654321, 4,  'ITWS-6300', 'Fall',   2026),
(987654321, 5,  'COMM-6420', 'Fall',   2026),
(987654321, 6,  'ITWS-6400', 'Spring', 2027),
(987654321, 7,  'CSCI-6360', 'Fall',   2026),
(987654321, 8,  'COMM-4690', 'Spring', 2027),
(987654321, 9,  'ITWS-6980', 'Spring', 2027),
(987654321, 10, 'MGMT-6720', 'Spring', 2027),
-- Jen Master
(675432987, 1,  'CSCI-4380', 'Fall',   2026),
(675432987, 2,  'ITWS-6600', 'Spring', 2027),
(675432987, 3,  'CSCI-4440', 'Fall',   2026),
(675432987, 4,  'ITWS-6300', 'Fall',   2026),
(675432987, 5,  'COMM-6420', 'Fall',   2026),
(675432987, 6,  'ITWS-6961', 'Fall',   2026),
(675432987, 7,  'MGMT-6690', 'Spring', 2027),
(675432987, 8,  'CSCI-6964', 'Spring', 2027),
(675432987, 9,  'ITWS-6800', 'Spring', 2027),
(675432987, 10, 'ITWS-6400', 'Spring', 2027),
-- Jane Doe
(145347869, 1,  'ITWS-6250', 'Fall',   2026),
(145347869, 2,  'ITWS-6350', 'Fall',   2026),
(145347869, 3,  'ITWS-6400', 'Spring', 2027),
(145347869, 4,  'ITWS-6300', 'Fall',   2026),
(145347869, 5,  'MGMT-6060', 'Fall',   2026),
(145347869, 6,  'ITWS-6370', 'Spring', 2027),
(145347869, 7,  'CSCI-6964', 'Spring', 2027),
(145347869, 8,  'ITWS-4850', 'Fall',   2026),
(145347869, 9,  'ITWS-6800', 'Spring', 2027),
(145347869, 10, 'ITWS-4320', 'Spring', 2027);

COMMIT;
