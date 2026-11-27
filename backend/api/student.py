from flask import Blueprint, jsonify, request, current_app
from api.config import get_db_connection

student_bp = Blueprint("student", __name__)

@student_bp.route("/api/student", methods=["GET"])
def get_student():
    try:
        query_params = request.args
        conditions = []
        params = []

        if "RIN" in query_params:
            conditions.append('"RIN" = %s')
            params.append(query_params["RIN"])

        if "GraduationSemester" in query_params:
            conditions.append('"GraduationSemester" = %s')
            params.append(query_params["GraduationSemester"])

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

@student_bp.route("/api/student", methods=["POST"])
def create_student():
    try:
        data = request.get_json()
        rin = data.get("RIN")
        student_name = data.get("StudentName")
        DegreeType = data.get("DegreeType", "Traditional")
        Email = data.get("Email")
        TotalCredits = data.get("TotalCredits", 0)
        FullTime = True
        if TotalCredits < 12:
            FullTime = False
        FocusTrack = data.get("FocusTrack")
        GraduationSemester = data.get("GraduationSemester")

        if rin is None or not student_name or not Email or not FocusTrack or not GraduationSemester:
            return jsonify(good=False, error="RIN, StudentName, Email, FocusTrack, and GraduationSemester are required"), 400

        if DegreeType not in ["Coterminal", "Accelerated", "Traditional"]:
            return jsonify(
                good=False,
                error="Invalid DegreeType"
            ), 400
        
        if not isinstance(FullTime, bool):
            return jsonify(
                good=False,
                error="FullTime must be a boolean"
            ), 400
        if (
            not isinstance(TotalCredits, int)
            or isinstance(TotalCredits, bool)
            or TotalCredits < 0
        ):
            return jsonify(
                good=False,
                error="TotalCredits must be a non-negative integer"
            ), 400
        
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO Students (RIN, StudentName, DegreeType, FullTime, Email, TotalCredits, FocusTrack, GraduationSemester) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
            (rin, student_name, DegreeType, FullTime, Email, TotalCredits, FocusTrack, GraduationSemester)
        )

        
        connection.commit()

        cursor.close()
        connection.close()

        return jsonify(good=True, message="Student created successfully"), 201 

    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500
    
@student_bp.route("/api/student", methods=["PUT"])
def update_student():
    try:
        data = request.get_json()
        rin = data.get("RIN")
        student_name = data.get("StudentName")
        DegreeType = data.get("DegreeType")
        FullTime = data.get("FullTime")
        Email = data.get("Email")
        TotalCredits = data.get("TotalCredits")
        FocusTrack = data.get("FocusTrack")
        GraduationSemester = data.get("GraduationSemester")

        if not rin:
            return jsonify(good=False, error="RIN is required"), 400

        connection = get_db_connection()
        cursor = connection.cursor()

        update_fields = []
        params = []

        if student_name is not None:
            update_fields.append('"StudentName" = %s')
            params.append(student_name)
        if DegreeType is not None:
            update_fields.append('"DegreeType" = %s')
            params.append(DegreeType)
        if Email is not None:
            update_fields.append('"Email" = %s')
            params.append(Email)
        if TotalCredits is not None:
            update_fields.append('"TotalCredits" = %s')
            if TotalCredits < 12:
                update_fields.append('"FullTime" = FALSE')
            else:
                update_fields.append('"FullTime" = TRUE')
            params.append(TotalCredits)
        if FocusTrack is not None:
            update_fields.append('"FocusTrack" = %s')
            params.append(FocusTrack)
        if GraduationSemester is not None:
            update_fields.append('"GraduationSemester" = %s')
            params.append(GraduationSemester)
        if not update_fields:
            return jsonify(good=False, error="At least one field to update is required"), 400

        params.append(rin)

        query_string = f"""
            UPDATE Students
            SET {", ".join(update_fields)}
            WHERE "RIN" = %s
        """

        cursor.execute(query_string, tuple(params))
        if cursor.rowcount == 0:
            cursor.close()
            connection.close()
            return jsonify(good=False, error="Student not found"), 404
        connection.commit()

        cursor.close()
        connection.close()

        return jsonify(good=True, message="Student updated successfully"), 200 

    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500


@student_bp.route("/api/student", methods=["DELETE"])
def delete_student():
    try:
        query_params = request.args
        conditions = []
        params = []

        if "RIN" in query_params:
            conditions.append('"RIN" = %s')
            params.append(query_params["RIN"])

        if "GraduationSemester" in query_params:
            conditions.append('"GraduationSemester" = %s')
            params.append(query_params["GraduationSemester"])

        if not conditions:
            return (
                jsonify(good=False, error="At least one query parameter is required"),
                400,
            )

        connection = get_db_connection()
        cursor = connection.cursor()

        query_string = f"""
            DELETE FROM Students
            WHERE {" AND ".join(conditions)}
        """

        cursor.execute(query_string, tuple(params))
        if cursor.rowcount == 0:
            cursor.close()
            connection.close()
            return jsonify(good=False, error="No matching students found"), 404
        connection.commit()

        cursor.close()
        connection.close()

        return jsonify(good=True, message="Student(s) deleted successfully"), 200 

    except Exception as e:
        current_app.logger.info("%s", e)
        return jsonify(good=False, error="internal server error"), 500