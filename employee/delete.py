from db import get_db_connection

def delete_employee(employee_id):
    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            sql = "DELETE FROM employees WHERE employee_id=%s"
            cursor.execute(sql, (employee_id,))

        connection.commit()
        connection.close()

        return {"message": "Employee deleted successfully"}, 200

    except Exception as e:
        return {"error": str(e)}, 500