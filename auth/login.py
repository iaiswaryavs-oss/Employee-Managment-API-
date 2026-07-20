from flask import request, jsonify
from flask_jwt_extended import create_access_token
from db import get_db_connection


def login():
    data = request.get_json()

    if not data:
        return jsonify({"message": "Request body is required"}), 400

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"message": "Username and password are required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=%s AND password=%s",
        (username, password)
    )

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user is None:
        return jsonify({"message": "Invalid username or password"}), 401

    access_token = create_access_token(identity=str(user["user_id"]))

    return jsonify({
        "message": "Login successful",
        "token": access_token
    }), 200

