import sqlite3
from src.student_registry import database


def test_database_creating_table():
    # 1. ARRANGE:
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()

    # 2. ACT:
    database.generate_students_table(connection)

    # 3. ASSERT:
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='students'")
    result = cursor.fetchone()
    
    assert result is not None

    connection.close()

def test_database_adding_student():
    # 1. ARRANGE:
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    database.generate_students_table(connection)
    student_details = ("Test", "User", "test@test.com", "Math")

    # 2. ACT:
    result = database.add_student(connection, student_details)

    # 3. ASSERT:
    assert result == 1

    connection.close()

def test_database_updating_student_email():
    # 1. ARRANGE:
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    database.generate_students_table(connection)
    student_details = ("Test", "User", "test@test.com", "Math")
    id1 = database.add_student(connection, student_details)
    email_update_details = ("user@test.com", id1)

    # 2. ACT:
    database.update_student_email(connection, email_update_details)

    # 3. ASSERT:
    cursor.execute("SELECT email FROM students WHERE id = 1")
    student_email = cursor.fetchone()
    assert "user@test.com" in student_email

    connection.close()


def test_database_deleting_student():
    # 1. ARRANGE:
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    database.generate_students_table(connection)
    student_details = ("Test", "User", "test@test.com", "Math")
    id1 = database.add_student(connection, student_details)

    # 2. ACT:
    database.delete_student(connection, id1)

    # 3. ASSERT:
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    assert students == []

    connection.close()