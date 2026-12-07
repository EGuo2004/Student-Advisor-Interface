## Students
This table holds the general student information you see at the top of the plan of study

| Column             | Type         | Constraints                                                                         | Example                |
| ------------------ | ------------ | ----------------------------------------------------------------------------------- | ---------------------- |
| RIN                | Integer      | Primary key                                                                         | 123456789              |
| StudentName        | String(150)  | Not null                                                                            | "John Doe"             |
| DegreeType         | String(100)  | Not null, default 'Traditional'. One of 'Coterminal', 'Accelerated', 'Traditional'  | "Coterminal"           |
| FullTime           | Boolean      | Not null, default TRUE                                                              | True                   |
| Email              | String(255)  | Not null, unique                                                                    | "doej@rpi.edu"         |
| TotalCredits       | Integer      | Not null, default 0, must be >= 0                                                   | 32                     |
| FocusTrack         | String(150)  | Not null. Should match a focus track `CourseType` in `CourseCategories`             | "Information Security" |
| GraduationSemester | String(30)   | Not null                                                                            | "Spring 2027"          |

## PlanOfStudy
This table holds the plan of study

| Column    | Type         | Constraints                                    | Example                      |
| --------- | ------------ | ---------------------------------------------- | ---------------------------- |
| RIN       | Integer      | Primary key, foreign key to Students (cascade) | 123456789                    |
| file_name | String(255)  | Not null                                       | "John_Doe_Plan_of_Study.pdf" |
| file_data | Bytea        | Not null (the PDF itself)                      | (binary)                     |

## Courses
One row per course. Credits live here only.

| Column        | Type         | Constraints           | Example                             |
| ------------- | ------------ | --------------------- | ----------------------------------- |
| CourseCode    | String(20)   | Primary key           | "MGMT-6570"                         |
| CourseName    | String(200)  | Not null              | "Advanced Data Resource Management" |
| CourseCredits | Integer      | Not null, must be > 0 | 3                                   |

## CourseCategories
A course can appear in several categories, so there is one row per course and type pairing like Data Science appearing for both Data Science and Data Analytics. 

| Column         | Type         | Constraints                                                   | Example                |
| -------------- | ------------ | ------------------------------------------------------------- | ---------------------- |
| CourseCode     | String(20)   | Part of primary key, foreign key to Courses (cascade)         | "CSCI-6390"            |
| CourseType     | String(100)  | Part of primary key. Core area name, "Capstone", or the focus track name | "Information Security" |
| CourseCategory | String(100)  | Not null. Core area name, "Capstone", or "Focus Track"        | "Focus Track"          |

## Requirements
Fixed list of the ten degree requirement slots.

| Column              | Type         | Constraints | Example    |
| ------------------- | ------------ | ----------- | ---------- |
| RequirementID       | Integer      | Primary key | 1          |
| RequirementName     | String(255)  | Not null    | "Database" |
| RequirementCategory | String(255)  | Nullable    | "Database" |
The exact list is as follows:

| RequirementID | RequirementName | RequirementCategory |
| ------------- | --------------- | ------------------- |
| 1             | Database        | Database            |
| 2             | Data Analytics  | Data Analytics      |
| 3             | Software        | Software            |
| 4             | Management      | Management          |
| 5             | HCI             | HCI                 |
| 6             | Focus Track 1   | Focus Track         |
| 7             | Focus Track 2   | Focus Track         |
| 8             | Focus Track 3   | Focus Track         |
| 9             | Capstone        | Capstone            |
| 10            | Elective        | Elective            |

## StudentRequirements
Which course a student is using to satisfy each requirement, and when.

| Column        | Type         | Constraints                                                      | Example     |
| ------------- | ------------ | ---------------------------------------------------------------- | ----------- |
| RIN           | Integer      | Part of primary key, foreign key to Students (cascade)           | 123456789   |
| RequirementID | Integer      | Part of primary key, foreign key to Requirements (cascade)       | 1           |
| CourseCode    | String(20)   | Not null, foreign key to Courses (restrict on delete)            | "MGMT-6570" |
| Semester      | String(30)   | Not null. One of 'Fall', 'Spring', 'Summer'                      | "Fall"      |
| Year          | Integer      | Not null, must be > 0                                            | 2026        |

## Alerts
Flags a requirement row that needs review.

| Column        | Type    | Constraints                                     | Example                                                    |
| ------------- | ------- | ----------------------------------------------- | ---------------------------------------------------------- |
| AlertID       | Serial  | Primary key                                     | 1                                                          |
| RIN           | Integer | Not null, foreign key to Students (cascade)     | 675432987                                                  |
| RequirementID | Integer | Not null, foreign key to Requirements (cascade) | 7                                                          |
| Reason        | Text    | Not null                                        | "MGMT-6690 is not in the Information Security focus track" |
