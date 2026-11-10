# Data Storage Module

import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FOLDER = os.path.join(BASE_DIR, "data")

SUBJECT_FILE = os.path.join(DATA_FOLDER, "subjects.csv")
TASK_FILE = os.path.join(DATA_FOLDER, "tasks.csv")

SUBJECT_FIELDS = [
    "subject_id",
    "name",
    "difficulty"
]

TASK_FIELDS = [
    "task_id",
    "subject_id",
    "title",
    "task_type",
    "deadline",
    "difficulty",
    "importance",
    "estimated_hours",
    "completed",
    "priority_score"
]



def create_files_if_needed():

    os.makedirs(DATA_FOLDER, exist_ok=True)

    for filename, fields in [
        (SUBJECT_FILE, SUBJECT_FIELDS),
        (TASK_FILE, TASK_FIELDS)
    ]:

        if not os.path.exists(filename):

            with open(filename, "w", newline="", encoding="utf-8") as file:

                writer = csv.DictWriter(
                    file, fieldnames=fields
                )

                writer.writeheader()


def load_csv(filename):

    with open(filename, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        return list(reader)


def save_csv(filename, fields, records):

    with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file, fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(records)


def load_data():

    create_files_if_needed()

    subjects = load_csv(SUBJECT_FILE)
    tasks = load_csv(TASK_FILE)

    return subjects, tasks


def save_data(subjects, tasks):

    create_files_if_needed()

    save_csv(SUBJECT_FILE, SUBJECT_FIELDS, subjects)

    save_csv(TASK_FILE, TASK_FIELDS, tasks)
