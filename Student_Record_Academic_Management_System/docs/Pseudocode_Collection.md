# Pseudocode Collection

## ADD_STUDENT
```text
PROCEDURE ADD_STUDENT(records, student)
    VALIDATE student fields and marks
    IF SEARCH_STUDENT(records, student.roll_no) EXISTS
        DISPLAY duplicate error
        RETURN failure
    END IF
    APPEND student TO records
    SAVE_DATA(records)
    RETURN success
END PROCEDURE
```

## SEARCH_STUDENT
```text
FUNCTION SEARCH_STUDENT(records, roll_no)
    FOR EACH student IN records
        IF student.roll_no equals roll_no (case-insensitive)
            RETURN student
        END IF
    END FOR
    RETURN NOT_FOUND
END FUNCTION
```

## UPDATE_STUDENT
```text
PROCEDURE UPDATE_STUDENT(records, roll_no, updates)
    student = SEARCH_STUDENT(records, roll_no)
    IF student is NOT_FOUND
        DISPLAY missing-record error
        STOP operation
    END IF
    updated_student = student combined with updates
    VALIDATE updated_student
    REPLACE student with updated_student
    SAVE_DATA(records)
END PROCEDURE
```

## DELETE_STUDENT
```text
PROCEDURE DELETE_STUDENT(records, roll_no)
    student = SEARCH_STUDENT(records, roll_no)
    IF student is NOT_FOUND
        DISPLAY missing-record error
        STOP operation
    END IF
    IF user confirms deletion
        REMOVE student FROM records
        SAVE_DATA(records)
    ELSE
        DISPLAY deletion cancelled
    END IF
END PROCEDURE
```

## CALCULATE_AVERAGE_AND_GRADE
```text
FUNCTION CALCULATE_AVERAGE(marks)
    IF marks is empty
        RAISE validation error
    END IF
    RETURN SUM(marks) / LENGTH(marks)
END FUNCTION

FUNCTION CALCULATE_GRADE(average)
    IF average >= 90 RETURN "A+"
    ELSE IF average >= 80 RETURN "A"
    ELSE IF average >= 70 RETURN "B"
    ELSE IF average >= 60 RETURN "C"
    ELSE IF average >= 50 RETURN "D"
    ELSE IF average >= 40 RETURN "E"
    ELSE RETURN "F"
END FUNCTION
```

## SAVE_DATA
```text
PROCEDURE SAVE_DATA(records)
    CREATE parent directory if missing
    WRITE records as formatted JSON to temporary file
    REPLACE data file with temporary file
END PROCEDURE
```

## LOAD_DATA
```text
FUNCTION LOAD_DATA()
    IF data file does not exist
        CREATE data file containing an empty list
        RETURN empty list
    END IF
    READ and parse JSON
    IF parsed value is not a list
        RAISE data-format error
    END IF
    RETURN parsed records
END FUNCTION
```

## GENERATE_REPORT
```text
PROCEDURE GENERATE_REPORT(roll_no)
    student = SEARCH_STUDENT(roll_no)
    IF student not found
        DISPLAY missing-record error
        STOP
    END IF
    average = CALCULATE_AVERAGE(student.marks)
    grade = CALCULATE_GRADE(average)
    attendance = CALCULATE_ATTENDANCE(student.attended, student.total)
    FORMAT report card
    DISPLAY report
    SAVE report in reports folder
END PROCEDURE
```
