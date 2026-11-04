from flask import Blueprint, jsonify, request, current_app
from api.config import get_db_connection

planofstudy_bp = Blueprint("planofstudy", __name__)
connection = get_db_connection()

@planofstudy_bp.route("/planofstudy", methods=["GET"])
def get_plan_of_study():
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