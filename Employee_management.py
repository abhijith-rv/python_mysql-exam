
from mysql import connector



class EmployeeManager:
    def __init__(self):
        try:
            self.connection = connector.connect(
            user="root",
            password="your_password",
            database="employee_db",
            host="localhost"
            )
            print("Connected successfully...")
        except Exception as e:
                print(e)

    def get_object(self, id=None):
            try:
                self.cursor = self.connection.cursor()
                query = "select * from employees where employee_id=%s"
                value = (id,)
                self.cursor.execute(query, value)
                record = self.cursor.fetchone()
                return record
            except Exception as e:
                print(e)


    def post(self, **kwargs):
            try:
                self.cursor = self.connection.cursor()
                query = """
                insert into employees
                (employee_id, name, age, department, salary)
                values (%s, %s, %s, %s, %s)
                """
                values = [v for v in kwargs.values()]
                self.cursor.execute(query, values)
                self.connection.commit()
                print("Employee inserted successfully...")
            except Exception as e:
                 print(e)


    def get(self):
            try:
                self.cursor = self.connection.cursor()
                query = "select * from employees"
                self.cursor.execute(query)
                record = self.cursor.fetchall()
                return record
            except Exception as e:
                print(e)


    def retrieve(self, id=None):
            try:
                record = self.get_object(id=id)
                if record == None:
                    print("No Employee found...")
                else:
                    print(record)
            except Exception as e:
                print(e)


    def delete(self, id=None):
            try:
                record = self.get_object(id=id)
                if record != None:
                    query = "delete from employees where employee_id=%s"
                    self.cursor.execute(query, (id,))
                    self.connection.commit()
                    print("Employee deleted successfully..")

                else:
                    print("No Employee found..")

            except Exception as e:
                print(e)


    def update_salary(self, id=None, salary=None):
            try:
                record = self.get_object(id=id)
                if record != None:
                    self.cursor = self.connection.cursor()
                    query = """
                    update employees
                    set salary=%s
                    wher employee_id=%s
                    """
                    value = (salary, id)
                    self.cursor.execute(query, value)
                    self.connection.commit()

                    print("Number of records updated:",
                          self.cursor.rowcount)
                else:
                    print("No Employee found..")
            except Exception as e:
                print(e)


    def high_salary(self):
            try:
                self.cursor = self.connection.cursor()
                query = "select * from employees where salary > %s"
                self.cursor.execute(query, (50000,))
                record = self.cursor.fetchall()
                for i in record:
                    print(i)
            except Exception as e:
                print(e)


    def department_count(self):
            try:
                self.cursor = self.connection.cursor()
                query = """
                select department, count(*)
                from employees
                group by department
                """
                self.cursor.execute(query)
                record = self.cursor.fetchall()
                for i in record:
                    print(i)
            except Exception as e:
                print(e)
            self.connection.close()

employee_instance = EmployeeManager()


while True:

        print("-- EMPLOYEE MANAGEMENT SYSTEM --")
        print("1. Insert Employee")
        print("2. Display All Employees")
        print("3. Search Employee")
        print("4. Update Employee Salary")
        print("5. Delete Employee")
        print("6. High Salary Employees")
        print("7. Department Count")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            employee_id = int(input("Enter Employee ID: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            department = input("Enter Department: ")
            salary = float(input("Enter Salary: "))

            employee_instance.post(
                employee_id=employee_id,
                name=name,
                age=age,
                department=department,
                salary=salary
            )

        elif choice == "2":

            records = employee_instance.get()

            if records:
                for i in records:
                    print(i)
            else:
                print("No employees found...")

        elif choice == "3":

            id = int(input("Enter Employee ID: "))
            employee_instance.retrieve(id=id)

        elif choice == "4":

            id = int(input("Enter Employee ID: "))
            salary = float(input("Enter New Salary: "))

            employee_instance.update_salary(
                id=id,
                salary=salary
            )

        elif choice == "5":

            id = int(input("Enter Employee ID: "))
            employee_instance.delete(id=id)

        elif choice == "6":

            employee_instance.high_salary()

        elif choice == "7":

            employee_instance.department_count()

        elif choice == "8":

            employee_instance.close()
            print("Thank you!")
            break

        else:
            print("Invalid choice...")
