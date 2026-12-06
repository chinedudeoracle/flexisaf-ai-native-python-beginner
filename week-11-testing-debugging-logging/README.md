markdown
# Week 11 — Testing, Debugging & Logging

## 📌 Project Overview
This project focuses on software quality and reliability. I took the Week 9 Public Data Explorer CLI application and wrote a comprehensive test suite using `pytest`. I also implemented basic logging to track user searches and documented two bugs I fixed from my Week 10 SQLite project.

## 🛠️ Technologies Used
- Python 3
- Pytest (for automated testing)
- Python `logging` module

## 📂 File Structure
- `main.py`: The CLI menu (from Week 9).
- `api_client.py`: The API logic (from Week 9), now updated with basic logging.
- `test_api.py`: The pytest file containing 8 automated tests.
- `BUG_LOG.md`: Documentation of two bugs I found and fixed in my Week 10 code.

## 🚀 How to Run the Tests
1. Install the dependencies (ensure `pytest` is installed):
```bash
pip install -r requirements.txt
```
2. Run the test suite:

```bash
pytest
```
## 🧠 What I Learned & Challenges
- Arrange-Act-Assert: I learned how to structure tests into three clear steps: setting up the data, running the function, and asserting the expected outcome.

- Normal vs. Edge Cases: I wrote tests for standard behavior (searching for "The Hobbit") and edge cases (empty strings, special characters, and nonsense searches).

- Logging: Instead of using print(), I used Python's logging module to record user searches. This makes it easier to track application behavior in a real-world scenario.

- Debugging: I created a BUG_LOG.md to document tracebacks and the exact code changes I made to fix syntax and attribute errors.

## 🎥 Demo
- **Title:** Week 1 — First Script Demo | Chinedu Iroanyah
- **Recording:** [https://www.loom.com/share/d4c43f812fe04130a5139f1b34a93f72](https://www.loom.com/share/d4c43f812fe04130a5139f1b34a93f72)
- **Live URL:** N/A (script, not deployed)

## 📸 Sample Output
1. Running the Tests:

.venv) PS C:\Users\chinedu\Documents\TUTS\FexiSAF\flexisaf-ai-native-python-beginner> pytest
============================================================================ test session starts ============================================================================
platform win32 -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\chinedu\Documents\TUTS\FexiSAF\flexisaf-ai-native-python-beginner
collected 8 items                                                                                                                                                            

week-11-testing-debugging-logging\test_api.py ........                                                                                                                 [100%]

============================================================================ 8 passed in 22.92s =============================================================================
(.venv) PS C:\Users\chinedu\Documents\TUTS\FexiSAF\flexisaf-ai-native-python-beginner>                                                                                                                                              