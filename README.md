
# Campus Event Management System

A Python-based command-line application for managing campus events, student registrations, and attendance tracking. The system allows organizers to create events, manage participants, monitor available seats, and generate event statistics while storing data persistently in a JSON file.

## Features

- **Create Events:** Create events with unique IDs, titles, dates, capacities, and organizer information.
- **View All Events:** Display all available events, registered students, and remaining seats.
- **Student Registration:** Register students for existing events using their unique student IDs.
- **View Participants:** Display registered students, departments, registration dates, and attendance status.
- **Cancel Registration:** Cancel student registrations before attendance is recorded.
- **Attendance Tracking:** Mark registered students as present.
- **Event Statistics:** View total registrations, attendance, available seats, and participation statistics.
- **Data Persistence:** Automatically save and load event information using JSON.
- **Input Validation:** Handle invalid dates, duplicate IDs, empty inputs, and invalid capacity values.
- **Safe File Saving:** Use temporary files and `os.replace()` to reduce the risk of data loss during saving.

## Technologies Used

- Python 3
- JSON
- `datetime` module
- `os` module

## Project Structure

```text
Campus-Event-Management/
│
├── main.py
├── events.json
└── README.md
```

- `main.py` - Contains the main application and all its functions.
- `events.json` - Stores event and student registration information.
- `README.md` - Project documentation.

**Note:** The `events.json` file is automatically created when the application saves data for the first time.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/dynamite7551/Campus-Event-Management.git
```

### 2. Navigate to the Project Directory

```bash
cd Campus-Event-Management
```

### 3. Run the Application

```bash
python main.py
```

No external libraries are required. The project uses Python's built-in modules.

## How to Use

After running the application, an interactive menu will appear:

```text
==========================
CAMPUS EVENT MANAGEMENT
==========================

1. Create event
2. View all events
3. Register student
4. View participants
5. Cancel registration
6. Mark attendance
7. View event statistics
8. Save and exit

Please choose an option:
```

Choose an option by entering its corresponding number.

### Example Workflow

1. Create a new campus event.
2. View all available events.
3. Register students using their student IDs.
4. View registered participants.
5. Mark student attendance.
6. Check event statistics.
7. Save your data and exit.

## Data Storage

The application stores information in a JSON file named `events.json`.

Each event contains:

- Event ID
- Event title
- Event date
- Maximum capacity
- Organizer name
- Student registrations

Each student registration contains:

- Student ID
- Student name
- Department
- Registration date
- Attendance status

This structure allows the application to retrieve and update previously saved information.

## Learning Objectives

This project was developed to practice and strengthen fundamental Python programming concepts, including:

- Functions and modular programming
- Dictionaries and nested data structures
- Loops and conditional statements
- Input validation and exception handling
- File handling
- JSON serialization and deserialization
- Date and time operations
- Data management and application logic

## Future Improvements

Potential improvements for future versions include:

- Graphical User Interface (GUI).
- Database integration using SQLite.
- User authentication and role-based access.
- Event editing and deletion.
- Search and filtering functionality.
- Exporting participant lists and reports.
- Web-based event management system.

## Developer

**Ephrem Feleke**

Computer Science Student | Python Developer

GitHub: [@dynamite7551](https://github.com/dynamite7551)

---

*Built as a Python programming project to explore practical software development and problem-solving.*
 


