import mysql.connector as sql
from mysql.connector import Error

# ---------------------------------------------------------------------------
# Function: connect_database()
# Purpose: connectto MySQL and create database and table  if not exists
# ---------------------------------------------------------------------------
def connect_database():
    try:
        con = sql.connect(host="localhost", user="root", password=input())
        cur = con.cursor()
        cur.execute("CREATE DATABASE IF NOT EXISTS student_db")
        cur.execute("USE student_db")
        cur.execute("""
            CREATE TABLE IF NOT EXISTS students (
                roll_no INT PRIMARY KEY,
                name VARCHAR(50),
                age INT,
                grade VARCHAR(10),
                marks FLOAT
            )
        """)
        con.commit()
        return con, cur
    except Error as e:
        print('Error while connecting to MySQL:', e)
        return None, None
    
    
# -----------------------------------------------------------------------------
# Function: add_student()
# Purpose: Add new student record 
# -----------------------------------------------------------------------------
def add_student(cur, con):
    try:
        roll_no = int(input('Enter Roll Number: ')) 
        name =  input("Enter Name: ")
        age = int(input("Enter Age: "))
        grade = input("Enter Grade: ")
        marks = float(input("Enter Marks: "))
        query = "INSERT INTO students (roll_no, name, age, grade, marks) VALUES (%s, %s, %s, %s, %s)"
        cur.execute(query, (roll_no, name, age, grade, marks))
        con.commit()
        print("Student record added successfully. ")
    except ValueError:
        print("Invalid input. please enter correct data types. ")
    except sql.IntegrityError:
        print("A student with this Roll Number already exists. ")
    except Error as e:
        print("Error while inserting record: ", e)
        
        
# --------------------------------------------------------------------------------
# Function: view_students()
# Purpose: Display all student records
# --------------------------------------------------------------------------------
def view_students(cur):
    try:
        cur.execute("SELECT * FROM students")
        records = cur.fetchall()
        if records:
            print("\n--- ALL Students Records ---")
            print("{:<10} {:<20} {:<5} {:<10} {:<10}".format("Roll No", "Name", "Age", "Grade", "Marks"))
            for row in records:
                print("{:<10} {:<20} {:<5} {:<10} {:<10}".format(row[0], row[1], row[2], row[3], row[4]))
        else:
            print('no students records found.')
    except Error as e:
        print("Error while fetching records:", e)
        
        
# --------------------------------------------------------------------------------
# Function: search_students()
# Purpose: Search student by Roll Number
# --------------------------------------------------------------------------------
def search_student(cur):
    try:
        roll_no = int(input("Enter Roll Number to Search"))
        cur.execute("SELECT * FROM students WHERE roll_no = %s", (roll_no,))
        record = cur.fetchone()
        if record:
            print("\nStudent Found:")
            print(f"Roll No: {record[0]}")
            print(f"Name: {record[1]}")
            print(f"Age: {record[2]}")
            print(f"Grade: {record[3]}")
            print(f"Marks: {record[4]}")
        else:
            print("No student found with that Roll Number")
    except ValueError:
        print("Invalid Roll Number. ")
    except Error as e:
        print("Error while searching record:", e)
        
    
# --------------------------------------------------------------------------------
# Function: update_function()
# Purpose: Update details of an existing student
# --------------------------------------------------------------------------------     
def update_student(cur, con):
    try:
        roll_no = int(input("Enter Roll Number to update"))
        cur.execute("SELECT * FROM students WHERE roll_no = %s", (roll_no,))
        record = cur.fetchone()
        if record:
            print("Enter new details (leave blank to keep unchanged):")
            new_name = input(f"Name [{record[1]}]: ") or record[1]
            new_age = input(f"Age [{record[2]}]: ") or record[2]
            new_grade = input(f"Grade [{record[3]}]: ") or record[3]
            new_marks = input(f"Marks [{record[4]}]: ") or record[4]
            query = "UPDATE students SET name=%s, age=%s, grade=%s, marks=%s WHERE roll_no=%s"
            cur.execute(query, (new_name, new_age, new_grade, new_marks, roll_no))
            con.commit()
            print("Student record updated successfully.")
        else:
            print("Student not found.")
    except ValueError:
        print("Invalid input. ")
    except Error as e:
        print("Student not found.")
        

# --------------------------------------------------------------------------------
# Function: delete_student()
# Purpose: Delete a student record by Roll Number
# --------------------------------------------------------------------------------    
def delete_student(cur, con):
    try:
        roll_no = int(input("Enter Roll Number to delete: "))
        cur.execute("SELECT * FROM students WHERE roll_no = %s", (roll_no,))
        record = cur.fetchone()
        if record:
            confirm = input("are you sure you want to delete this record? (y/n): ").lower()
            if confirm == "y":
                cur.execute("DELETE * FROM students WHERE roll_no = %s", (roll_no,))
                con.commit()
                print("Student record deleted successfully.")
            else:
                print('deletion cancelled')
        else:
            print("Student not found.")
    except ValueError:
        print("Invalid Roll No. ")
    except Error as e:
        print("Error while deleting record:",e)
            
            
# --------------------------------------------------------------------------------
# Function: main_menu()
# Purpose: Display the main menu and handle user choices
# --------------------------------------------------------------------------------    
def main_menu():
    con, cur = connect_database()
    if not con or not cur :
        print("Database connection failed. Exiting program.")
        return
    
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Exit")
        
        choice = input("Enter your choicre (1-6): ")
        
        if choice == "1":
            add_student(cur, con)
        elif choice == "2":
            view_students(cur)
        elif choice == "3":
            search_student(cur)
        elif choice == "4":
            update_student(cur, con)
        elif choice == "5":
            delete_student(cur, con)
        elif choice == "6":
            print("Exiting program. Thank you.")
            break
        else:
            print("invalid choice. please select a valid option.")
            
    #close connection on exit
    cur.close()
    con.close()

    
# --------------------------------------------------------------------------------
# Program Exection starts Here
# --------------------------------------------------------------------------------  
if __name__ == "__main__":
    main_menu()
    
        
        
           
        
        
        
        
        
        
        
        
        
        
               
    