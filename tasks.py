# Task Management Module

from datetime import datetime
from subjects import make_id


def get_number(prompt, minimum, maximum):

    while True:

        try:
            number = int(input(prompt))

            if minimum <= number <= maximum:
                return number

            print("Enter a number between 1 and 5.")

        except ValueError:
            print("Enter a valid number.")


def get_hours(prompt):

    while True:

        try:
            hours = float(input(prompt))

            if hours > 0:
                return hours

            print("Hours must be greater than zero.")

        except ValueError:
            print("Enter a valid number.")


def get_deadline():

    while True:

        date_text = input(
            "Enter deadline (YYYY-MM-DD): "
        ).strip()

        try:
            datetime.strptime(date_text, "%Y-%m-%d")

            return date_text

        except ValueError:
            print("Invalid date. Example: 2026-11-15")


def list_tasks(tasks, subjects):

    print("\n--- TASK LIST ---")

    if not tasks:
        print("No tasks added yet.")
        return

    subject_names = {
        s["subject_id"]: s["name"]
        for s in subjects
    }

    for task in tasks:

        status = (
            "Completed"
            if task["completed"] == "yes"
            else "Pending"
        )

        subject_name = subject_names.get(
            task["subject_id"], "Unknown"
        )

        print("\nTask ID:", task["task_id"])
        print("Title:", task["title"])
        print("Subject:", subject_name)
        print("Type:", task["task_type"])
        print("Deadline:", task["deadline"])
        print("Status:", status)


def add_task(tasks, subjects):

    if not subjects:

        print("Add a subject first.")
        return

    print("\n--- AVAILABLE SUBJECTS ---")

    for subject in subjects:

        print(
            subject["subject_id"],
            subject["name"]
        )

    subject_id = input(
        "Enter Subject ID: "
    ).strip().upper()

    if not any(
        s["subject_id"] == subject_id
        for s in subjects
    ):

        print("Invalid Subject ID.")
        return

    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty.")
        return

    print("Types: Assignment, Exam, Project, Other")

    task_type = input(
        "Enter task type: "
    ).strip().title()

    if task_type not in [
        "Assignment", "Exam", "Project", "Other"
    ]:

        task_type = "Other"

    deadline = get_deadline()

    difficulty = get_number(
        "Enter difficulty (1-5): ", 1, 5
    )

    importance = get_number(
        "Enter importance (1-5): ", 1, 5
    )

    estimated_hours = get_hours(
        "Enter estimated study hours: "
    )

    task_id = make_id(
        tasks, "T", "task_id"
    )

    tasks.append({

        "task_id": task_id,
        "subject_id": subject_id,
        "title": title,
        "task_type": task_type,
        "deadline": deadline,
        "difficulty": str(difficulty),
        "importance": str(importance),
        "estimated_hours": str(estimated_hours),
        "completed": "no"

    })

    print("Task added successfully!")


def mark_task_completed(tasks):

    task_id = input(
        "Enter Task ID: "
    ).strip().upper()

    for task in tasks:

        if task["task_id"] == task_id:

            task["completed"] = "yes"

            print("Task marked as completed!")
            return

    print("Task ID not found.")


def update_task(tasks):

    task_id = input(
        "Enter Task ID to update: "
    ).strip().upper()

    for task in tasks:

        if task["task_id"] == task_id:

            new_title = input(
                "New title (Enter to keep current): "
            ).strip()

            if new_title:
                task["title"] = new_title

            task["deadline"] = get_deadline()

            task["difficulty"] = str(
                get_number("Difficulty (1-5): ", 1, 5)
            )

            task["importance"] = str(
                get_number("Importance (1-5): ", 1, 5)
            )

            task["estimated_hours"] = str(
                get_hours("Estimated hours: ")
            )

            print("Task updated!")
            return

    print("Task ID not found.")


def delete_task(tasks):

    task_id = input(
        "Enter Task ID to delete: "
    ).strip().upper()

    for task in tasks:

        if task["task_id"] == task_id:

            confirm = input(
                "Are you sure? (y/n): "
            ).lower()

            if confirm == "y":

                tasks.remove(task)

                print("Task deleted!")

            return

    print("Task ID not found.")


def manage_tasks(tasks, subjects):

    while True:

        print("\n===== TASK MANAGEMENT =====")

        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Completed")
        print("6. Back to Main Menu")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_task(tasks, subjects)

        elif choice == "2":
            list_tasks(tasks, subjects)

        elif choice == "3":
            update_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            mark_task_completed(tasks)

        elif choice == "6":
            break

        else:
            print("Invalid choice.")
