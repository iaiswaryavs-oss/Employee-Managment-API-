from db import get_db_connection

def get_employee_by_id(employee_id):
    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            sql = "SELECT * FROM employees WHERE employee_id = %s"
            cursor.execute(sql, (employee_id,))
            employee = cursor.fetchone()

        connection.close()

        if employee:
            return employee, 200
        else:
            return {"message": "Employee not found"}, 404

    except Exception as e:
        return {"error": str(e)}, 500