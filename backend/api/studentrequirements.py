from flask import Blueprint, jsonify, request, current_app
from api.config import get_db_connection

studentrequirements_bp = Blueprint("studentrequirements", __name__)

@studentrequirements_bp.route("/studentrequirements", methods=["GET"])
def get_student_requirements():
    try:
        rin = request.args.get("RIN")
        if not rin:
            return jsonify(good=False, error="RIN is required"), 400

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM StudentRequirements WHERE RIN = %s",
            (rin,)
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


@studentrequirements_bp.route("/studentrequirements", methods=["POST"])
def create_student_requirements():
    try:
        data = request.get_json()
        rin = data.get("RIN")
        requirement_id = data.get("RequirementID")
        course_code = data.get("CourseCode")
        semester = data.get("Semester")
        year = data.get("Year")

        if not rin or not requirement_id or not course_code or not semester or year is None:
            return jsonify(good=False, error="All fields are required"), 400

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO StudentRequirements (RIN, RequirementID, CourseCode, Semester, Year) VALUES (%s, %s, %s, %s, %s)",
            (rin, requirement_id, course_code, semester, year)
        )
        connection.commit()

        cursor.close()
        connection.close()
        return jsonify(good=True, message="Student requirements created successfully"), 201
        
    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500

@studentrequirements_bp.route("/studentrequirements", methods=["PUT"])
def update_student_requirements():
    try:
        data = request.get_json()
        rin = data.get("RIN")
        requirement_id = data.get("RequirementID")
        course_code = data.get("CourseCode")
        semester = data.get("Semester")
        year = data.get("Year")

        if not rin or not requirement_id:
            return jsonify(good=False, error="RIN and RequirementID are required"), 400

        connection = get_db_connection()
        cursor = connection.cursor()

        update_fields = []
        params = []

        if course_code is not None:
            update_fields.append('CourseCode = %s')
            params.append(course_code)
        if semester is not None:
            update_fields.append('Semester = %s')
            params.append(semester)
        if year is not None:
            update_fields.append('Year = %s')
            params.append(year)

        if not update_fields:
            return jsonify(good=False, error="At least one field to update is required"), 400

        params.extend([rin, requirement_id])
        update_query = f"UPDATE StudentRequirements SET {', '.join(update_fields)} WHERE RIN = %s AND RequirementID = %s"
        
        cursor.execute(update_query, tuple(params))
        if cursor.rowcount == 0:
            cursor.close()
            connection.close()
            return jsonify(good=False, error="No matching record found to update"), 404
        connection.commit()

        cursor.close()
        connection.close()
        return jsonify(good=True, message="Student requirements updated successfully"), 200
        
    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500

@studentrequirements_bp.route("/studentrequirements", methods=["DELETE"])
def delete_student_requirements():
    try:
        rin = request.args.get("RIN")
        if not rin:
            return jsonify(good=False, error="RIN is required"), 400

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM StudentRequirements WHERE RIN = %s",
            (rin,)
        )
        if cursor.rowcount == 0:
            cursor.close()
            connection.close()
            return jsonify(good=False, error="No student requirements found for the given RIN"), 404
        connection.commit()

        cursor.close()
        connection.close()
        return jsonify(good=True, message="Student requirements deleted successfully"), 200 
        
    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500