from db import get_db_connection

def get_all_employees():
    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM employees")
            employees = cursor.fetchall()

        connection.close()

        return employees, 200

    except Exception as e:
        return {"error": str(e)}, 500