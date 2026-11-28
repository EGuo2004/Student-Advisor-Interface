import io
from flask import Blueprint, jsonify, request, current_app, send_file
from api.config import get_db_connection

planofstudy_bp = Blueprint("planofstudy", __name__)
connection = get_db_connection()

@planofstudy_bp.route("/planofstudy", methods=["GET"])
def get_plan_of_study():
    connection = None
    try:
        rin = request.args.get("RIN")
        if not rin:
            return jsonify(good=False, error="RIN is required"), 400

        download = request.args.get("download", "false").lower() == "true"

        connection = get_db_connection()
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT RIN, file_name, file_data FROM PlanOfStudy WHERE RIN = %s",
                (rin,)
            )
            row = cursor.fetchone()

        if row is None:
            return jsonify(good=False, error="Plan of study not found"), 404

        row_rin, file_name, file_data = row

        if download:
            return send_file(
                io.BytesIO(bytes(file_data)),
                mimetype="application/pdf",
                as_attachment=True,
                download_name=file_name,
            )

        return jsonify(good=True, data=[{"rin": row_rin, "file_name": file_name}]), 200

    except Exception as e:
        current_app.logger.error("%s", e)
        return jsonify(good=False, error="internal server error"), 500

    finally:
        if connection is not None:
            connection.close()