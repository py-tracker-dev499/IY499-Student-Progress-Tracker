'''
main.py

Student Progress Tracker
Run this file to open the program window.

The user can add grades, search for a student, see a ranking of students
by average grade, and see a bar chart of the averages.

References:
- Tkinter: https://docs.python.org/3/library/tkinter.html 
- Tkinter message boxes: https://docs.python.org/3/library/tkinter.messagebox.html 
- Drawing on a Tkinter Canvas: https://tkdocs.com/tutorial/canvas.html 
'''

import tkinter as tk
from tkinter import messagebox

import tracker



def show_text(text):
    '''
    Clears the output box and shows new text in it.

    Args:
        text (str): The text to show.
    '''
    output_box.config(state="normal")    # inlock to change box
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, text)
    output_box.config(state="disabled")    # double lock for added security



def clear_inputs():
    '''
    Empties the subject and grade boxes after a grade is added.
    The name is kept so more grades can be added for the same student.
    '''
    subject_entry.delete(0, tk.END)
    grade_entry.delete(0, tk.END)



def add_grade_clicked():
    '''
    Runs when the Add Grade button is clicked.
    Checks the inputs, adds the grade and saves to the file.
    '''
    try:
        name = tracker.check_name(name_entry.get())
        subject = tracker.check_name(subject_entry.get())
        grade = tracker.check_grade(grade_entry.get())
    except (ValueError, tracker.InvalidGradeError) as error:
        messagebox.showerror("Invalid input", str(error))
        return

    tracker.add_grade(students, name, subject, grade)

    try:
        tracker.save_students(students, tracker.DATA_FILE)
    except OSError:
        messagebox.showerror("Save error", "The grade was added but could not be saved to the file.")
        return

    show_text("Added " + subject + ": " + str(grade) + " for " + name + ".")
    clear_inputs()



def search_clicked():
    '''
    Runs when the Search button is clicked.
    Finds the student by name and shows their grades and average.
    '''
    try:
        name = tracker.check_name(name_entry.get())
    except ValueError as error:
        messagebox.showerror("Invalid input", str(error))
        return

    index = tracker.linear_search(students, name)

    if index == -1:
        show_text(name + " was not found.")
        return

    student = students[index]
    text = "Grades for " + student["name"] + ":\n\n"

    for subject, grade in student["grades"].items():
        text = text + subject + ": " + str(grade) + "\n"

    text = text + "\nAverage: " + str(tracker.calculate_average(student))
    show_text(text)



def ranking_clicked():
    '''
    Runs when the Show Ranking button is clicked.
    Shows all students from highest to lowest average.
    '''
    if len(students) == 0:
        show_text("There are no students yet. Add a grade first.")
        return

    ranked = tracker.bubble_sort_by_average(students)
    text = "Ranking by average grade:\n\n"

    for position, student in enumerate(ranked, start=1):
        text = text + str(position) + ". " + student["name"] + " - " + str(tracker.calculate_average(student)) + "\n"

    show_text(text)



def chart_clicked():
    '''
    Runs when the Show Chart button is clicked.
    Opens a new window with a bar chart of every student's average grade.
    '''
    if len(students) == 0:
        messagebox.showinfo("No data", "There are no students yet. Add a grade first.")
        return

    ranked = tracker.bubble_sort_by_average(students)

    chart_window = tk.Toplevel(window)
    chart_window.title("Average Grades Chart")

    bar_width = 60
    gap = 20
    chart_height = 300    # height for grade 100
    left = 50    # for 0 to 100 labels save space on left
    bottom = 340    # bottom br y position 
    canvas_width = left + len(ranked) * (bar_width + gap) + gap

    canvas = tk.Canvas(chart_window, width=canvas_width, height=400, bg="white")
    canvas.pack()

    canvas.create_line(left, bottom, canvas_width, bottom)    # x axis
    canvas.create_line(left, bottom, left, bottom - chart_height)    # y axis

    for mark in range(0, 101, 20):    # 0, 20, 40, 60, 80, 100 labels on y
        y = bottom - (mark / 100) * chart_height
        canvas.create_text(left - 20, y, text=str(mark))

    x = left + gap

    for student in ranked:
        average = tracker.calculate_average(student)
        bar_top = bottom - (average / 100) * chart_height

        canvas.create_rectangle(x, bar_top, x + bar_width, bottom, fill="steelblue")
        canvas.create_text(x + bar_width / 2, bar_top - 10, text=str(average))    #above bar vals
        canvas.create_text(x + bar_width / 2, bottom + 20, text=student["name"].split(" ")[0])    # below bar should show 1st name

        x = x + bar_width + gap



window = tk.Tk()
window.title("Student Progress Tracker")


students = []

try:
    students, bad_lines = tracker.load_students(tracker.DATA_FILE)
except OSError:
    bad_lines = 0
    messagebox.showerror("Load error", "The data file could not be opened. Starting with no students.")




tk.Label(window, text="Student name:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
name_entry = tk.Entry(window, width=30)
name_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(window, text="Subject:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
subject_entry = tk.Entry(window, width=30)
subject_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Label(window, text="Grade (0 to 100):").grid(row=2, column=0, sticky="w", padx=5, pady=5)
grade_entry = tk.Entry(window, width=30)
grade_entry.grid(row=2, column=1, padx=5, pady=5)


tk.Button(window, text="Add Grade", width=15, command=add_grade_clicked).grid(row=3, column=0, padx=5, pady=5)
tk.Button(window, text="Search Student", width=15, command=search_clicked).grid(row=3, column=1, padx=5, pady=5)
tk.Button(window, text="Show Ranking", width=15, command=ranking_clicked).grid(row=4, column=0, padx=5, pady=5)
tk.Button(window, text="Show Chart", width=15, command=chart_clicked).grid(row=4, column=1, padx=5, pady=5)


output_box = tk.Text(window, width=45, height=12, state="disabled")
output_box.grid(row=5, column=0, columnspan=2, padx=5, pady=10)

show_text("Loaded " + str(len(students)) + " students from " + tracker.DATA_FILE + ".")

if bad_lines > 0:
    messagebox.showwarning("File warning", str(bad_lines) + " line(s) in the file were not valid and were skipped.")


window.mainloop()
