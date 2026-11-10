
# STUDYFLOW - SMART STUDY PLANNER WEBSITE

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash
)

import storage
import scheduler
import reports
from subjects import make_id
from datetime import datetime

app = Flask(__name__)
app.secret_key = "studyflow-secret-key"


# ---------------- HOME PAGE ----------------

@app.route("/")
def home():
    subjects, tasks = storage.load_data()

    return render_template(
        "index.html",
        total_subjects=len(subjects),
        total_tasks=len(tasks),
        completed_tasks=sum(
            1 for task in tasks
            if task.get("completed", "").lower() in ["yes", "true"]
        ),
        pending_tasks=sum(
            1 for task in tasks
            if task.get("completed", "").lower() not in ["yes", "true"]
        )
    )


# ---------------- SUBJECTS PAGE ----------------

@app.route("/subjects")
def subjects_page():
    subjects, tasks = storage.load_data()

    return render_template(
        "subjects.html",
        subjects=subjects
    )


# ---------------- ADD SUBJECT ----------------

@app.route("/add_subject", methods=["POST"])
def add_subject():
    subjects, tasks = storage.load_data()

    name = request.form.get("name", "").strip()
    difficulty = request.form.get("difficulty", "")

    if not name:
        flash("Subject name cannot be empty.")
        return redirect(url_for("subjects_page"))

    if any(s["name"].lower() == name.lower() for s in subjects):
        flash("This subject already exists.")
        return redirect(url_for("subjects_page"))

    if difficulty not in ["1", "2", "3", "4", "5"]:
        flash("Please select a valid difficulty.")
        return redirect(url_for("subjects_page"))

    subject_id = make_id(subjects, "S", "subject_id")

    subjects.append({
        "subject_id": subject_id,
        "name": name,
        "difficulty": difficulty
    })

    storage.save_data(subjects, tasks)

    flash("Subject added successfully!")
    return redirect(url_for("subjects_page"))


# ---------------- EDIT SUBJECT ----------------

@app.route("/edit_subject/<subject_id>", methods=["POST"])
def edit_subject(subject_id):
    subjects, tasks = storage.load_data()

    name = request.form.get("name", "").strip()
    difficulty = request.form.get("difficulty", "")

    if not name or difficulty not in ["1", "2", "3", "4", "5"]:
        flash("Please enter a valid name and difficulty.")
        return redirect(url_for("subjects_page"))

    if any(
        s["name"].lower() == name.lower()
        and s["subject_id"] != subject_id
        for s in subjects
    ):
        flash("Another subject already has this name.")
        return redirect(url_for("subjects_page"))

    for subject in subjects:
        if subject["subject_id"] == subject_id:
            subject["name"] = name
            subject["difficulty"] = difficulty
            storage.save_data(subjects, tasks)
            flash("Subject updated successfully!")
            break
    else:
        flash("Subject not found.")

    return redirect(url_for("subjects_page"))


# ---------------- DELETE SUBJECT ----------------

@app.route("/delete_subject/<subject_id>", methods=["POST"])
def delete_subject(subject_id):
    subjects, tasks = storage.load_data()

    subject = next(
        (s for s in subjects if s["subject_id"] == subject_id),
        None
    )

    if subject is None:
        flash("Subject not found.")
    elif any(t["subject_id"] == subject_id for t in tasks):
        flash("Cannot delete this subject because it has linked tasks.")
    else:
        subjects.remove(subject)
        storage.save_data(subjects, tasks)
        flash("Subject deleted successfully!")

    return redirect(url_for("subjects_page"))


# ---------------- TASKS PAGE ----------------

@app.route("/tasks")
def tasks_page():
    subjects, tasks = storage.load_data()

    subject_names = {
        s["subject_id"]: s["name"]
        for s in subjects
    }

    return render_template(
        "tasks.html",
        subjects=subjects,
        tasks=tasks,
        subject_names=subject_names
    )


# ---------------- ADD TASK ----------------

@app.route("/add_task", methods=["POST"])
def add_task():
    subjects, tasks = storage.load_data()

    subject_id = request.form.get("subject_id", "")
    title = request.form.get("title", "").strip()
    task_type = request.form.get("task_type", "Other")
    deadline = request.form.get("deadline", "")
    difficulty = request.form.get("difficulty", "")
    importance = request.form.get("importance", "")
    hours = request.form.get("estimated_hours", "")

    if not any(s["subject_id"] == subject_id for s in subjects):
        flash("Please select a valid subject.")
        return redirect(url_for("tasks_page"))

    if not title:
        flash("Task title cannot be empty.")
        return redirect(url_for("tasks_page"))

    try:
        datetime.strptime(deadline, "%Y-%m-%d")

        if difficulty not in ["1", "2", "3", "4", "5"]:
            raise ValueError

        if importance not in ["1", "2", "3", "4", "5"]:
            raise ValueError

        hours_value = float(hours)

        if hours_value <= 0:
            raise ValueError

    except ValueError:
        flash("Please enter valid task details.")
        return redirect(url_for("tasks_page"))

    if task_type not in ["Assignment", "Exam", "Project", "Other"]:
        task_type = "Other"

    task_id = make_id(tasks, "T", "task_id")

    tasks.append({
        "task_id": task_id,
        "subject_id": subject_id,
        "title": title,
        "task_type": task_type,
        "deadline": deadline,
        "difficulty": difficulty,
        "importance": importance,
        "estimated_hours": str(hours_value),
        "completed": "no"
    })

    storage.save_data(subjects, tasks)

    flash("Task added successfully!")
    return redirect(url_for("tasks_page"))


# ---------------- EDIT TASK ----------------

@app.route("/edit_task/<task_id>", methods=["POST"])
def edit_task(task_id):
    subjects, tasks = storage.load_data()

    title = request.form.get("title", "").strip()
    deadline = request.form.get("deadline", "")
    difficulty = request.form.get("difficulty", "")
    importance = request.form.get("importance", "")
    hours = request.form.get("estimated_hours", "")

    try:
        datetime.strptime(deadline, "%Y-%m-%d")

        if not title:
            raise ValueError

        if difficulty not in ["1", "2", "3", "4", "5"]:
            raise ValueError

        if importance not in ["1", "2", "3", "4", "5"]:
            raise ValueError

        hours_value = float(hours)

        if hours_value <= 0:
            raise ValueError

    except ValueError:
        flash("Please enter valid task details.")
        return redirect(url_for("tasks_page"))

    for task in tasks:
        if task["task_id"] == task_id:
            task["title"] = title
            task["deadline"] = deadline
            task["difficulty"] = difficulty
            task["importance"] = importance
            task["estimated_hours"] = str(hours_value)

            storage.save_data(subjects, tasks)
            flash("Task updated successfully!")
            break
    else:
        flash("Task not found.")

    return redirect(url_for("tasks_page"))


# ---------------- COMPLETE TASK ----------------

@app.route("/complete_task/<task_id>", methods=["POST"])
def complete_task(task_id):
    subjects, tasks = storage.load_data()

    for task in tasks:
        if task["task_id"] == task_id:
            task["completed"] = "yes"
            storage.save_data(subjects, tasks)
            flash("Task marked as completed!")
            break
    else:
        flash("Task not found.")

    return redirect(url_for("tasks_page"))


# ---------------- DELETE TASK ----------------

@app.route("/delete_task/<task_id>", methods=["POST"])
def delete_task(task_id):
    subjects, tasks = storage.load_data()

    for task in tasks:
        if task["task_id"] == task_id:
            tasks.remove(task)
            storage.save_data(subjects, tasks)
            flash("Task deleted successfully!")
            break
    else:
        flash("Task not found.")

    return redirect(url_for("tasks_page"))


# ---------------- STUDY SCHEDULE PAGE ----------------

@app.route("/schedule", methods=["GET", "POST"])
def schedule_page():

    subjects, tasks = storage.load_data()

    schedule = []
    remaining_hours = 0
    total_pending = 0
    available_hours = ""

    if request.method == "POST":

        available_hours = request.form.get(
            "available_hours", ""
        )

        try:
            hours = float(available_hours)

            if hours <= 0:
                raise ValueError

            schedule, remaining_hours, total_pending = (
                scheduler.build_schedule(tasks, hours)
            )

        except ValueError:
            flash("Please enter valid study hours greater than zero.")

    return render_template(
        "schedule.html",
        schedule=schedule,
        remaining_hours=remaining_hours,
        total_pending=total_pending,
        available_hours=available_hours
    )


# ---------------- PROGRESS AND REPORTS PAGE ----------------

@app.route("/reports")
def reports_page():

    subjects, tasks = storage.load_data()

    report_data = reports.generate_report_data(
        subjects, tasks
    )

    return render_template(
        "reports.html",
        report=report_data
    )

# ---------------- START WEBSITE ----------------

if __name__ == "__main__":
    app.run(debug=True)
