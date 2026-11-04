from flask import Blueprint, jsonify, request, current_app
from api.config import get_db_connection

courses_bp = Blueprint("courses", __name__)
connection = get_db_connection()

@courses_bp.route("/courses", methods=["GET"])
def get_courses():
    try:
        courses = request.args.get("CourseCode")
        if not courses:
            return jsonify(good=False, error="CourseCode is required"), 400

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM Courses WHERE CourseCode = %s",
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