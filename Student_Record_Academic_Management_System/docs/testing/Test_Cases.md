# Test Cases and Testing Report

## Test cases

| ID | Test | Input / condition | Expected result |
|---|---|---|---|
| TC-01 | Valid registration | Unique roll number and valid details | Student is added and saved. |
| TC-02 | Duplicate registration | Existing roll number | Duplicate error; original data unchanged. |
| TC-03 | Search existing | Existing roll number | Correct student is returned. |
| TC-04 | Search missing | Unknown roll number | Not-found message. |
| TC-05 | Update name | Existing roll number and non-empty name | Name changes and persists. |
| TC-06 | Delete existing | Existing roll number, confirmation `y` | Record removed and saved. |
| TC-07 | Delete missing | Unknown roll number | Missing-record error. |
| TC-08 | Boundary marks | 0 and 100 | Both accepted. |
| TC-09 | Invalid marks | -1, 101 or text | Rejected; user prompted again. |
| TC-10 | Average | Marks 80 and 100 | Average is 90. |
| TC-11 | Grade boundary | Average 90 | Grade A+. |
| TC-12 | Attendance | 8 attended out of 10 | 80%. |
| TC-13 | Invalid attendance | Attended greater than total | Rejected. |
| TC-14 | Missing data file | File does not exist | Empty JSON file created. |
| TC-15 | Save/load | Save a record then reload | Same record is returned. |
| TC-16 | Invalid menu | Choice outside 0–9 | Error message; menu continues. |
| TC-17 | Report | Existing roll number | Report printed and saved to reports folder. |

## Test categories
- **Unit testing:** academic calculations and individual record functions.
- **Module testing:** storage, manager and academic modules.
- **File testing:** create, save, load and reload JSON records.
- **Exception testing:** invalid values, missing records and malformed data.
- **Boundary testing:** marks 0 and 100; attendance 0 and attended equal to total.
- **Integration testing:** interactive menu calls the manager and storage modules.
- **Debugging:** run tests, inspect tracebacks and correct the relevant module.

## Automated tests
Run from the root directory:

```bash
python -m unittest discover -s tests -v
```

Record the actual date, test output and any corrections made before submitting. Do not claim a test passed unless it was run on your computer.
