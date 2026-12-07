# MSIT Plan of Study API Documentation

## Conventions

| Status | Definition                                                    |
| ------ | ------------------------------------------------------------- |
| 200    | Success                                                       |
| 201    | Created                                                       |
| 400    | Missing or invalid parameter                                  |
| 404    | No matching record (PUT and DELETE only; GET on Student also) |
| 500    | Internal error, including database constraint violations      |

## Students

### `GET /student`
Look up students. At least one query parameter is required; if both are given they are combined with AND.

| Name               | Type    | Notes              |
| ------------------ | ------- | ------------------ |
| RIN                | integer | Student ID         |
| GraduationSemester | string  | e.g. `Spring 2027` |
|                    |         |                    |
**Responses:** 
- 200 Success
- 404 No Matches
- 500 Internal Error

### `POST /student`
Create a student.

| Field              | Type    | Required | Notes                               |
| ------------------ | ------- | -------- | ----------------------------------------- |
| RIN                | integer | Yes      | Unique ID                                 |
| StudentName        | string  | Yes      | Max 150 characters                        |
| Email              | string  | Yes      | Unique, max 255 characters                |
| FocusTrack         | string  | Yes      | Should match a focus track name           |
| GraduationSemester | string  | Yes      | Max 30 characters                         |
| DegreeType         | string  | No       | Coterminal, Accelerated, or Traditional   |
| TotalCredits       | integer | No       | Default 0, must be a non-negative integer |
**Responses:** 
- 201 Successfully Created
- 400 Missing Fields or Invalid Input for a given field
- 500 Internal Error

### `PUT /student`
Update a Student

| Field              | Type    | Required | Notes                                       |
| ------------------ | ------- | -------- | ------------------------------------------------- |
| RIN                | integer | Yes      | Identifies the student (cannot be changed)        |
| StudentName        | string  | No       |                                                   |
| DegreeType         | string  | No       |                                                   |
| Email              | string  | No       |                                                   |
| TotalCredits       | integer | No       | Also recomputes `FullTime` (below 12 = part-time) |
| FocusTrack         | string  | No       |                                                   |
| GraduationSemester | string  | No       |                                                   |
**Responses:** 
- 200 Success
- 400 Missing Parameter(s)
- 404 No Matches
- 500 Internal Error

### `DELETE /student`

Delete students. Cascades to their plan of study, requirements, and alerts.

| Name               | Type    | Required | Notes                                          |
| ------------------ | ------- | -------- | ---------------------------------------------------- |
| RIN                | integer | One of   | Delete Specific Student                              |
| GraduationSemester | string  | One of   | Deletes every student in that semester if used alone |
**Responses:** 
- 200 Success
- 404 No Matches
- 500 Internal Error
---
## Plan of Study

### `GET /planofstudy`

Obtain the Plan of Study

| Name | Type    | Required | Notes |
| ---- | ------- | -------- | ----------- |
| RIN  | integer | Yes      | Student ID  |
**Responses:** 
- 200 Success
- 400 Missing Fields
- 404 No Matches
- 500 Internal Error
---
## Courses

### `GET /courses`

Get a Course

| Name       | Type   | Required | Notes                                  |
| ---------- | ------ | -------- | -------------------------------------------- |
| CourseCode | string | Yes      | Exact match. There is no list-all endpoint.  |
**Responses:** 
- 200 Success
- 400 Missing Fields
- 500 Internal Error

### `POST /courses`

Add a Course

| Field          | Type    | Required | Notes      |
| -------------- | ------- | -------- | ---------------- |
| CourseCode     | string  | Yes      |                  |
| CourseName     | string  | If New   |                  |
| CourseCredits  | integer | If New   | Must be > 0      |
| CourseType     | string  | Yes      | See known issues |
| CourseCategory | string  | Yes      | See known issues |
**Responses:** 
- 201 Successfully Created
- 400 Missing Fields or Invalid Input for a given field
- 500 Internal Error

### `PUT /courses`

Edit a course

| Field          | Type    | Required | Notes      |
| -------------- | ------- | -------- | ---------------- |
| CourseCode     | string  | Yes      |                  |
| CourseName     | string  | If New   |                  |
| CourseCredits  | integer | If New   | Must be > 0      |
**Responses:** 
- 200 Successfully Created
- 400 Missing Fields or Invalid Input for a given field
- 404 No Matches
- 500 Internal Error

### `DELETE /courses`

Delete a course by CourseCode

| Name       | Type   | Required | Notes |
| ---------- | ------ | -------- | ----- |
| CourseCode | string | Yes      |       |
**Responses:** 
- 200 Success
- 400 Missing Fields
- 404 No Matches
- 500 Internal Error

---
## Requirements

### `GET /requirements`

Returns all ten requirement slots. 

---

## Student Requirements

### `GET /studentrequirements`

Get all requirements of a student

| Name | Type    | Required | Notes |
| ---- | ------- | -------- | ----- |
| RIN  | integer | Yes      |       |
**Responses:** 
- 200 Success
- 400 Missing Fields
- 500 Internal Error

### `POST /studentrequirements`

Add a student requirement

| Field         | Type    | Required | Notes                      |
| ------------- | ------- | -------- | -------------------------- |
| RIN           | integer | Yes      |                            |
| RequirementID | integer | Yes      | 1 to 10                    |
| CourseCode    | string  | Yes      | Must exist in `Courses`    |
| Semester      | string  | Yes      | `Fall`, `Spring`, `Summer` |
| Year          | integer | Yes      | Must be > 0                |
**Responses:** 
- 201 Successfully Created
- 400 Missing Fields or Invalid Input for a given field
- 500 Internal Error

### `PUT /studentrequirements`

Edit the requirement of a student

| Field         | Type    | Required | Notes                      |
| ------------- | ------- | -------- | -------------------------- |
| RIN           | integer | Yes      |                            |
| RequirementID | integer | Yes      | 1 to 10                    |
| CourseCode    | string  | Oneof    | Must exist in `Courses`    |
| Semester      | string  | Oneof    | `Fall`, `Spring`, `Summer` |
| Year          | integer | Oneof    | Must be > 0                
**Responses:** 
- 200 Success
- 400 Missing Fields
- 404 No Matches
- 500 Internal Error

### `DELETE /studentrequirements`

Delete all requirements of a student

| Name | Type    | Required | Notes |
| ---- | ------- | -------- | ----- |
| RIN  | integer | Yes      |       |
**Responses:** 
- 200 Success
- 400 Missing Fields
- 404 No Matches
- 500 Internal Error

---

## Alerts

### `GET /alerts`

Get all alerts for a student

| Name | Type    | Required | Notes |
| ---- | ------- | -------- | ----- |
| RIN  | integer | Yes      |       |
**Responses:** 
- 200 Success
- 400 Missing Fields
- 500 Internal Error
### `POST /alerts`

Add an alert

| Field         | Type    | Required |
| ------------- | ------- | -------- |
| RIN           | integer | Yes      |
| RequirementID | integer | Yes      |
| Reason        | string  | Yes      |
**Responses:** 
- 201 Successfully Created
- 400 Missing Fields or Invalid Input for a given field
- 500 Internal Error

### `PUT /alerts`

Update an alert

| Field         | Type    | Required |
| ------------- | ------- | -------- |
| RIN           | integer | Yes      |
| RequirementID | integer | Yes      |
| Reason        | string  | Yes      |
**Responses:** 
- 200 Success
- 400 Missing Fields
- 404 No Matches
- 500 Internal Error

### `DELETE /alerts`

Delete an alert

| Name          | Type    | Required | Notes                                      |
| ------------- | ------- | -------- | ------------------------------------------------ |
| RIN           | integer | Yes      |                                                  |
| RequirementID | integer | No       | If omitted, deletes all alerts for the student   |
**Responses:** 
- 200 Success
- 400 Missing Fields
- 404 No Matches
- 500 Internal Error
