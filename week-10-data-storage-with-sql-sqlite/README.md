# Week 10 — Data Storage with SQL & SQLite

## 📌 Project Overview
This is a Command-Line Interface (CLI) application built in Python that manages a Student Registry using a local SQLite database. It allows users to perform full CRUD operations (Create, Read, Update, Delete) on student records, demonstrating how to connect Python to a relational database and persist data across sessions.

## 🛠️ Technologies Used
- Python 3
- SQLite3 (Built-in Python library for database management)
- SQL (For defining the schema and querying data)

## 🚀 How to Run
1. Clone the repository and navigate to this folder:
```bash
cd week-10-data-storage-with-sql-sqlite
```
2. Create and activate a virtual environment (optional but recommended).

3. There are no external dependencies to install! SQLite is built into Python.

4. Run the program:

```bash
python main.py
```
## 📂 File Structure
- main.py: The presentation layer. Handles the CLI menu, user input, and displays results.

- database.py: The data access layer. Handles all SQLite connections, SQL queries, and CRUD functions.

- schema.sql: The database schema file. Contains the SQL command to generate the students table.

## 🧠 What I Learned & Challenges
- Database Architecture: I learned how to separate my data access logic (database.py) from my presentation logic (main.py), which made the code much easier to test and maintain.

- Safe CRUD Operations: I learned how to use parameterized queries (?) to safely insert user input into the database and prevent SQL injection attacks.

- Schema Management: I learned how to read an external schema.sql file using Python's os and open() functions, making the database setup reproducible.

- Handling Commits: I learned that unlike writing to a text file, database changes (INSERT, UPDATE, DELETE) are not saved until you call connection.commit().

## 🎥 Demo
- **Title:** Week 10 SQL and SQLite Student Registry
- **Recording:** [https://www.loom.com/share/83bcec03f5bc45a0b46ce43d5008a115](https://www.loom.com/share/83bcec03f5bc45a0b46ce43d5008a115)
- **Live URL:** N/A (script, not deployed)

## 📸 Sample Output
```text
Connected to students database
Table created successfully
Welcome to FlexiSAF student registry
1. Add Student
2. View Students
3. Update Email
4. Delete Student
5. Exit.1
Please provide first name of the student: Chinedu
Please provide last name of the student: Iroanyah
Please provide email of the student: chinedu@example.com
Please provide the name of the student's course: Python
Added student with ID: 1
1. Add Student
2. View Students
3. Update Email
4. Delete Student
5. Exit.2

All students:
ID | Full Name | Email | Course
1. | Chinedu Iroanyah | chinedu@example.com | Python
1. Add Student
2. View Students
3. Update Email
4. Delete Student
5. Exit.3
Please provide the ID of the student who's email you want to update: 1
Please provide a new email for the student: chinedu.new@example.com
1. Add Student
2. View Students
3. Update Email
4. Delete Student
5. Exit.2

All students:
ID | Full Name | Email | Course
1. | Chinedu Iroanyah | chinedu.new@example.com | Python
1. Add Student
2. View Students
3. Update Email
4. Delete Student
5. Exit.5
Thanks for using FlexiSAF student registry
```