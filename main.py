
# SMART STUDY PLANNER
# Main Program

from storage import load_data, save_data
from subjects import manage_subjects
from tasks import manage_tasks
from scheduler import generate_schedule
from reports import show_reports


# Display Main Menu
def show_main_menu():

    print("\n" + "=" * 40)
    print("          SMART STUDY PLANNER")
    print("=" * 40)

    print("1. Manage Subjects")
    print("2. Manage Tasks")
    print("3. Generate Study Schedule")
    print("4. View Progress and Reports")
    print("5. Exit")

    print("=" * 40)


# Main Function
def main():

    # Load saved subjects and tasks
    subjects, tasks = load_data()

    print("\nWelcome to Smart Study Planner!")

    while True:

        show_main_menu()

        choice = input(
            "Enter your choice (1-5): "
        ).strip()

        # Option 1: Manage Subjects
        if choice == "1":

            manage_subjects(subjects, tasks)

            save_data(subjects, tasks)

        # Option 2: Manage Tasks
        elif choice == "2":

            manage_tasks(tasks, subjects)

            save_data(subjects, tasks)

        # Option 3: Generate Study Schedule
        elif choice == "3":

            generate_schedule(tasks)

        # Option 4: View Progress and Reports
        elif choice == "4":

            show_reports(subjects, tasks)

        # Option 5: Exit
        elif choice == "5":

            save_data(subjects, tasks)

            print("\nAll data saved successfully!")

            print("Thank you for using Smart Study Planner.")

            print("Program closed.")

            break

        else:

            print("Invalid choice! Please enter 1 to 5.")


# Program Execution
if __name__ == "__main__":

    main()
