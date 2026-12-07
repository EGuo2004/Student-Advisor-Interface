from flask import Blueprint, jsonify, request, current_app
from api.config import get_db_connection

courses_bp = Blueprint("courses", __name__)

@courses_bp.route("/courses", methods=["GET"])
def get_courses():
    try:
        courses = request.args.get("CourseCode")
        if not courses:
            return jsonify(good=False, error="CourseCode is required"), 400

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM CourseCategories JOIN Courses ON CourseCategories.CourseCode = Courses.CourseCode WHERE Courses.CourseCode = %s",
            (courses,)
        )
        data = cursor.fetchall()
        column_names = [desc[0] for desc in cursor.description]

        dictionary = [
            dict(zip(column_names, row))
            for row in data
        ]

        cursor.close()
        connection.close()
        return jsonify(good=True, data=dictionary), 200 
    
    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500

@courses_bp.route("/courses", methods=["POST"])
def create_course():
    try:
        data = request.get_json()
        course_code = data.get("CourseCode")
        course_name = data.get("CourseName")
        credits = data.get("CourseCredits")
        course_type = data.get("CourseType")
        course_category = data.get("CourseCategory")

        if (not course_code or not course_name or credits is None or not course_type or not course_category):
            return jsonify(good=False, error="CourseCode, CourseName, CourseCredits, CourseType, and CourseCategory are required"), 400

        connection = get_db_connection()
        with connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1 FROM Courses WHERE CourseCode = %s", (course_code,))
                course_exists = cursor.fetchone() is not None

                if not course_exists:
                    if not course_name or credits is None:
                        return jsonify(good=False, error="CourseName and CourseCredits are required for a new course"), 400
                    if not isinstance(credits, int) or isinstance(credits, bool) or credits <= 0:
                        return jsonify(good=False, error="CourseCredits must be a positive integer"), 400

                    cursor.execute("INSERT INTO Courses (CourseCode, CourseName, CourseCredits) VALUES (%s, %s, %s)", (course_code, course_name, credits))

                cursor.execute(
                    "INSERT INTO CourseCategories (CourseCode, CourseType, CourseCategory) VALUES (%s, %s, %s)",
                    (course_code, course_type, course_category)
                )
                connection.commit()
                cursor.close()
        connection.close()
        return jsonify(good=True, message="Course created successfully"), 201
    
    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500

@courses_bp.route("/courses", methods=["PUT"])
def update_course():
    try:
        data = request.get_json()
        course_code = data.get("CourseCode")
        course_name = data.get("CourseName")
        credits = data.get("CourseCredits")

        if not course_code:
            return jsonify(good=False, error="CourseCode is required"), 400

        connection = get_db_connection()
        cursor = connection.cursor()

        update_fields = []
        update_values = []

        if course_name is not None:
            update_fields.append("CourseName = %s")
            update_values.append(course_name)
        if credits is not None:
            update_fields.append("CourseCredits = %s")
            update_values.append(credits)

        if not update_fields:
            return jsonify(good=False, error="At least one field to update is required"), 400

        query_string = f"""
            UPDATE Courses
            SET {', '.join(update_fields)}
            WHERE CourseCode = %s
        """
        update_values.append(course_code)

        cursor.execute(query_string, tuple(update_values))
        if cursor.rowcount == 0:
            cursor.close()
            connection.close()
            return jsonify(good=False, error="Course not found"), 404
        connection.commit()

        cursor.close()
        connection.close()
        return jsonify(good=True, message="Course updated successfully"), 200
    
    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500

@courses_bp.route("/courses", methods=["DELETE"])
def delete_courses():
    try:
        courses = request.args.get("CourseCode")
        if not courses:
            return jsonify(good=False, error="CourseCode is required"), 400

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM Courses WHERE CourseCode = %s",
            (courses,)
        )

        if cursor.rowcount == 0:
            cursor.close()
            connection.close()
            return jsonify(good=False, error="Course not found"), 404
        connection.commit()

        cursor.close()
        connection.close()
        return jsonify(good=True, message="Courses deleted successfully"), 200 
    
    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500