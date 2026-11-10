SMART STUDY PLANNER - PYTHON PROJECT

1. REQUIREMENTS
- Windows computer
- Python 3 installed
- Visual Studio Code installed
- Microsoft Python extension installed in VS Code

2. HOW TO OPEN
- Extract the Smart_Study_Planner folder.
- Open VS Code.
- Select File > Open Folder.
- Select the Smart_Study_Planner folder.

3. HOW TO RUN
- Open main.py.
- Open Terminal > New Terminal.
- Make sure the terminal is showing the Smart_Study_Planner folder.
- Type: python main.py
- Press Enter.

If python main.py does not work, try: py main.py

4. DATA STORAGE
The data folder contains:
- subjects.csv
- tasks.csv

The program creates these files automatically the first time it runs.
Do not delete these files if you want to keep your saved information.

5. MODULES
- main.py: Main menu and program control.
- storage.py: CSV file loading and saving.
- subjects.py: Add, view, update and delete subjects.
- tasks.py: Add, view, update, delete and complete tasks.
- scheduler.py: Calculate task priority and allocate available study hours.
- reports.py: Show completed, pending, overdue tasks and completion percentage.

6. PRIORITY FORMULA
Priority Score = Deadline Factor + Difficulty Factor + Importance Factor

Each factor is between 1 and 5.
Maximum priority score = 15.
Tasks with higher scores are scheduled first.

Deadline factor:
- Overdue or due today: 5
- Due in 1-2 days: 4
- Due in 3-5 days: 3
- Due in 6-10 days: 2
- Due after 10 days: 1

7. IMPORTANT
- Enter dates in YYYY-MM-DD format, for example 2026-11-15.
- Enter difficulty and importance from 1 to 5.
- Enter estimated task hours as a positive number.
- Keep all Python files and the data folder together.
- This project uses only Python standard-library modules; no pip packages are required.
