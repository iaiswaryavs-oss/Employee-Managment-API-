from flask import Flask
from flask_jwt_extended import JWTManager
from config import Config

# Authentication
from auth.login import login

# Employee APIs
from employee.get_all import get_all_employees
from employee.get_by_id import get_employee_by_id
from employee.create import create_employee
from employee.update import update_employee
from employee.patch import patch_employee
from employee.delete import delete_employee

# User APIs
from user.get_all import get_all_users
from user.create import create_user
from user.update import update_user
from user.patch import patch_user
from user.delete import delete_user
from user.get_by_id import get_user_by_id


app = Flask(__name__)

# JWT Configuration
app.config["JWT_SECRET_KEY"] = Config.JWT_SECRET_KEY

# Initialize JWT
jwt = JWTManager(app)


# ===============================
# Home Route
# ===============================

@app.route("/")
def home():
    return {
        "message": "Employee Management REST API is running successfully."
    }, 200


# ===============================
# Authentication Routes
# ===============================

app.add_url_rule(
    "/login",
    "login",
    login,
    methods=["POST"]
)


# ===============================
# Employee Routes
# ===============================

# Get all employees
app.add_url_rule(
    "/employees",
    "get_all_employees",
    get_all_employees,
    methods=["GET"]
)

# Get employee by ID
app.add_url_rule(
    "/employees/<int:employee_id>",
    "get_employee_by_id",
    get_employee_by_id,
    methods=["GET"]
)

# Create employee
app.add_url_rule(
    "/employees",
    "create_employee",
    create_employee,
    methods=["POST"]
)

# Update employee
app.add_url_rule(
    "/employees/<int:employee_id>",
    "update_employee",
    update_employee,
    methods=["PUT"]
)

# Patch employee
app.add_url_rule(
    "/employees/<int:employee_id>",
    "patch_employee",
    patch_employee,
    methods=["PATCH"]
)

# Delete employee
app.add_url_rule(
    "/employees/<int:employee_id>",
    "delete_employee",
    delete_employee,
    methods=["DELETE"]
)


# ===============================
# User Routes
# ===============================

# Get all users
app.add_url_rule(
    "/users",
    "get_all_users",
    get_all_users,
    methods=["GET"]
)

#get by id
app.add_url_rule(
    "/users/<int:user_id>",
    "get_user_by_id",
    get_user_by_id,
    methods=["GET"]
)


# Create user
app.add_url_rule(
    "/users",
    "create_user",
    create_user,
    methods=["POST"]
)

# Update user
app.add_url_rule(
    "/users/<int:user_id>",
    "update_user",
    update_user,
    methods=["PUT"]
)

# update user
app.add_url_rule(
    "/users/<int:user_id>",
    "patch_user",
    patch_user,
    methods=["PATCH"]
)

# Delete user
app.add_url_rule(
    "/users/<int:user_id>",
    "delete_user",
    delete_user,
    methods=["DELETE"]
)


# ===============================
# Run Application
# ===============================

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)