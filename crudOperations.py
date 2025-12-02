from dbconnection import db_connection
db_connect=db_connection()
cur=db_connect.cursor()
def add_Employee(n,i,s):
    print("emp added successfully")
    cur.execute("insert into employees001(emp_name,emp_id,emp_sal) values(%s,%s,%s)",(n,i,s))
    print(f"{n} employee is added successfully...")
def view_Employee():
    cur.execute("select * from employees001")
    data=cur.fetchall()
    print(data)
    print("data get sucessfully")
def update_Employee(name,id):
    cur.execute("update employees001 set emp_name=%s where emp_id=%s",(name,id))
    print("updated successfully")
def del_Employee(name):
    cur.execute("delete from employees001 where emp_name=%s",(name,))
    print("deleted successfully")
db_connect.commit()
db_connect.close()



                
