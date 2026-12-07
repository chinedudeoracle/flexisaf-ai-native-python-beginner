from src.report_card import calculator


def test_calculate_grade_a():
    """Test that a high score correctly returns an A grade."""
    assert calculator.calculate_grade(80, 70) == "A"

def test_calculate_grade_c():
    """Test that an average score correctly returns a C grade."""
    assert calculator.calculate_grade(25, 65) == "C"

def test_calculate_grade_f():
    """Test that a low score correctly returns an F grade."""
    assert calculator.calculate_grade(10, 30) == "F"