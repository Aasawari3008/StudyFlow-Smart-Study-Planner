
# Priority-Based Study Schedule Generator

from datetime import date, datetime


def deadline_factor(deadline_text):
    deadline = datetime.strptime(
        deadline_text, "%Y-%m-%d"
    ).date()

    days_left = (deadline - date.today()).days

    if days_left <= 0:
        return 5
    elif days_left <= 2:
        return 4
    elif days_left <= 5:
        return 3
    elif days_left <= 10:
        return 2
    else:
        return 1


def calculate_priority(task):
    deadline_score = deadline_factor(task["deadline"])
    difficulty_score = int(task["difficulty"])
    importance_score = int(task["importance"])

    return (
        deadline_score
        + difficulty_score
        + importance_score
    )


# Function for the Flask website

def build_schedule(tasks, available_hours):

    if available_hours <= 0:
        raise ValueError("Study hours must be greater than zero.")

    pending_tasks = [
        task for task in tasks
        if task.get("completed", "").lower() not in ["yes", "true"]
    ]

    for task in pending_tasks:
        task["priority_score"] = calculate_priority(task)

    pending_tasks.sort(
        key=lambda task: task["priority_score"],
        reverse=True
    )

    schedule = []
    remaining_hours = available_hours

    for task in pending_tasks:

        if remaining_hours <= 0:
            break

        required_hours = float(task["estimated_hours"])

        allocated_hours = min(
            required_hours,
            remaining_hours
        )

        remaining_hours -= allocated_hours

        schedule.append({
            "title": task["title"],
            "deadline": task["deadline"],
            "priority_score": task["priority_score"],
            "required_hours": required_hours,
            "allocated_hours": allocated_hours,
            "warning": allocated_hours < required_hours
        })

    return schedule, remaining_hours, len(pending_tasks)
