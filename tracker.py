'''
tracker.py

This file holds the functions that store, check, load, save, search and sort
the student grades. The window code is in main.py.

How the data is stored:
students is a list of dictionaries. Each dictionary is one student and has
a nested dictionary of their grades, for example:
    {"name": "Ali Khan", "grades": {"Maths": 85, "English": 72}}

References:
- Linear search adapted from the IY499 module search example (Search_algorithim.txt)
- Bubble sort adapted from the IY499 module bubble sort example
- Reading and writing files: https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
- Errors and exceptions (try, except, finally, raise): https://docs.python.org/3/tutorial/errors.html
- Custom exception classes: https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions
'''


DATA_FILE = "students.txt"    # grades saved file



class InvalidGradeError(Exception):
    '''
    My own error for a grade that is a number but is not between 0 and 100.
    '''
    pass



def check_name(name):
    '''
    Checks that a student name or subject name is valid.

    Args:
        name (str): The text the user typed.

    Returns:
        str: The cleaned name with a capital letter at the start of each word.

    Raises:
        ValueError: If the name is empty or has anything other than letters and spaces.
    '''
    name = name.strip()    # remove spcs

    if name == "":
        raise ValueError("The name cannot be empty.")

    if not name.replace(" ", "").isalpha():    # only letters and spaces allowed
        raise ValueError("The name can only have letters and spaces.")

    return name.title()    # "ali khan" becomes "Ali Khan"



def check_grade(grade_text):
    '''
    Checks that a grade is a whole number from 0 to 100.

    Args:
        grade_text (str): The grade the user typed.

    Returns:
        int: The grade as a number.

    Raises:
        ValueError: If the grade is not a whole number.
        InvalidGradeError: If the grade is below 0 or above 100.
    '''
    try:
        grade = int(grade_text.strip())
    except ValueError:
        raise ValueError("The grade must be a whole number, for example 75.")

    if grade < 0 or grade > 100:
        raise InvalidGradeError("The grade must be between 0 and 100.")

    return grade



def linear_search(students, target_name):
    '''
    Looks through the list one student at a time to find a name.
    Adapted from the IY499 module search example (Search_algorithim.txt).

    Args:
        students (list): The list of student dictionaries.
        target_name (str): The name to look for.

    Returns:
        int: The index of the student, or -1 if they are not found.
    '''
    for index in range(len(students)):
        if students[index]["name"].lower() == target_name.lower():    # Capital letters ignored
            return index

    return -1



def add_grade(students, name, subject, grade):
    '''
    Adds a grade for a student. If the student is new, they are added first.
    If the student already has a grade for that subject, it is replaced.

    Args:
        students (list): The list of student dictionaries.
        name (str): The student's name.
        subject (str): The subject name.
        grade (int): The grade from 0 to 100.
    '''
    index = linear_search(students, name)

    if index == -1:    # new student
        new_student = {"name": name, "grades": {}}
        students.append(new_student)
        index = len(students) - 1

    students[index]["grades"][subject] = grade



def calculate_average(student):
    '''
    Works out the average of all grades for one student.

    Args:
        student (dict): One student dictionary.

    Returns:
        float: The average rounded to 1 decimal place, or 0 if there are no grades.
    '''
    grades = list(student["grades"].values())

    if len(grades) == 0:    # stops a divide by zero error
        return 0

    return round(sum(grades) / len(grades), 1)



def bubble_sort_by_average(students):
    '''
    Sorts the students from highest average to lowest average using bubble sort.
    Adapted from the IY499 module bubble sort example.

    Args:
        students (list): The list of student dictionaries.

    Returns:
        list: A new sorted list. The original list is not changed.
    '''
    sorted_students = students.copy()    #to not change order save
    n = len(sorted_students)

    for i in range(n - 1):
        for j in range(n - 1 - i):    # last i students are already in place

            if calculate_average(sorted_students[j]) < calculate_average(sorted_students[j + 1]):
                temp = sorted_students[j]    # swap the two students
                sorted_students[j] = sorted_students[j + 1]
                sorted_students[j + 1] = temp

    return sorted_students



def load_students(filename):
    '''
    Reads the students and grades from a text file.
    Each line in the file looks like this: Ali Khan,Maths,85

    Args:
        filename (str): The name of the file to read.

    Returns:
        tuple: (students list, number of bad lines that were skipped)
    '''
    students = []
    bad_lines = 0
    lines = []
    file = None

    try:
        file = open(filename, "r")
        lines = file.readlines()
    except FileNotFoundError:
        return students, bad_lines    # no previous files as first time running
    finally:
        if file is not None:
            file.close()

    for line in lines:
        line = line.strip()

        if line == "":    # empty lines will be skipped
            continue

        parts = line.split(",")

        if len(parts) != 3:    # wrong format
            bad_lines = bad_lines + 1
            continue

        try:
            name = check_name(parts[0])
            subject = check_name(parts[1])
            grade = check_grade(parts[2])
            add_grade(students, name, subject, grade)
        except (ValueError, InvalidGradeError):
            bad_lines = bad_lines + 1    # keep loading rest but ignore unwanted data

    return students, bad_lines



def save_students(students, filename):
    '''
    Writes all the students and grades to a text file, one grade per line.

    Args:
        students (list): The list of student dictionaries.
        filename (str): The name of the file to write to.
    '''
    file = open(filename, "w")

    try:
        for student in students:
            for subject, grade in student["grades"].items():
                line = ",".join([student["name"], subject, str(grade)])
                file.write(line + "\n")
    finally:
        file.close()    # always close file
