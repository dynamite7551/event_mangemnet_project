import json
import datetime
import os

# =================================
#       CAMPUS EVENT MANAGEMENT
# =================================


# 1. VIEW ALL EVENTS
def view_all_events(events):
    """Display all available events."""

    if not events:
        print("There are no events available.")
        return

    print("\n========== ALL EVENTS ==========")

    for event_id, event in events.items():
        total_registered = len(event["registrations"])

        print("--------------------------------")
        print("Event ID:", event_id)
        print("Title:", event["title"])
        print("Date:", event["date"])
        print("Capacity:", event["capacity"])
        print("Organizer:", event["organizer"])
        print("Registered students:", total_registered)
        print("Available seats:", event["capacity"] - total_registered)

    print("================================")


# 2. CREATE NEW EVENT
def create_new_event(events):
    """Create a new campus event."""

    event_id = input("Enter an event ID: ").strip()

    if not event_id:
        print("Event ID cannot be empty.")
        return

    if event_id in events:
        print("The event ID already exists.")
        return

    title = input("Enter event title: ").strip()

    if not title:
        print("Event title cannot be empty.")
        return

    # Validate event date
    day = input("Enter event date (YYYY-MM-DD): ").strip()

    try:
        date = datetime.date.fromisoformat(day)
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD.")
        return

    today = datetime.date.today()

    if date < today:
        print("You cannot create an event in the past.")
        return

    remaining_days = (date - today).days

    if remaining_days > 0:
        print("There are", remaining_days, "days remaining.")
    else:
        print("The event is scheduled for today.")

    # Validate capacity
    try:
        capacity = int(input("How many people can attend? "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if capacity <= 0:
        print("Capacity must be greater than zero.")
        return

    organizer = input("Who is organizing the event? ").strip()

    if not organizer:
        print("Organizer name cannot be empty.")
        return

    # Store event information
    new_event = {
        "title": title,
        "date": date.isoformat(),
        "capacity": capacity,
        "organizer": organizer,
        "registrations": {}
    }

    events[event_id] = new_event

    if save(events):
        print("Event created successfully!")


# 3. REGISTER STUDENT
def register_student(event_id, events):
    """Register a student for an existing event."""

    if event_id not in events:
        print("Incorrect event ID.")
        return

    event = events[event_id]

    # Prevent registration for past events
    event_date = datetime.date.fromisoformat(event["date"])

    if event_date < datetime.date.today():
        print("Registration is closed. This event has passed.")
        return

    student_id = input("Enter student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    registrations = event["registrations"]

    # Check duplicate registration
    if student_id in registrations:
        print("This student is already registered!")
        return

    # Check event capacity
    if len(registrations) >= event["capacity"]:
        print("Registration is not allowed. The event is full!")
        return

    name = input("Enter student's name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    department = input("Enter student's department: ").strip()

    if not department:
        print("Department cannot be empty.")
        return

    # Store registration information
    new_registration = {
        "name": name,
        "date": datetime.date.today().isoformat(),
        "department": department,
        "attendance": False
    }

    registrations[student_id] = new_registration

    if save(events):
        print("Student successfully registered!")
        print("Thank you for your registration.")


# 4. VIEW PARTICIPANTS
def view_participants(event_id, events):
    """Display all registered participants in an event."""

    if event_id not in events:
        print("The event ID is incorrect!")
        return

    participants = events[event_id]["registrations"]

    if not participants:
        print("No students have registered yet.")
        return

    print("\n========== EVENT PARTICIPANTS ==========")

    for student_id, student in participants.items():
        print("--------------------------------")
        print("Student ID:", student_id)
        print("Name:", student["name"])
        print("Department:", student["department"])
        print("Registration date:", student["date"])
        print("Attendance:", student["attendance"])

    print("========================================")


# 5. CANCEL REGISTRATION
def cancel_registration(event_id, events):
    """Cancel a student's registration."""

    if event_id not in events:
        print("The event ID you entered is incorrect.")
        return

    student_id = input("Enter the student ID to remove: ").strip()

    registrations = events[event_id]["registrations"]

    if student_id not in registrations:
        print("Unknown student ID.")
        return

    # Prevent cancellation after attendance
    if registrations[student_id]["attendance"]:
        print("This student has already attended. Registration cannot be cancelled.")
        return

    del registrations[student_id]

    if save(events):
        print("Registration cancelled successfully!")


# 6. MARK ATTENDANCE
def mark_attendance(event_id, events):
    """Mark a registered student's attendance."""

    if event_id not in events:
        print("The event ID you entered is incorrect.")
        return

    student_id = input("Enter the student ID: ").strip()

    registrations = events[event_id]["registrations"]

    if student_id not in registrations:
        print("Unknown student ID.")
        return

    if registrations[student_id]["attendance"]:
        print("This student is already marked present.")
        return

    registrations[student_id]["attendance"] = True

    if save(events):
        print("Attendance marked successfully!")


# 7. VIEW EVENT STATISTICS
def view_event_statistics(event_id, events):
    """Display registration and attendance statistics."""

    if event_id not in events:
        print("Event does not exist!")
        return

    event = events[event_id]
    registrations = event["registrations"]

    total_registered = len(registrations)
    capacity = event["capacity"]
    available_seats = capacity - total_registered

    total_attended = sum(
        1 for student in registrations.values()
        if student["attendance"]
    )

    print("\n========== EVENT STATISTICS ==========")
    print("Event:", event["title"])
    print("Capacity:", capacity)
    print("Registered:", total_registered)
    print("Available seats:", available_seats)
    print("Students attended:", total_attended)
    print("Students not attended:", total_registered - total_attended)

    if available_seats > 0:
        print("Registration is still open.")
    else:
        print("The event is full.")

    print("======================================")


# 8. SAVE DATA
def save(events):
    """Save event information safely to a JSON file."""

    filename = "events.json"
    temp_filename = filename + ".tmp"

    try:
        with open(temp_filename, "w") as f:
            json.dump(events, f, indent=4)

        # Replace the old file only after writing succeeds
        os.replace(temp_filename, filename)

        return True

    except (OSError, TypeError) as e:
        print("Error saving events:", e)

        # Clean up temporary file if possible
        try:
            if os.path.exists(temp_filename):
                os.remove(temp_filename)
        except OSError:
            pass

        return False


# 9. LOAD DATA
def load():
    """Load event information from a JSON file."""

    filename = "events.json"

    try:
        with open(filename, "r") as f:
            events = json.load(f)

        if not isinstance(events, dict):
            print("Error: Event data must be a dictionary.")
            return None

        print("Events loaded successfully!")
        return events

    except FileNotFoundError:
        print("No saved events found. Starting with an empty system.")
        return {}

    except json.JSONDecodeError:
        print("Error: The JSON file contains invalid data.")
        print("Please repair or restore the file before continuing.")
        return None

    except OSError as e:
        print("File error:", e)
        return None


# 10. MAIN PROGRAM
def main():
    """Run the Campus Event Management System."""

    events = load()

    # Stop if existing data cannot be loaded safely
    if events is None:
        print("System cannot start because data could not be loaded.")
        return

    while True:

        print("\n==========================")
        print("CAMPUS EVENT MANAGEMENT")
        print("==========================")

        print(
            "1. Create event\n"
            "2. View all events\n"
            "3. Register student\n"
            "4. View participants\n"
            "5. Cancel registration\n"
            "6. Mark attendance\n"
            "7. View event statistics\n"
            "8. Save and exit\n"
        )

        try:
            choice = int(input("Please choose an option: "))

        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        if choice == 1:
            create_new_event(events)

        elif choice == 2:
            view_all_events(events)

        elif choice == 3:
            event_id = input("Enter event ID: ").strip()
            register_student(event_id, events)

        elif choice == 4:
            event_id = input("Enter event ID: ").strip()
            view_participants(event_id, events)

        elif choice == 5:
            event_id = input("Enter event ID: ").strip()
            cancel_registration(event_id, events)

        elif choice == 6:
            event_id = input("Enter event ID: ").strip()
            mark_attendance(event_id, events)

        elif choice == 7:
            event_id = input("Enter event ID: ").strip()
            view_event_statistics(event_id, events)

        elif choice == 8:
            if save(events):
                print("Thank you for using Campus Event Management!")
                break

            print("Your data was not saved. Please try again.")

        else:
            print("Invalid choice! Please select between 1 and 8.")


# Execute the program
if __name__ == "__main__":
    main()
