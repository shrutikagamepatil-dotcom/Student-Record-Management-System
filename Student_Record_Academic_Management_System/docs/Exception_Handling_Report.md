# Exception Handling Report

| Possible problem | Handling in project |
|---|---|
| Mark is not numeric | `read_number()` catches `ValueError` and asks again. |
| Mark is outside 0–100 | Input validation rejects it. |
| Empty name/roll number/subject | Record validation rejects blank values. |
| Duplicate roll number | `add_student()` raises `ValueError`. |
| Student does not exist | Update/delete/report operations raise or display `LookupError` / not-found message. |
| Missing JSON file | `load_data()` creates an empty data file. |
| Invalid JSON contents | `load_data()` raises a readable `ValueError`. |
| Invalid menu choice | The menu displays a message and continues. |
| Invalid attendance | Validation checks whole numbers and attended <= total. |
| File permission/disk error | `OSError` is caught by the menu and displayed. |
| User interrupts input | Keyboard interrupt handler attempts to save before exit. |

The application catches expected input, lookup and file errors around each menu operation so that the menu can continue instead of terminating unexpectedly. Unexpected programming errors should still be investigated during debugging rather than hidden by a broad catch-all exception.
