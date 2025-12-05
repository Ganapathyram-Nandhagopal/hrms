import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'horilla.settings')
django.setup()

from django.contrib.auth import get_user_model
from employee.models import Employee, EmployeeWorkInformation
from base.models import Company, Department, JobPosition

User = get_user_model()

def create_admin_employee():
    username = 'admin'
    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        print(f"User '{username}' does not exist. Please run create_superuser.py first.")
        return

    # Check if employee already exists
    if hasattr(user, 'employee_get'):
        print(f"Employee profile already exists for user '{username}'.")
        return

    # Create Company
    company = Company.objects.filter(company="My Company").first()
    if not company:
        company = Company(
            company="My Company",
            address="123 Main St",
            country="United States",
            state="California",
            city="San Francisco",
            zip="94105",
            hq=True
        )
        company.save()
        print(f"Created Company: {company}")

    # Create Department
    department = Department.objects.filter(department="Administration").first()
    if not department:
        department = Department(department="Administration")
        department.save()
        department.company_id.add(company)
        print(f"Created Department: {department}")

    # Create Job Position
    job_position = JobPosition.objects.filter(job_position="Administrator").first()
    if not job_position:
        job_position = JobPosition(
            job_position="Administrator",
            department_id=department
        )
        job_position.save()
        job_position.company_id.add(company)
        print(f"Created Job Position: {job_position}")

    # Create Employee
    employee = Employee.objects.filter(email=user.email).first()
    if not employee:
        employee = Employee(
            email=user.email,
            employee_first_name="Admin",
            employee_last_name="User",
            phone="1234567890",
            gender="male",
            dob=date(1990, 1, 1),
            address="123 Admin Way",
            country="United States",
            state="California",
            city="San Francisco",
            zip="94105",
            employee_user_id=user
        )
        employee.save()
        print(f"Created Employee: {employee}")
    else:
        if not employee.employee_user_id:
            employee.employee_user_id = user
            employee.save()
            print(f"Linked existing Employee: {employee} to User: {user}")

    # Create Work Information
    work_info = EmployeeWorkInformation.objects.filter(employee_id=employee).first()
    if not work_info:
        work_info = EmployeeWorkInformation(
            employee_id=employee,
            department_id=department,
            job_position_id=job_position,
            date_joining=date.today(),
            email=user.email,
            mobile="1234567890"
        )
        work_info.save()
        # Company is a foreign key, not M2M in EmployeeWorkInformation
        work_info.company_id = company
        work_info.save()
        print(f"Created Work Information for: {employee}")

    print("Admin employee setup complete.")

if __name__ == "__main__":
    create_admin_employee()
