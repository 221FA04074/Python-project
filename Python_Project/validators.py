import re
from datetime import datetime

def validate_name(name: str) -> bool:
    return bool(name) and all(x.isalpha() or x.isspace() for x in name)

def validate_email(email: str) -> bool:
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email) is not None

def validate_phone(phone: str) -> bool:
    pattern = r"^[6-9]\d{9}$"
    return re.match(pattern, phone) is not None

def validate_dob(dob: str) -> bool:
    try:
        datetime.strptime(dob, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def validate_cgpa(cgpa: str) -> bool:
    try:
        value = float(cgpa)
        return 0.0 <= value <= 10.0
    except ValueError:
        return False
