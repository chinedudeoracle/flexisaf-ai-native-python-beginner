"""
Final Capstone Project — Automated Report Card Generator
FlexiSAF AI-Native Python Internship (Beginner Stage)

This script serves as the main orchestrator for the report card generator.
It reads student records and test scores from CSV files, matches them by 
student ID, calculates final grades using the calculator module, and exports 
formatted text files for each student's report card.

Author: Chinedu Iroanyah
Date: 2026-12-07
"""
import csv
import os
from . import calculator


# Get the absolute path of the directory where main.py is located
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

def load_data():
    """Reads students and scores from the CSV files.

    Returns:
        list: A list containing two dictionaries. The first contains student details,
              and the second contains their scores, both keyed by student_id.
    """
    
    # Go up two folders and into the data folder
    students_path = os.path.join(CURRENT_DIR, "..", "..", "data", "students.csv")
    scores_path = os.path.join(CURRENT_DIR, "..", "..", "data", "scores.csv")

    students = {}
    scores = {}

    with open(students_path, "r", encoding="UTF-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students[row["student_id"]] = row

    with open(scores_path, "r", encoding="UTF-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            scores[row["student_id"]] = row

    students_data = [students, scores]

    return students_data

def generate_report_cards():
    """Matches student data with scores, calculates grades, and writes report cards.

    Iterates through the loaded student data, calculates the final grade using
    the calculator module, and exports a formatted text file for each student.
    """

    students_data = load_data()

    for student_id, details in students_data[0].items():

        ca_score = int(students_data[1][student_id]['ca_score'])
        exam_score = int(students_data[1][student_id]['exam_score'])

        final_grade = calculator.calculate_grade(ca_score, exam_score)

        report_card = f"""
========================================
STUDENT REPORT CARD
========================================

Name: {details['first_name']} {details['last_name']}
ID: {student_id}
Course: {details['course']}

----------------------------------------

CA Score: {ca_score}
Exam Score: {exam_score}
Final Grade: {final_grade}

========================================
"""

        with open(os.path.join(CURRENT_DIR, f"{student_id}_report_card.txt"), "w") as file:
            file.write(report_card)

if __name__ == "__main__":
    generate_report_cards()
    print("Report cards generated successfully!")
