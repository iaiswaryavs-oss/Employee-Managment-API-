from flask import request
from db import get_db_connection

def create_user():
    try:
        data = request.get_json()

        connection = get_db_connection()

        with connection.cursor() as cursor:
            sql = """
            INSERT INTO users
            (username, password)
            VALUES (%s, %s)
            """

            cursor.execute(sql, (
                data["username"],
                data["password"]
            ))

        connection.commit()
        connection.close()

        return {
            "message": "User created successfully"
        }, 201

    except Exception as e:
        return {
            "error": str(e)
        }, 500