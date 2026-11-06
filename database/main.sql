BEGIN;

DROP TABLE IF EXISTS Alerts;
DROP TABLE IF EXISTS StudentRequirements;
DROP TABLE IF EXISTS PlanOfStudy;
DROP TABLE IF EXISTS Overrides;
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
    CourseCode VARCHAR(20) PRIMARY KEY,
    CourseName VARCHAR(200) NOT NULL,
    CourseCredits INTEGER NOT NULL CHECK (CourseCredits >= 0),
    CourseType VARCHAR(100),
    CourseCategory VARCHAR(100) NOT NULL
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
    FOREIGN KEY (RequirementID) REFERENCES Requirements(RequirementID) ON DELETE CASCADE,
    FOREIGN KEY (CourseCode) REFERENCES Courses(CourseCode) ON DELETE CASCADE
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

COMMIT;
