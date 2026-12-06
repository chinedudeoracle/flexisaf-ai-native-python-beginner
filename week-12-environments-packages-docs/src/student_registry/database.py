import sqlite3
import os
from sqlite3 import Error


def establish_database_connection():
    """Establish a connection to the SQLite students database.

    Determines the absolute path of the database file relative to this 
    module to ensure it works regardless of the working directory.

    Returns:
        sqlite3.Connection: The connection object to the database, 
        or None if the connection fails.
    """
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
    """Create the students table if it does not already exist.

    Reads the schema.sql file and executes its contents to initialize 
    the database structure.

    Args:
        connection (sqlite3.Connection): The active database connection.
        
    Raises:
        FileNotFoundError: Prints an error message if schema.sql is missing.
    """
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
    """Insert a new student record into the database.

    Args:
        connection (sqlite3.Connection): The active database connection.
        student_details (tuple): A tuple containing (first_name, last_name, email, course).

    Returns:
        int: The ID of the newly inserted student (lastrowid).
    """
    add_student_query = '''INSERT INTO students (first_name, last_name, email, course) 
            VALUES (?, ?, ?, ?)'''
    cursor = connection.cursor()
    cursor.execute(add_student_query, student_details)
    connection.commit()
    return cursor.lastrowid

def get_all_students(connection):
    """Fetch and display all student records from the database.

    Retrieves all rows and prints them in a formatted table. If the 
    database is empty, it prints a friendly message instead.

    Args:
        connection (sqlite3.Connection): The active database connection.
    """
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
    """Update the email address of a specific student.

    Args:
        connection (sqlite3.Connection): The active database connection.
        email_update_details (tuple): A tuple containing (new_email, student_id).
    """
    email_update_query = '''UPDATE students
            SET email = ? 
            WHERE id = ?'''
    cursor = connection.cursor()
    cursor.execute(email_update_query, email_update_details)
    connection.commit()

def delete_student(connection, student_id):
    """Delete a student record from the database by their ID.

    Args:
        connection (sqlite3.Connection): The active database connection.
        student_id (int): The unique ID of the student to delete.
    """
    delete_student_query = 'DELETE FROM students WHERE id = ?'
    cursor = connection.cursor()
    cursor.execute(delete_student_query, (student_id,))
    connection.commit()
