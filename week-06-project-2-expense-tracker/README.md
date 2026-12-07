# Week 6 — Project 2: File-Based Expense Tracker

## 📌 Project Overview
This is a Python CLI application that tracks expenses, categorizes them, and saves the data to a CSV file so it persists across sessions. It includes error handling for missing files or invalid user input.

## 🛠️ Technologies Used
- Python 3
- CSV module (for data persistence)
- Exception Handling (`try/except`)

## 🚀 How to Run
1. Navigate to this folder:
   ```bash
   cd week-06-project-2-expense-tracker
   ```
2. Run the program:

```bash
python main.py
```

## 🧠 What I Learned & Challenges
- File I/O: I learned how to read and write to CSV files so the user doesn't lose their data when they close the program.

- Error Handling: I used try/except blocks to ensure the program doesn't crash if the CSV file doesn't exist yet, or if the user types a letter instead of a number for the expense amount.