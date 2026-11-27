from flask import Blueprint, jsonify, request, current_app
from api.config import get_db_connection

requirements_bp = Blueprint("requirements", __name__)


@requirements_bp.route("/requirements", methods=["GET"])
def get_requirements():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM requirements")
        requirements = cursor.fetchall()
        cursor.close()
        return jsonify(requirements), 200
    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify({"error": "An error occurred while fetching requirements."}), 500


@requirements_bp.route("/requirements", methods=["DELETE"])
def delete_requirements():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute("DELETE FROM requirements")
        connection.commit()
        cursor.close()
        return jsonify({"message": "All requirements deleted successfully."}), 200
    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify({"error": "An error occurred while deleting requirements."}), 500

