from flask import Blueprint

attendance_bp = Blueprint("attendance", __name__)

@attendance_bp.route("/")
def attendance_home():
    return "Attendance module coming soon"