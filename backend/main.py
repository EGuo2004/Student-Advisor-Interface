from os import getenv
from urllib.parse import urlparse
from flask import Flask, send_from_directory
from flask_cors import CORS

from api.alerts import alerts_bp
from api.courses import courses_bp
from api.planofstudy import planofstudy_bp
from api.requirements import requirements_bp
from api.student import student_bp
from api.studentrequirements import studentrequirements_bp

app = Flask(__name__, static_url_path='', static_folder='web/static')
CORS(app, resources={r"/api/*": {"origins": "*"}})

app.register_blueprint(alerts_bp)
app.register_blueprint(courses_bp)
app.register_blueprint(planofstudy_bp)
app.register_blueprint(requirements_bp)
app.register_blueprint(student_bp)
app.register_blueprint(studentrequirements_bp)

@app.route("/")
@app.route("/<path:path>")
def index():
    """
    Serve front-end.
    """

    return send_from_directory('web/static', 'index.html')

if __name__ == "__main__":  
    app.run(
        host="0.0.0.0",
        debug=bool(getenv("FLASK_DEBUG")),
        port=int(getenv("FLASK_PORT", 5000)),
    )


# from os import getenv
# from flask import Flask, jsonify, request
# from flask_cors import CORS
# import psycopg2 as psql

# app = Flask(__name__)
# CORS(app)

# connection = psql.connect(
#     dbname=getenv("DATABASE_NAME"),
#     user=getenv("DATABASE_USER"),
#     password=getenv("DATABASE_PASSWORD"),
#     host=getenv("DATABASE_HOST"),
#     port=int(getenv("DATABASE_PORT", "5432")),
# )


# #Get student by RIN
# @app.route("/api/students/<int:id>", methods=["GET"])
# def get_students(id):
#     try:
#         cursor = connection.cursor()
#         cursor.execute(
#             """
#             SELECT s.rin AS "RIN",
#                    s.studentname AS "StudentName",
#                    s.coterminal AS "Coterminal",
#                    s.email AS "Email",
#                    s.totalcredits AS "TotalCredits",
#                    s.focustrack AS "FocusTrack",
#                    c.coursecode AS "CourseCode",
#                    c.coursename AS "CourseName",
#                    c.coursecredits AS "CourseCredits",
#                    sr.semester AS "Semester",
#                    sr.year AS "Year",
#                    r.requirementname AS "RequirementName"
#             FROM students s
#             LEFT JOIN studentrequirements sr ON sr.rin = s.rin
#             LEFT JOIN courses c ON c.coursecode = sr.coursecode
#             LEFT JOIN requirements r ON r.requirementid = sr.requirementid
#             WHERE s.rin = %s
#             ORDER BY r.requirementid;
#             """,
#             (id,),
#         )

#         rows = cursor.fetchall()
#         columns = [column[0] for column in cursor.description]
#         cursor.close()

#         if not rows:
#             return jsonify(good=False, error="student not found"), 404

#         records = [dict(zip(columns, row)) for row in rows]

#         student_fields = (
#             "RIN", "StudentName", "Coterminal",
#             "Email", "TotalCredits", "FocusTrack"
#         )
#         student = {
#             field: records[0][field]
#             for field in student_fields
#         }

#         student["plan"] = [
#             {
#                 "CourseCode": record["CourseCode"],
#                 "CourseName": record["CourseName"],
#                 "CourseCredits": record["CourseCredits"],
#                 "Semester": record["Semester"],
#                 "Year": record["Year"],
#                 "RequirementName": record["RequirementName"],
#             }
#             for record in records
#             if record["CourseCode"] is not None
#         ]

#         return jsonify(good=True, data=student), 200

#     except Exception as e:
#         app.logger.exception("Failed to get student")
#         connection.rollback()
#         return jsonify(good=False, error="internal server error"), 500


# #Get courses by CourseName OR CourseCode
# @app.route("/api/courses", methods=["GET"])
# def get_courses():
#     try:
#         cursor = connection.cursor()
#         course_name = request.args.get("CourseName")
#         course_code = request.args.get("CourseCode")

#         if course_name:
#             cursor.execute("SELECT * FROM courses WHERE CourseName ILIKE %s;", (f"%{course_name}%",))
#         elif course_code:
#             cursor.execute("SELECT * FROM courses WHERE CourseCode ILIKE %s;", (f"%{course_code}%",))
#         else:
#             return jsonify(good=False, error="missing query parameter"), 400

#         courses = cursor.fetchall()
#         cursor.close()

#         if courses:
#             return jsonify(courses)
#         else:
#             return jsonify(good=False, error="courses not found"), 404

#     except Exception as e:
#         cursor.execute("rollback")
#         connection.commit()
#         return jsonify(good=False, error="internal server error"), 500


# #Get all overrides for a student by RIN
# @app.route("/api/overrides/<int:id>", methods=["GET"])
# def get_overrides(id):
#     try:
#         cursor = connection.cursor()
#         cursor.execute(
#             """
#             SELECT o.rin AS "RIN",
#                    o.requirementid AS "RequirementID",
#                    o.reason AS "Reason"
#             FROM overrides o
#             WHERE o.rin = %s
#             ORDER BY o.requirementid;
#             """,
#             (id,),
#         )
#         rows = cursor.fetchall()
#         cursor.close()

#         if not rows:
#             return jsonify(good=False, error="overrides not found"), 404

#         columns = [column[0] for column in cursor.description]
#         overrides = [dict(zip(columns, row)) for row in rows]
#         return jsonify(overrides)

#     except Exception as e:
#         connection.rollback()
#         return jsonify(good=False, error="internal server error"), 500


# # Check if student has met all degree requirements
# @app.route("/api/students/<int:id>/degree-status", methods=["GET"])
# def get_degree_status(id):
#     cursor = None

#     try:
#         cursor = connection.cursor()

#         cursor.execute(
#             """
#             SELECT
#                 COUNT(DISTINCT r.requirementid) AS total_requirements,
#                 COUNT(DISTINCT sr.requirementid) AS completed_requirements
#             FROM requirements r
#             LEFT JOIN studentrequirements sr
#                 ON sr.requirementid = r.requirementid
#                 AND sr.rin = %s
#             WHERE r.requirementid BETWEEN 1 AND 10;
#             """,
#             (id,),
#         )

#         total, completed = cursor.fetchone()

#         # Make sure the student actually exists
#         cursor.execute(
#             "SELECT 1 FROM students WHERE rin = %s;",
#             (id,),
#         )
#         if cursor.fetchone() is None:
#             return jsonify(
#                 good=False,
#                 error="student not found"
#             ), 404


#         met = total == 10 and completed == 10

#         return jsonify(
#             good=True,
#             data={
#                 "RIN": id,
#                 "RequirementsMet": met,
#                 "TotalRequirements": total,
#                 "CompletedRequirements": completed,
#                 "MissingRequirements": total - completed
#             }
#         ), 200

#     except Exception:
#         app.logger.exception("Failed to get degree status")
#         connection.rollback()

#         return jsonify(
#             good=False,
#             error="internal server error"
#         ), 500

#     finally:
#         if cursor is not None:
#             cursor.close()


# # Check if student is full-time for every semester
# @app.route("/api/students/<int:id>/full-time-status", methods=["GET"])
# def get_full_time_status(id):
#     cursor = None

#     try:
#         cursor = connection.cursor()

#         # Make sure the student exists
#         cursor.execute(
#             "SELECT 1 FROM students WHERE rin = %s;",
#             (id,),
#         )
#         if cursor.fetchone() is None:
#             return jsonify(
#                 good=False,
#                 error="student not found"
#             ), 404

#         cursor.execute(
#             """
#             SELECT
#                 sr.year AS "Year",
#                 sr.semester AS "Semester",
#                 COALESCE(SUM(c.coursecredits), 0) AS "TotalCredits"
#             FROM studentrequirements sr
#             LEFT JOIN courses c
#                 ON c.coursecode = sr.coursecode
#             WHERE sr.rin = %s
#             GROUP BY sr.year, sr.semester
#             ORDER BY sr.year, sr.semester;
#             """,
#             (id,),
#         )

#         rows = cursor.fetchall()

#         semesters = [
#             {
#                 "Year": row[0],
#                 "Semester": row[1],
#                 "TotalCredits": row[2],
#                 "FullTime": row[2] >= 12
#             }
#             for row in rows
#         ]

#         # No recorded semesters means status cannot be established
#         if not semesters:
#             return jsonify(
#                 good=True,
#                 data={
#                     "RIN": id,
#                     "FullTime": False,
#                     "Message": "No semester course assignments found",
#                     "Semesters": []
#                 }
#             ), 200

#         full_time = all(
#             semester["FullTime"]
#             for semester in semesters
#         )

#         return jsonify(
#             good=True,
#             data={
#                 "RIN": id,
#                 "FullTime": full_time,
#                 "MinimumCredits": 12,
#                 "Semesters": semesters
#             }
#         ), 200

#     except Exception:
#         app.logger.exception("Failed to get full-time status")
#         connection.rollback()

#         return jsonify(
#             good=False,
#             error="internal server error"
#         ), 500

#     finally:
#         if cursor is not None:
#             cursor.close()

