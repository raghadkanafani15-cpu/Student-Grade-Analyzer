# Student Grade Analyzer

A Python console application for managing students, courses, grades, weighted averages, academic reports, and JSON data persistence.

## Features

- Add, search, display, and remove students
- Prevent duplicate student IDs
- Add and display courses
- Enroll students in courses
- Prevent duplicate course codes and course enrollments
- Add and update grades for supported assessments
- Calculate weighted averages
- Find the highest and lowest grades
- Generate student and class reports
- Analyze academic performance
- Save and load project data in JSON format

## Grade Weighting

| Assessment | Weight |
|---|---:|
| Quizzes | 30% |
| Project | 25% |
| Final Exam | 40% |
| Homework | 5% |

A complete weighted average requires all four assessments.

Example:

```text
80 × 0.30 + 90 × 0.25 + 85 × 0.40 + 100 × 0.05 = 85.5
```

## Requirements

- Python 3
- No third-party packages are required

## Run the Application

From the project directory:

```bash
python student_grade_analyzer.py
```

Follow the numbered menu prompts in the terminal.

## Project Files

- `student_grade_analyzer.py` – application source code
- `AI_USE.md` – AI assistance disclosure
- `TEST_RECORD.md` – test cases and recorded results

## Testing

Tested features and recorded outcomes are documented in `TEST_RECORD.md`. Run the application manually to verify menu interactions, grade calculations, reports, and save/load behavior.

## Data Storage

The application stores data in a JSON file when option 15 (Save data) is selected. Loading is available through option 16.
