# Python Task: From Understanding to Application

## Part One: The Basics
- Created a list containing 5 student grades.
- Created a function called get_grade().
- Used if, elif, and else to determine student grades.
- Used a for loop to print each grade and its result.

## Part Two: Data Structures
- Created a dictionary containing 4 students and their grades.
- Created calculate_average_score() to calculate the average.
- Used try and except to skip invalid values like Absent.
- Handled the case of having no valid grades.

## Part Three: Debugging

### Error 1: Loop Error
Problem:
The loop used len(scores_list) - 1, so it skipped the last score.

Solution:
Removed - 1 to process all scores.

### Error 2: Passing Condition
Problem:
The condition score > 50 excluded students who scored exactly 50.

Solution:
Changed > to >=.

### Error 3: Average Calculation
Problem:
The program could divide by zero if the list was empty. It also used the total list length instead of the number of valid scores.

Solution:
Used a counter called count and checked if count == 0 before calculating the average.

- Added try and except to handle invalid values.
- Tested the function with different inputs.
-