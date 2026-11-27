from flask import Blueprint, jsonify, request, current_app
from api.config import get_db_connection

alerts_bp = Blueprint("alerts", __name__)


@alerts_bp.route("/alerts", methods=["GET"])
def get_alerts():
    try:
        rin = request.args.get("RIN")
        if not rin:
            return jsonify(good=False, error="RIN is required"), 400

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM Alerts WHERE RIN = %s",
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


@alerts_bp.route("/alerts", methods=["POST"])
def create_alert():
    try:
        data = request.get_json()
        rin = data.get("RIN")
        requirement_id = data.get("RequirementID")
        reason = data.get("Reason")

        if not rin or not requirement_id or not reason:
            return jsonify(good=False, error="RIN, RequirementID, and Reason are required"), 400

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO Alerts (RIN, RequirementID, Reason) VALUES (%s, %s, %s)",
            (rin, requirement_id, reason)
        )
        connection.commit()

        cursor.close()
        connection.close()
        return jsonify(good=True, message="Alert created successfully"), 201 
    
    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500

@alerts_bp.route("/alerts", methods=["PUT"])
def update_alert():
    try:
        data = request.get_json()
        rin = data.get("RIN")
        requirement_id = data.get("RequirementID")
        reason = data.get("Reason")
        alert_id = data.get("AlertID")

        if not rin or not requirement_id or not reason or not alert_id:
            return jsonify(good=False, error="RIN, RequirementID, Reason, and AlertID are required"), 400
    
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "UPDATE Alerts SET Reason = %s WHERE RIN = %s AND RequirementID = %s AND AlertID = %s",
            (reason, rin, requirement_id, alert_id)
        )
        if cursor.rowcount == 0:
            cursor.close()
            connection.close()
            return jsonify(good=False, error="Alert not found"), 404
       
        connection.commit()
        
        cursor.close()
        connection.close()
        return jsonify(good=True, message="Alert updated successfully"), 200 
    
    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500



@alerts_bp.route("/alerts", methods=["DELETE"])
def delete_alerts():
    try:
        rin = request.args.get("RIN")
        requirement_id = request.args.get("RequirementID")
        if not rin:
            return jsonify(good=False, error="RIN is required"), 400


        connection = get_db_connection()
        cursor = connection.cursor()
        if requirement_id:
            cursor.execute(
                "DELETE FROM Alerts WHERE RIN = %s AND RequirementID = %s",
                (rin, requirement_id)
            )
        else:
            cursor.execute(
                "DELETE FROM Alerts WHERE RIN = %s",
                (rin,)
            )
            
        if cursor.rowcount == 0:
            cursor.close()
            connection.close()
            return jsonify(good=False, error="Alert not found"), 404
        connection.commit()

        cursor.close()
        connection.close()
        return jsonify(good=True, message="Alerts deleted successfully"), 200 
    
    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500