# Week 6 — Project 2: File-Based Expense Tracker
**Author:** Chinedu Iroanyah **Date:** 2026-11-04

## Overview
This project is a File-Based Expense Tracker. It allows users to record expenses, categorize them, and save the data to a CSV file so it persists across sessions. It includes error handling to prevent the program from crashing due to invalid input or missing files.

## Files
- `main.py`: The main execution file and CLI menu.
- `expenses.csv`: The sample data file where expenses are stored.

## How to Run
Run the main file to start the tracker:
```bash
python main.py
```

## 🧠 What I Learned & Challenges
- File I/O: I learned how to read from and write to CSV files so data is not lost when the program closes.

- Exception Handling: I used try/except blocks to handle FileNotFoundError (if the CSV doesn't exist yet) and ValueError (if the user types a letter instead of a number for the amount).

**🎥 Demo Recording:** [https://www.loom.com/share/048b11fa21c648109829dbfbdfcea336](https://www.loom.com/share/048b11fa21c648109829dbfbdfcea336)
Live URL: N/A (CLI tool, not deployed)