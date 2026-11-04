from flask import Blueprint, jsonify, request, current_app
from api.config import get_db_connection

student_bp = Blueprint("student", __name__)
connection = get_db_connection()

@student_bp.route("/api/student", methods=["GET"])
def get_student():
    try:
        query_params = request.args
        conditions = []
        params = []

        if "RIN" in query_params:
            conditions.append('"RIN" = %s')
            params.append(query_params["RIN"])

        if "GraduationDate" in query_params:
            conditions.append('"GraduationDate" = %s')
            params.append(query_params["GraduationDate"])

        if not conditions:
            return (
                jsonify(good=False, error="At least one query parameter is required"),
                400,
            )

        connection = get_db_connection()
        cursor = connection.cursor()

        query_string = f"""
            SELECT *
            FROM Students
            WHERE {" AND ".join(conditions)}
        """

        cursor.execute(query_string, tuple(params))
        data = cursor.fetchall()

        column_names = [desc[0] for desc in cursor.description]
        dictionary = [
            dict(zip(column_names, row))
            for row in data
        ]

        cursor.close()
        connection.close()

        if not dictionary:
            return jsonify(good=False, error="No matching students found"), 404

        return jsonify(good=True, data=dictionary), 200 

    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500