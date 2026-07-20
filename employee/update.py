from flask import request
from db import get_db_connection

def update_employee(employee_id):
    try:
        data = request.get_json()

        connection = get_db_connection()

        with connection.cursor() as cursor:
            sql = """
            UPDATE employees
            SET
                employee_name=%s,
                phone_number=%s,
                email=%s,
                salary=%s,
                department_id=%s
            WHERE employee_id=%s
            """

            cursor.execute(sql, (
                data["employee_name"],
                data["phone_number"],
                data["email"],
                data["salary"],
                data["department_id"],
                employee_id
            ))

        connection.commit()
        connection.close()

        return {"message": "Employee updated successfully"}, 200

    except Exception as e:
        return {"error": str(e)}, 500