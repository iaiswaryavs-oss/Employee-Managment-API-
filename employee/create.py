from flask import request
from db import get_db_connection
import pymysql # or mysql.connector, depending on what your get_db_connection() returns

def create_employee():
    connection = None
    try:
        data = request.get_json()
        connection = get_db_connection()

        with connection.cursor() as cursor:
            sql = """
            INSERT INTO employees
            (employee_name, phone_number, email, salary, department_id)
            VALUES (%s, %s, %s, %s, %s)
            """

            cursor.execute(sql, (
                data["employee_name"],
                data["phone_number"],
                data["email"],
                data["salary"],
                data["department_id"]
            ))

        connection.commit()
        return {"message": "Employee created successfully"}, 201

    except Exception as e:
        # Check if the error object contains the MySQL duplicate entry error code 1062
        if hasattr(e, 'args') and len(e.args) > 0 and e.args[0] == 1062:
            return {"error": f"The email '{data.get('email')}' is already registered."}, 400
        
        # Alternative check if your driver passes the error as a string message
        if "Duplicate entry" in str(e):
            return {"error": f"The email '{data.get('email')}' is already registered."}, 400

        # Catch-all for other unexpected server/database issues
        return {"error": str(e)}, 500

    finally:
        # Ensures the database connection closes safely even if an exception occurs
        if connection:
            connection.close()