STUDENT PROGRESS TRACKER

GitHub Repository URL:
The source code of this project is available on GitHub: https://github.com/py-tracker-dev499/IY499-Student-Progress-Tracker 
Identification:
- Name: Dawood  Al-Sayegh
- P-number: P503116
- Course code: IY499

Declaration of Own Work:
I confirm that this assignment is my own work.
Where I have referred to online sources, I have provided comments detailing the reference and included a link to the source.

Description:
Student Progress Tracker is a python program to keep track of student's grades and progress. It displays a window created using Tkinter that prompts the user to enter a student's name, a subject and a grade between 0 and 100, then clicks a button.

The key characteristics are:
- Add Grade: adds a grade for a student. If the name is not already saved, a new student is created. If the student already has a grade for that subject then the old grade is replaced.
- Search Student: Searches for a student by name using linear search and displays all his/her marks and his/her average.
- Show Ranking: Outputs the students in order of their average grades, from highest to lowest, using bubble sort.
- Show Chart: displays a bar chart on a Tkinter Canvas of the average grade each student has received.

Each time a new grade is added, all grades are stored in students.txt and reloaded at program startup, meaning no loss of data when the program is closed. Students are stored in a list of dictionaries and each student's dictionary contains a nested dictionary of subjects and grades.

The program validates all the user's input. Empty names, names containing numbers or symbols and grades that are not whole numbers or grades outside 0 to 100 are rejected with an error message and the program continues. The program begins with no students if students.txt does not exist. If a line in the file is broken, the line is skipped, the remaining file is still loaded and the user warned.

Libraries Used:
- tkinter: to create the window, buttons, message boxes and the bar chart. It is already bundled with Python and thus nothing needs to be installed via pip.

Installation:
Download and install Python 3 from https://www.python.org/downloads/ (which includes tkinter).
No other packages are required, requirements.txt is provided and contains no external packages.
3. If tkinter is not installed, install it with: sudo apt install python3-tk (linux only)

Running the Program:
1. Start a terminal (or command prompt) in the StudentProgressTracker folder.
2. Run: python main.py   (on Mac or Linux: python3 main.py)
3. Enter a name, subject and grade and click Add Grade.
4.Enter a name and hit Search Student to view the grades for that student.
5. Select Show Ranking or Show Chart to compare all students.

Project Structure:
StudentProgressTracker/
- main.py            The window, buttons and chart (this is the file to run)
- tracker.py         Functions for checking input, file loading and saving, search and sort
- students.txt      The saved grades (example data included)
- requirements.txt Package list (no external packages)
- README.txt         This file

Improvement, Development and Testing:
The program was developed incrementally (wrote and tested the logic in tracker.py first (in Colab) and then built the Tkinter window in main.py), with a commit to the GitHub repository after each step: the list of dictionaries and the add grade function, saving and loading the file, adding input checking with try and except, adding the linear search and bubble sort, adding the Tkinter window, and adding the bar chart. Then finalli I fixed the declaration in the README and moved the window creation so error messages show properly. I also tidied up the comments + added the chart title

Tests carried out:
- Valid cases: adding grades of 75, 0 and 100 works. Searching "ali khan" in lower case finds "Ali Khan". The order of the rankings is the same as the averages calculated by hand.
- Empty name, "Ali3", "abc" as grade, "7.5" as grade, -1 and 150 as grade all give an error message and no addition.
Edge cases: students.txt is not present, the program starts with no students. A file with a broken line, a grade of 200 and a blank line loads the good lines and skips the bad ones. A student with no grades will receive an average of 0, rather than a divide by zero crash. Ranking and chart with no students show a message instead of crashing.

References:
- Linear search based on the example of searching for a module in the IY499 module.
Bubble sort based on the IY499 module example bubble sort.
- Python file handling: https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
- Python errors and exceptions: https://docs.python.org/3/tutorial/errors.html
- Tkinter documentation: https://docs.python.org/3/library/tkinter.html
- Tkinter Entry widgets: https://docs.python.org/3/library/tkinter.html#entry-widgets
- Tutorial on Tkinter Canvas: https://tkdocs.com/tutorial/canvas.html
