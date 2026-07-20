from flask import request
from db import get_db_connection

def patch_employee(employee_id):
    try:
        data = request.get_json()

        connection = get_db_connection()

        with connection.cursor() as cursor:

            if "employee_name" in data:
                cursor.execute(
                    "UPDATE employees SET employee_name=%s WHERE employee_id=%s",
                    (data["employee_name"], employee_id)
                )

            if "phone_number" in data:
                cursor.execute(
                    "UPDATE employees SET phone_number=%s WHERE employee_id=%s",
                    (data["phone_number"], employee_id)
                )

            if "email" in data:
                cursor.execute(
                    "UPDATE employees SET email=%s WHERE employee_id=%s",
                    (data["email"], employee_id)
                )

            if "salary" in data:
                cursor.execute(
                    "UPDATE employees SET salary=%s WHERE employee_id=%s",
                    (data["salary"], employee_id)
                )

            if "department_id" in data:
                cursor.execute(
                    "UPDATE employees SET department_id=%s WHERE employee_id=%s",
                    (data["department_id"], employee_id)
                )

        connection.commit()
        connection.close()

        return {"message": "Employee updated successfully"}, 200

    except Exception as e:
        return {"error": str(e)}, 500