from crudOperations import add_Employee,view_Employee,update_Employee,del_Employee
print("1. Add employee")
print("2. View employee")
print("3. Update employee")
print("4. Delete employee")
print("5. Exit")
option=int(input("choose one option from the above list"))
if option==1:
    emp_name=input("Enter ename").strip()
    emp_id=int(input("enter empid"))
    emp_sal=float(input("enter emp salary"))
    add_Employee(emp_name,emp_id,emp_sal)
elif option==2:
    view_Employee()
elif option==3:
    emp_name=input("enter name")
    emp_id=int(input("enter empid"))
    update_Employee(emp_name,emp_id)
elif option==4:
    emp_name=input("enter emp name")
    del_Employee(emp_name)
elif option==5:
    exit
else:
    print("Invalid option")
