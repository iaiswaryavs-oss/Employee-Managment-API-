from flask import request
from db import get_db_connection

def update_user(user_id):
    try:
        data = request.get_json()

        connection = get_db_connection()

        with connection.cursor() as cursor:
            sql = """
            UPDATE users
            SET
                username=%s,
                password=%s
            WHERE user_id=%s
            """

            cursor.execute(sql, (
                data["username"],
                data["password"],
                user_id
            ))

        connection.commit()
        connection.close()

        return {
            "message": "User updated successfully"
        }, 200

    except Exception as e:
        return {
            "error": str(e)
        }, 500