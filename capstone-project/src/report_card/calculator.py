def calculate_grade(ca_score, exam_score):
    """Calculates the final weighted grade and returns the letter grade.
    
    Args:
        ca_score (int): The student's Continuous Assessment score.
        exam_score (int): The student's Exam score.
        
    Returns:
        str: A letter grade from 'A' to 'F'.
    """
    CA_VALUE = 0.3
    EXAM_VALUE = 0.7

    total_score = (ca_score * CA_VALUE) + (exam_score * EXAM_VALUE)

    if total_score >= 70:
        return "A"
    elif total_score >= 60:
        return "B"
    elif total_score >= 50:
        return "C"
    elif total_score >= 40:
        return "D"
    else:
        return "F"
