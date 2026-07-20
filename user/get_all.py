from db import get_db_connection

def get_all_users():
    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM users")
            users = cursor.fetchall()

        connection.close()

        return users, 200

    except Exception as e:
        return {"error": str(e)}, 500