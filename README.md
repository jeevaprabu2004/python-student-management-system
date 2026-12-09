# Student Management System using Python

A beginner-friendly, menu-driven student management application built using **core Python only**. It allows users to add, view, search, update, and delete student records. Records are saved locally in a JSON file using Python's built-in file handling.

## Features

- Add student ID, name, and marks
- View all student records
- Search for a student by ID
- Update student details
- Delete student records
- Save records between runs

## Technology

- Python 3
- Lists and dictionaries
- Functions and loops
- Conditional statements
- File handling with the built-in `json` module

No external packages are required.

## How to Run

1. Install Python 3.
2. Clone this repository:
   ```bash
   git clone https://github.com/jeevaprabu2004/python-student-management-system.git
   ```
3. Open the project folder:
   ```bash
   cd python-student-management-system
   ```
4. Run the program:
   ```bash
   python student_management.py
   ```

The program creates `students.json` automatically when the first record is saved.

## Project Structure

```text
python-student-management-system/
├── student_management.py
├── students.json
├── .gitignore
└── README.md
```

## Note

This project is created for learning and portfolio practice. Student records are stored locally on the computer where the program is run.
