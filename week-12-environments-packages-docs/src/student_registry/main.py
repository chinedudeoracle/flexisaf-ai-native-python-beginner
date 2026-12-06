"""
Week 10 — Data Storage with SQL & SQLite
FlexiSAF AI-Native Python Internship (Beginner Stage)

This script provides a Command-Line Interface (CLI) that allows the user to:
- Add new students to the SQLite database
- View all registered students
- Update a student's email address
- Delete a student record
- Safely close the database connection upon exit

Author: Chinedu Iroanyah
Date: 2026-12-05
"""
from . import database

connection = database.establish_database_connection()

if connection is None:
    print("Failed to connect to the database. Exiting.")
    exit() 

database.generate_students_table(connection)

# Display the initial welcome message to the user
print("Welcome to FlexiSAF student registry")

# Start the main application loop
while True:
    # Display the menu options
    choice = input("\n1. Add Student\n2. View Students\n3. Update Email\n4. Delete Student\n5. Exit.\n")

    # Add student
    if choice == "1":
        student_first_name = input("Please provide first name of the student: ")
        student_last_name = input("Please provide last name of the student: ")
        student_email = input("Please provide email of the student: ")
        student_course = input("Please provide the name of the student's course: ")
        student_details = (student_first_name, student_last_name, student_email, student_course)
        student_id = database.add_student(connection, student_details)
        print(f"Added student with ID: {student_id}")

    # View students
    elif choice == "2":
        print("\nAll students:")
        database.get_all_students(connection)

    # Update Email
    elif choice == "3":
        student_id = int(input("Please provide the ID of the student who's email you want to update: "))
        student_email = input("Please provide a new email for the student: ")
        email_update_details = (student_email, student_id)
        database.update_student_email(connection, email_update_details)

    # Dekete student
    elif choice == "4":
        student_id = int(input("Please provide the ID of the student you want to delete: "))
        database.delete_student(connection, student_id)

    # Exit
    elif choice == "5":
        print("Thanks for using FlexiSAF student registry")
        connection.close()
        break

    else:
        print("Invalid choice, please try again")

