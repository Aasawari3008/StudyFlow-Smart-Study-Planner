# Subject Management Module

def make_id(records, prefix, id_field):

    largest_number = 0

    for record in records:

        old_id = record.get(id_field, "")

        if old_id.startswith(prefix):

            try:
                number = int(old_id[len(prefix):])

                largest_number = max(
                    largest_number, number
                )

            except ValueError:
                pass

    return prefix + str(
        largest_number + 1
    ).zfill(3)


def get_number(prompt, minimum, maximum):

    while True:

        try:
            number = int(input(prompt))

            if minimum <= number <= maximum:
                return number

            print("Enter a number between 1 and 5.")

        except ValueError:
            print("Please enter a valid number.")


def list_subjects(subjects):

    print("\n--- SUBJECT LIST ---")

    if not subjects:
        print("No subjects added yet.")
        return

    for subject in subjects:

        print(
            subject["subject_id"],
            subject["name"],
            "Difficulty:",
            subject["difficulty"]
        )


def add_subject(subjects):

    print("\n--- ADD SUBJECT ---")

    name = input("Enter subject name: ").strip()

    if not name:
        print("Subject name cannot be empty.")
        return

    for subject in subjects:

        if subject["name"].lower() == name.lower():
            print("Subject already exists.")
            return

    difficulty = get_number(
        "Enter difficulty (1-5): ", 1, 5
    )

    subject_id = make_id(
        subjects, "S", "subject_id"
    )

    subjects.append({

        "subject_id": subject_id,
        "name": name,
        "difficulty": str(difficulty)

    })

    print("Subject added successfully!")


def update_subject(subjects):

    list_subjects(subjects)

    subject_id = input(
        "Enter Subject ID to update: "
    ).strip().upper()

    for subject in subjects:

        if subject["subject_id"] == subject_id:

            new_name = input(
                "Enter new name (Enter to keep current): "
            ).strip()

            if new_name:
                subject["name"] = new_name

            subject["difficulty"] = str(
                get_number("New difficulty (1-5): ", 1, 5)
            )

            print("Subject updated!")
            return

    print("Subject ID not found.")


def delete_subject(subjects, tasks):

    list_subjects(subjects)

    subject_id = input(
        "Enter Subject ID to delete: "
    ).strip().upper()

    for subject in subjects:

        if subject["subject_id"] == subject_id:

            linked_tasks = [
                task for task in tasks
                if task["subject_id"] == subject_id
            ]

            if linked_tasks:

                print("Delete or reassign linked tasks first.")
                return

            confirm = input(
                "Are you sure? (y/n): "
            ).lower()

            if confirm == "y":

                subjects.remove(subject)

                print("Subject deleted!")

            return

    print("Subject ID not found.")


def manage_subjects(subjects, tasks):

    while True:

        print("\n===== SUBJECT MANAGEMENT =====")

        print("1. Add Subject")
        print("2. View Subjects")
        print("3. Update Subject")
        print("4. Delete Subject")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_subject(subjects)

        elif choice == "2":
            list_subjects(subjects)

        elif choice == "3":
            update_subject(subjects)

        elif choice == "4":
            delete_subject(subjects, tasks)

        elif choice == "5":
            break

        else:
            print("Invalid choice.")
