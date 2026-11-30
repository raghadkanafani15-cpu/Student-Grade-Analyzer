# Test Record – Student Grade Analyzer

| # | Test | Result |
|---|---|---|
| 1 | Display course information | Passed |
| 2 | Display student information | Passed |
| 3 | Enroll student in a course | Passed |
| 4 | Add and display a student | Passed |
| 5 | Prevent duplicate student IDs | Passed |
| 6 | Add grades and calculate weighted average | Passed (rerun: 85.5/100) |
| 7 | Generate student report and analyze performance | Passed |
| 8 | Integration test: reports, saving, and loading | Passed (previously recorded) |

## Test 6 – Weighted Average

Grades:
- Quizzes: 80
- Project: 90
- Final Exam: 85
- Homework: 100

Expected weighted average: 85.5/100.

Formula:

80 × 0.30 + 90 × 0.25 + 85 × 0.40 + 100 × 0.05 = 85.5

The previously recorded result of 86.0 was incorrect. The test was rerun against the final implementation and passed with an average of 85.5.

## Integration Test

The integration test created two courses and one student, added grades, generated a student report, analyzed performance, saved the data, and loaded the data.

The previously recorded output showed an average of 87.5 and successful save/load messages.

The test should be rerun on the final submitted version to confirm the results.

## Note

Test results are based on the team's recorded tests. Tests marked as needing verification should be rerun before final submission.
