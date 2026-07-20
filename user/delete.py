from db import get_db_connection

def delete_user(user_id):
    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            sql = "DELETE FROM users WHERE user_id=%s"
            cursor.execute(sql, (user_id,))

        connection.commit()
        connection.close()

        return {
            "message": "User deleted successfully"
        }, 200

    except Exception as e:
        return {
            "error": str(e)
        }, 500