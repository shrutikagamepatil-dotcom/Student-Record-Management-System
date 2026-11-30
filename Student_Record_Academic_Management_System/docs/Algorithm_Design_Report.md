# Algorithm Design Report

## 1. Student registration
1. Start.
2. Accept roll number, name, class/division, subject names and marks.
3. Validate that required text fields are not blank.
4. Validate every mark is between 0 and 100.
5. Search for the roll number.
6. If it already exists, display a duplicate-record error.
7. Otherwise append the student record.
8. Save the complete record list to JSON.
9. Display successful registration.
10. Stop.

## 2. Student search
1. Start.
2. Accept a roll number.
3. Compare it with each stored student's roll number, ignoring letter case.
4. If a match is found, display the student details.
5. Otherwise display “Student record not found”.
6. Stop.

## 3. Update record
1. Start.
2. Accept the roll number.
3. Search for the student.
4. If no record exists, display an error and stop the operation.
5. Ask which supported field to update: name or class/division.
6. Validate the updated record.
7. Replace the old field value and save the records.
8. Display confirmation.
9. Stop.

## 4. Delete record
1. Start.
2. Accept the roll number.
3. Search for the record.
4. If missing, display an error.
5. Ask the user to confirm deletion.
6. If confirmed, remove the record and save the data.
7. Otherwise cancel deletion.
8. Stop.

## 5. Marks, average and grade
1. Start.
2. Read the student's marks.
3. Confirm that at least one mark exists and each mark is within 0–100.
4. Add marks using `sum()`.
5. Divide the total by the number of marks using `len()`.
6. Apply the documented grade scale.
7. Display average and grade.
8. Stop.

## 6. Attendance calculation
1. Start.
2. Read classes attended and total classes.
3. Validate `0 <= attended <= total`.
4. If total is zero, return 0%.
5. Otherwise calculate `(attended / total) * 100`.
6. Display attendance percentage.
7. Stop.

## 7. Save data
1. Start.
2. Convert the list of student dictionaries to JSON.
3. Write JSON to a temporary file.
4. Replace the target data file with the temporary file.
5. Display save confirmation.
6. Stop.

## 8. Load data
1. Start.
2. Check whether the JSON data file exists.
3. If missing, create an empty JSON list and return an empty list.
4. Otherwise read and parse JSON.
5. Confirm that the top-level value is a list.
6. Return the records; report invalid JSON as a readable error.
7. Stop.

## 9. Generate report card
1. Start.
2. Accept a roll number and find the student.
3. If no record exists, report not found.
4. Calculate average, grade and attendance percentage.
5. Format student details and subject marks.
6. Display the report and save it as a text file in `reports/`.
7. Stop.
