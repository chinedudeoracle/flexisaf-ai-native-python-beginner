# Week 11 — Bug Log

## Bug 1: Cursor Typo (`cusor` instead of `cursor`)
*   **The Issue:** In `database.py`, typing `connection.cusor()` caused the program to crash when trying to fetch data.
*   **The Error:** `AttributeError: 'sqlite3.Connection' object has no attribute 'cusor'`
*   **The Fix:** I corrected the spelling to `connection.cursor()`. 
*   **Evidence:** Before the fix, the terminal threw the AttributeError traceback. After the fix, the `get_all_students()` function successfully printed the student list.

## Bug 2: SQL UPDATE Syntax Error
*   **The Issue:** In `database.py`, the `UPDATE` query had a trailing comma (`SET email = ?, WHERE id = ?`).
*   **The Error:** `sqlite3.OperationalError: near ",": syntax error`
*   **The Fix:** I removed the comma after the first placeholder so it read `SET email = ? WHERE id = ?`.
*   **Evidence:** Before the fix, updating an email crashed the program. After the fix, the database successfully updated the specific student's email.