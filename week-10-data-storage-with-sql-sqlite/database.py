import sqlite3
import os
from sqlite3 import Error


def establish_database_connection():
    """Create database connection to students database"""
    connection = None

    # Get the absolute path of the directory where database.py is located
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Join that directory with the filename
    db_path = os.path.join(current_dir, "students.db")

    try:
        connection = sqlite3.connect(db_path)
        print("Connected to students database")
        return connection
    except Error as e:
        print(e)

def generate_students_table(connection):
    """Create a table for storing students record"""
    cursor = connection.cursor()

    # Get the absolute path of the directory where database.py is located
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Join that directory with the filename
    schema_path = os.path.join(current_dir, "schema.sql")

    try:
        with open(schema_path, "r", encoding="UTF-8") as file:
            create_table_query = file.read()

        cursor.execute(create_table_query)
        print("Table created successfully")
    except Error as e:
        print(e)
    except FileNotFoundError:
        print(f"Error: Could not find schema.sql at {schema_path}")

def add_student(connection, student_details):
    """Add a student to the students table"""
    add_student_query = '''INSERT INTO students (first_name, last_name, email, course) 
            VALUES (?, ?, ?, ?)'''
    cursor = connection.cursor()
    cursor.execute(add_student_query, student_details)
    connection.commit()
    return cursor.lastrowid

def get_all_students(connection):
    """Query all rows in the students table"""
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    if not records:
            print("No students found in the database.")
            return

    # Added fixed-width padding for a clean, aligned table look
    print(f"{'ID':<4} | {'Full Name':<25} | {'Email':<25} | {'Course':<15}")
    print("-" * 75) # Prints a divider line

    for record in records:
        # Fetch names and combine them
        full_name = f"{record[1]} {record[2]}"
        
        # Use :< to left-align the text within a specific number of spaces
        print(f"{str(record[0]):<4} | {full_name:<25} | {record[3]:<25} | {record[4]:<15}") 

def update_student_email(connection, email_update_details):
    """Update a student's email"""
    email_update_query = '''UPDATE students
            SET email = ? 
            WHERE id = ?'''
    cursor = connection.cursor()
    cursor.execute(email_update_query, email_update_details)
    connection.commit()

def delete_student(connection, student_id):
    """Delete a student by student id"""
    delete_student_query = 'DELETE FROM students WHERE id = ?'
    cursor = connection.cursor()
    cursor.execute(delete_student_query, (student_id,))
    connection.commit()

if __name__ == '__main__':
    # 1. Connect
    conn = establish_database_connection()
    
    if conn:
        # 2. Create Table
        generate_students_table(conn)
        
        # 3. Add a student (First Name, Last Name, Email, Course)
        student1 = ("Chinedu", "Iroanyah", "chinedu@example.com", "Python")
        student2 = ("Jane", "Doe", "jane@example.com", "Data Science")
        
        id1 = add_student(conn, student1)
        id2 = add_student(conn, student2)
        print(f"Added students with IDs: {id1}, {id2}")
        
        # 4. View them
        print("\nStudent List:")
        get_all_students(conn)
        
        # 5. Update Jane's email
        update_student_email(conn, ("jane.new@example.com", id2))
        
        # 6. Delete Chinedu
        delete_student(conn, id1)
        
        # 7. View the final list
        print("\nAfter update and delete:")
        get_all_students(conn)
        
        # 8. Close connection
        conn.close()