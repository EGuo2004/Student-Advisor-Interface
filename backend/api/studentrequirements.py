from flask import Blueprint, jsonify, request, current_app
from api.config import get_db_connection

studentrequirements_bp = Blueprint("studentrequirements", __name__)
connection = get_db_connection()

@studentrequirements_bp.route("/studentrequirements", methods=["GET"])
def get_student_requirements():
    try:
        rin = request.args.get("RIN")
        if not rin:
            return jsonify(good=False, error="RIN is required"), 400

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM PlanOfStudy WHERE RIN = %s",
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