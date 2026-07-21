from flask import request
from db import get_db_connection
import psycopg2
from psycopg2 import errors

def create_employee():
    connection = None
    try:
        data = request.get_json()
        connection = get_db_connection()
        
        # FORCE POSTGRESQL TO AUTOMATICALLY COMMIT THE QUERY INSTANTLY
        connection.autocommit = True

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

        # (connection.commit() is no longer strictly required because autocommit handles it)
        return {"message": "Employee created successfully"}, 201

    except psycopg2.errors.UniqueViolation:
        return {"error": f"The email '{data.get('email')}' is already registered."}, 400

    except Exception as e:
        return {"error": str(e)}, 500

    finally:
        if connection:
            connection.close()