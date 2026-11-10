
# Progress and Analysis Module

from datetime import date, datetime


def generate_report_data(subjects, tasks):

    total_tasks = len(tasks)

    completed_tasks = [
        task for task in tasks
        if task.get("completed", "").lower() in ["yes", "true"]
    ]

    pending_tasks = [
        task for task in tasks
        if task.get("completed", "").lower() not in ["yes", "true"]
    ]

    today = date.today()

    overdue_tasks = []

    for task in pending_tasks:
        deadline = datetime.strptime(
            task["deadline"], "%Y-%m-%d"
        ).date()

        if deadline < today:
            overdue_tasks.append(task)

    if total_tasks == 0:
        completion_percentage = 0
    else:
        completion_percentage = (
            len(completed_tasks) / total_tasks
        ) * 100

    # Subject-wise summary

    subject_summary = []

    for subject in subjects:

        subject_tasks = [
            task for task in tasks
            if task["subject_id"] == subject["subject_id"]
        ]

        done = sum(
            1 for task in subject_tasks
            if task.get("completed", "").lower() in ["yes", "true"]
        )

        total = len(subject_tasks)

        percentage = (
            (done / total) * 100 if total > 0 else 0
        )

        subject_summary.append({
            "name": subject["name"],
            "completed": done,
            "total": total,
            "percentage": round(percentage, 2)
        })

    return {
        "total_subjects": len(subjects),
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "overdue_tasks": overdue_tasks,
        "completed_count": len(completed_tasks),
        "pending_count": len(pending_tasks),
        "overdue_count": len(overdue_tasks),
        "completion_percentage": round(completion_percentage, 2),
        "subject_summary": subject_summary
    }
