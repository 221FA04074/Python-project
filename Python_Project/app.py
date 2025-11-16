from models import Applicant
from validators import (
    validate_name, validate_email, validate_phone,
    validate_dob, validate_cgpa
)
from storage import Storage
from utils import clear_screen, pause

DATA_FILE = "data/applicants.json"


def get_input(prompt, validate_fn=None, allow_empty=False):
    while True:
        value = input(prompt).strip()
        if allow_empty and value == "":
            return value
        if validate_fn is None:
            return value
        if validate_fn(value):
            return value
        else:
            print("❌ Invalid input. Please try again.\n")


def create_application(storage: Storage):
    clear_screen()
    print("========== CTS APPLICATION FORM ==========\n")

    name = get_input("Enter Full Name                 : ", validate_name)
    email = get_input("Enter Email ID                  : ", validate_email)
    phone = get_input("Enter Phone Number (10 digits)  : ", validate_phone)
    dob = get_input("Enter Date of Birth (YYYY-MM-DD): ", validate_dob)
    gender = get_input("Enter Gender (Male/Female/Other): ")
    qualification = get_input("Highest Qualification           : ")
    cgpa = get_input("CGPA (0.0 - 10.0)               : ", validate_cgpa)
    skills = get_input("Skills (comma separated)        : ")
    preferred_location = get_input("Preferred Work Location         : ")

    applicant = Applicant(
        name=name,
        email=email,
        phone=phone,
        dob=dob,
        gender=gender,
        qualification=qualification,
        cgpa=float(cgpa),
        skills=[s.strip() for s in skills.split(",")] if skills else [],
        preferred_location=preferred_location
    )

    storage.add_applicant(applicant)
    print("\n✅ Application submitted successfully!")
    pause()


def list_applications(storage: Storage):
    clear_screen()
    print("========== ALL APPLICATIONS ==========\n")
    applicants = storage.get_all_applicants()
    if not applicants:
        print("No applications found.")
    else:
        for idx, app in enumerate(applicants, start=1):
            print(f"{idx}. {app.name} | {app.email} | {app.phone} | CGPA: {app.cgpa}")
    print()
    pause()


def search_application(storage: Storage):
    clear_screen()
    print("====== SEARCH APPLICATION BY EMAIL ======\n")
    email = get_input("Enter Email ID to search: ", validate_email)
    applicant = storage.find_by_email(email)
    if applicant is None:
        print("\n❌ No application found with this email.")
    else:
        print("\n✅ Application Found:\n")
        print(applicant.pretty_print())
    pause()


def main_menu():
    storage = Storage(DATA_FILE)

    while True:
        clear_screen()
        print("=======================================")
        print("         CTS APPLICATION SYSTEM        ")
        print("=======================================")
        print("1. Fill New Application Form")
        print("2. View All Applications")
        print("3. Search Application by Email")
        print("4. Exit")
        print("=======================================")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            create_application(storage)
        elif choice == "2":
            list_applications(storage)
        elif choice == "3":
            search_application(storage)
        elif choice == "4":
            print("\nThank you for using the CTS Application System.")
            break
        else:
            print("\n❌ Invalid choice. Please select 1-4.")
            pause()


if __name__ == "__main__":
    main_menu()
