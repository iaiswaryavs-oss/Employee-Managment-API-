from flask import request, jsonify
from db import get_db_connection

def patch_user(user_id):
    data = request.get_json()

    if not data:
        return jsonify({"message": "No data provided"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    fields = []
    values = []

    if "username" in data:
        fields.append("username=%s")
        values.append(data["username"])

    if "password" in data:
        fields.append("password=%s")
        values.append(data["password"])

    if not fields:
        return jsonify({"message": "No valid fields to update"}), 400

    values.append(user_id)

    query = f"""
        UPDATE users
        SET {', '.join(fields)}
        WHERE user_id=%s
    """

    cursor.execute(query, tuple(values))
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({
        "message": "User updated successfully"
    }), 200
