# FlexiSAF Student Registry

A Command-Line Interface (CLI) application built in Python that manages a Student Registry using a local SQLite database. This project is packaged as an installable Python module using modern `pyproject.toml` standards.

## 📌 Features
- **Create:** Add new students to the database.
- **Read:** View a formatted table of all registered students.
- **Update:** Update a student's email address.
- **Delete:** Remove a student record by ID.
- **Testing:** Includes a `pytest` suite to ensure database operations work reliably.

## 📂 Project Structure
```text
week-12-environments-packages-docs/
├── src/
│   └── student_registry/
│       ├── __init__.py
│       ├── database.py     # Data access layer (SQLite logic)
│       ├── main.py         # Presentation layer (CLI menu)
│       └── schema.sql      # Database schema definition
├── tests/
│   └── test_database.py    # Automated tests using pytest
├── pyproject.toml          # Package metadata and build instructions
├── requirements.txt        # Development dependencies (pytest)
├── LICENSE                 # MIT License
└── REVIEWER_CHECKLIST.md   # Guide for reviewing this package
```
## 🚀 Installation & Setup
1. **Clone the repository and navigate to this folder:**

```bash
cd week-12-environments-packages-docs
```
2. **Create and activate a virtual environment (recommended):**

```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```
3. **Install the dependencies:**

```bash
pip install -r requirements.txt
```

## 💻 Usage
To run the application, use the module flag (`-m`) from the root of the `week-12-environments-packages-docs` folder so Python can find the package in the `src` directory:

```bash
python -m src.student_registry.main
```

## Running the Tests
To verify the database logic works correctly, run the test suite:

```bash
pytest
```

## 🛠️ Troubleshooting
- **Error:** `ModuleNotFoundError: No module named 'src'`
Ensure you are running the command from the root of the `week-12-environments-packages-docs` directory, not from inside the `src` folder.

- **Database Locked / Schema Issues**
If you need to reset the database, simply delete the `students.db` file located inside `src/student_registry/` and run the app again. It will automatically recreate the database and table.

## 🤝 Contributing
Please refer to the `REVIEWER_CHECKLIST.md` file for a step-by-step guide on how to review this project.

## 📄 License
This project is licensed under the MIT License - see the `LICENSE` file for details.

## 🎥 Demo
- **Title:** Week 12 Python Project Packaging Demo
- **Recording:** [https://www.loom.com/share/794e01ad49874023a24e95e7fba89679](https://www.loom.com/share/794e01ad49874023a24e95e7fba89679)
