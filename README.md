# Important Documentation

Below is a table of the documentation for this project. Some of these may be referenced throughout this document. 

| File                                                                                                                    | Purpose                                                                                                                                                                                            |
| ----------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| API_Documentation.md                                                                                                    | Documents every endpoint currently made in the backend including required inputs and expected outputs                                                                                              |
| API_Test_Collection.postman_collection                                                                                  | A testing suite for the API utilizing simulated students and testing students. This suite is used using Postman, link will be down below.                                                          |
| Database_Documentation.md                                                                                               | Documents the structure of the database as it currently stands with column name, type, constraints and examples                                                                                    |
| Docker.md                                                                                                               | An in-depth installation guide on Docker, which is used as the current development environment                                                                                                     |
| ERDiagram_New.png                                                                                                       | A current up-to-date ER diagram for the database to use for reference if needed.                                                                                                                   |
| ERDiagram_Old.png                                                                                                       | An image of the old ER diagram for the database. This is merely for documentation purposes and is not an accurate depiction of the current database.                                               |
| Meeting_Plans.jpg                                                                                                       | An image of the plans created on a meeting with the project personnel for the UI. Details of this meeting will be included below.                                                                |
| Project_Proposal.pdf                                                                                                    | The original project proposal for this project, which goes in-depth on the purpose, goals and initial scope. It is worth noting that items were added and removed as development went on.          |
| [Figma](https://www.figma.com/design/qD2byCh3haXqhm7DWEUcHY/Student-Advisor-Interface?node-id=0-1&t=pFaDI7GfgQoEMVmg-1) | A link to the Figma design made for the frontend. This is set to view only for security sake however a copy can be made and edited as needed. If this is not possible, contact the project author. |

---
# Overview

This project is a tool designed specifically for the Graduate Program Advisor to help them with finding information regarding students. It uses a PostgreSQL relational database and a Flask REST API to centralize student graduation requirements, note problems, and store plans of study. With a single request, all relevant information about a student should be available.

The project was developed as a Master's Project at RPI and will be handed off to future Master's Project students. As such, there is extensive documentation in this codebase on all of the features developed. The level of documentation should remain consistent for all future developed features and be maintained for future developers. Additionally, the simulated data provided by the current Graduate Program Advisor is available for future developers. This data is not identifiable to any student past or present at RPI and is only an example of a student.

A meeting took place on October 23rd, 2026, in which the state of the project was reviewed, and many changes were mentioned. All of the relevant changes decided on that day are in the decision section of this document under the relevant header. Others are listed under Future Development to be considered for other developers.

In the interest of time, a frontend was never created; however, a [Figma](https://www.figma.com/design/qD2byCh3haXqhm7DWEUcHY/Student-Advisor-Interface?node-id=0-1&t=pFaDI7GfgQoEMVmg-1) wireframe of an approved rudimentary frontend design was created instead that should serve as a guide to future development.

---
# Decisions

## Technology

This project uses PostgreSQL and Flask. Postgres was used because it is an industry standard for relational databases and also has the most flexible design for future development. For the API design, Flask was chosen over Express for the added flexibility and accessibility of Python, along with better error messages.

## Database

The original design consisted of Courses, Requirements, Override, and Student tables. The Student table was split into Student and StudentRequirements to improve scalability and reduce hardcoding. StudentRequirements uses a composite key of RIN and RequirementID, with a unique constraint on RIN and CourseCode. The new constraint was created to ensure a course wasn't being used multiple times to fulfill multiple requirements. This design can be seen in [ERDiagram_Old.png](documentation/ERDiagram_Old.png).

During the October 23rd meeting, the database design was discussed extensively as it related to a frontend design. Alerts should be created when something in a student's Plan of Study is incorrect by traditional means, such as a course not listed in the course document being used for a requirement. The user could then look over all alerts and remove them if they are dealt with. Additionally, a Plan of Study table was suggested and thus created; however, it currently is not utilized in any capacity.

As the database and API development went on, changes had to be made to accommodate scalability and for practical use.  Courses was split into Courses and CourseCategory for improved functionality, scalability, and futureproofing. These tables were hard-coded with the information in the 2026-2027 Master's Document for testing purposes, and a dynamic solution is recommended. Students are verified as being full-time if they are taking 30 credits under the assumption that they aim to complete their Master's Degree in two semesters. A full ER Diagram for the current state of the database is included in the documentation under the name [ERDiagram_New.png](documentation/ERDiagram_New.png).

## API

While the skeleton of the API was designed long before the meeting on October 23rd, development of the API was still underway when the meeting occurred. As such, development was shaped by the decisions made on that day. One of the major points noted during the meeting was the importance of readability for future developers. As such, the current APIs always return a status code along with the return along with a status that describes the error to the best of the API's ability.

The API structure is also fragmented into blueprints, with a main.py that imports all of the blueprints and a config.py to add any additional configurations needed for the API. Each blueprint for the API is a separate scalable list of endpoints for a table in the database.  Requirements currently cannot be modified through the API. The plan of study endpoints are also stubbed and not functional.

## Frontend

The frontend design was done after the October 23rd meeting and followed the decisions made by the project personnel. The design was created in Figma, which can be seen in the Figma link in the documents table. In regard to the navigation bar, six elements are added, with some of them being dropdown menus.

The **Home** button should take you to a centralized homepage; however, the contents of that page are undecided and can be up to future development. The **Query** button allows for querying by Graduation Date and RIN. If searching by graduation date, a list of students will appear, and you should be able to click on a student to see information regarding the student along with the courses they are taking or plan to take to fulfill requirements. If searching by RIN, the display for a student and their courses should be shown. The **Alerts** button creates a window to input a RIN to find all alerts for a given student. **Current Plan of Study** allows for searching by either the name or the RIN of a student and will provide an interface to download the plan of study for that student. The **Resources** button opens a dropdown of common resources used by the Graduate Advisor for a variety of purposes. The list in Figma is curated based on her initial input during the meeting; however, more can be added or removed as needed. Additionally, it was mentioned that the resources link should always open in a background tab instead of overriding the current tab. Lastly, the **Admin** dropdown should be a temporary menu that allows the Graduate Advisor to mess with the website to test during development.

## Testing

The testing suite was designed in a way that it would not mess up any real data if it were to be entered. By creating testing rows and deleting them at the end of the suite, the database is not permanently modified in any way. The simulated data is also currently used for testing purposes; however, changes can be made to the testing suite should the current simulated data be removed for any reason. Each endpoint has its own folder and houses extensive testing that includes failures to test for false positives along with passes to ensure the API and, by proxy, the database are working as intended.

---
# Future Development

## Major

- Frontend
	- The frontend currently sits on Figma and is not connected. React is heavily recommended to connect the visuals to the API. React is an industry standard and is generally very flexible and therefore makes the most sense.
- Alerts
	- Alerts are currently created manually. Automatic alert creation is recommended as a React function that verifies courses as they are entered or through a dedicated check feature that scans the entire database. Embedding alert creation into existing API calls was not done to avoid mixing database calls and causing substantial scalability issues.
- Full Time
	- As mentioned previously, the Full Time column is currently determined by the total credits a student is taking. While this is correct if the student is completing their Master's in two semesters, this is not the case if they are taking more semesters. As such, some dynamic TRIGGER or VIEW in the database to update this when credits change is recommended.
- Credits
	- Credits also currently are not dynamically updated and are inputted based on the Plan of Study. A TRIGGER or VIEW that counts the credits and updates them dynamically as the Student Requirement table changes is a significant improvement. A trigger for credit calculation was implemented and reverted due to causing too many errors.
- Plan of Study API and Database
	- The plan of study API and database are currently placeholders. Endpoints to store and retrieve plans of study in Flask should be developed using file handling.
## Minor
- Requirements
	- Requirements cannot be edited through the API because other tables depend on them. Requirement categories change infrequently and can be modified directly through SQL. This should be placed at a low priority.
- Current Time/Semester
	- A frontend/backend feature that allows for tracking the current date and determining what Semester it currently is is a recommended improvement to current parts of the system as it currently stands. This would allow for better tracking of the Full Time Status and Current Credits of a given student along with any Course availabilities.
- Course Semester
	- Courses should store what semesters they are available in, and if they are not available, they should be flagged as such. Courses do not store availability since that is unpredictable. A preferred alternative is to upload the Master's Document and update the information in Courses and CourseCategories every time it changes.

---

# My Takeaways

This project taught me how to design, manage, revise, and implement a project on my own. Over the course of the past few years as an ITWS Undergraduate and Graduate student, I have done many projects with a team. With a team, I can patch my weaknesses by assigning the task to someone else who is strong in that area. This is especially prevalent in managing time and efficiency. Time allocation needs to be adaptive, and design philosophy needs to be malleable.

In terms of technical takeaways, my database design approach changed drastically. Rather than trying to maintain a large table storing all relevant information for ease of use, it makes more sense to have multiple smaller tables that allow for better scalability. Additionally, constraints are very helpful for ensuring the correct functionality of the database. However, it is important to realize that too many constraints can cause significant bugs and limit design decisions.
The plan for the project was to go further and have a rudimentary frontend that connected everything. This did not come to fruition, and in the interest of time, only the database, API, and design framework were fully completed. However, this helped me realize the importance of setting more realistic goals. My plan was designed with the mindset that redesigns would be rare, and I would get it right early. This was not the case, as major changes had to be made during the testing phase in the final weeks of the project.

This helped me achieve many of my goals, especially regarding project management and backend design. In terms of database design and API frameworks, I have a better understanding of how to create and improve them. For project management, I learned how to pace myself and set goals and deadlines, along with being flexible and adaptive. I also achieved a significant amount in frontend design, in which I was able to create a framework on my own.

---
Email: eguocsit@gmail.com 

Discord: w_d12 

Discord Preferred


