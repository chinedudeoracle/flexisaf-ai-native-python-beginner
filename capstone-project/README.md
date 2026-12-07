# Final Capstone Project: Automated Report Card Generator

## 📌 Project Overview
This is a Command-Line Interface (CLI) application built in Python that automates the generation of student report cards. It reads student records and their raw test scores from CSV files, calculates their final weighted grades, assigns a letter grade, and exports a neatly formatted `.txt` report card for each student.

## 🛠️ Technologies Used
- **Python 3**
- **CSV Module** (for reading data)
- **OS Module** (for dynamic file path management)
- **Pytest** (for automated testing)

## 📂 Project Structure
```text
capstone-project/
├── data/
│   ├── students.csv     # Contains student names and courses
│   └── scores.csv       # Contains CA and Exam scores
├── src/
│   └── report_card/
│       ├── __init__.py
│       ├── calculator.py # Contains the grade calculation logic
│       └── main.py       # Orchestrates data loading and file writing
├── tests/
│   └── test_calculator.py # Unit tests for the grading logic
├── pyproject.toml
└── README.md
```

## 🚀 How to Run

1. Clone the repository and navigate to the capstone folder:
   ```bash
   cd capstone-project
   ```
2. Ensure you are in your virtual environment and have `pytest` installed.
3. Run the application:
   ```bash
   python -m src.report_card.main
   ```
4. Look in the folder to find the generated `<student_id>_report_card.txt` files!

## 🧪 How to Run Tests
To verify the grading logic works accurately, run:
```bash
pytest
```

## 🧠 What I Learned
- **Data Processing:** How to read multiple CSV files and match records using a shared unique ID (dictionary keys).
- **Separation of Concerns:** Splitting the mathematical logic (`calculator.py`) from the file I/O logic (`main.py`) makes the code highly testable.
- **Module Execution:** Running applications cleanly from the project root using `python -m`.

## 🎥 Demo
- **Title:** Final Capstone Project Demo
- **Recording:** [https://www.loom.com/share/9afc050a690242b4a9cdae68e5763c0f](https://www.loom.com/share/9afc050a690242b4a9cdae68e5763c0f)
```
