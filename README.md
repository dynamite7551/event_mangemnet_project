#  Campus Event Management System

A Python-based, command-line application designed to manage campus events, student registrations, and attendance tracking. The system allows organizers to create events, manage participants, monitor available seats, and generate event statistics while storing data persistently in a JSON file.

 # Project Overview

The Campus Event Management System simplifies the process of organizing and managing university events. It provides a structured way to handle event information and student participation through a simple interactive command-line interface.

The application uses Python dictionaries for data management and JSON for persistent storage, ensuring that event information remains available even after the program is closed.

  #Features

Create Events: Create new campus events with unique IDs, titles, dates, capacities, and organizer information.

View All Events: Display all available events, registered students, and remaining seats.

Student Registration: Register students for existing events using their unique student IDs.

View Participants: Display registered students, their departments, registration dates, and attendance status.

Cancel Registration: Remove student registrations when attendance has not yet been recorded.

Attendance Tracking: Mark registered students as present.

Event Statistics: View registration numbers, attendance records, available seats, and remaining capacity.

Data Persistence: Automatically save and load event information using JSON.

Input Validation: Handle invalid dates, duplicate IDs, empty inputs, and invalid capacity values.

Safe File Saving: Use temporary files and os.replace() to reduce the risk of losing existing data during saving.

 # Technologies Used

TechnologyPurposePython 3Main programming languageJSONData storagedatetimeEvent date validation and registration datesosFile management and safe data replacement 

  #Project Structure

Campus-Event-Management/ │ ├── main.py # Main application ├── events.json # Automatically generated data file └── README.md # Project documentation 

Note: events.json is created automatically when the application saves event information for the first time.

  #Installation and Setup

1. Clone the Repository

git clone https://github.com/YOUR-USERNAME/Campus-Event-Management.git 

2. Navigate to the Project Directory

cd Campus-Event-Management 

3. Run the Application

python main.py 

No external Python packages are required. The project uses Python's built-in libraries.

  #How to Use

After running the application, an interactive menu will appear:

========================== CAMPUS EVENT MANAGEMENT ========================== 1. Create event 2. View all events 3. Register student 4. View participants 5. Cancel registration 6. Mark attendance 7. View event statistics 8. Save and exit Please choose an option: 

Select an option by entering its corresponding number.

Example Workflow

Create a new campus event.

View all available events.

Register students using their student IDs.

View the list of registered participants.

Mark student attendance when the event takes place.

Check event statistics to monitor participation.

Save your data and exit.

# Data Storage

The application stores information in events.json.

Each event contains:

Event title

Event date

Maximum capacity

Organizer name

Student registrations

Each student registration contains:

Student ID

Student name

Department

Registration date

Attendance status

This structure makes it possible to retrieve and update event information without losing previously saved records.

  #Learning Objectives

This project was developed to practice and strengthen fundamental Python programming concepts, including:

Functions and modular programming

Dictionaries and nested data structures

Loops and conditional statements

Input validation and exception handling

File handling

JSON serialization and deserialization

Date and time operations

Data management and application logic

   #Future Improvements

Potential improvements for future versions include:

Graphical user interface (GUI).

Database integration using SQLite.

User authentication and role-based access.

Event editing and deletion.

Search and filter functionality.

Exporting participant lists and reports.

Web-based event management system.

  #Developer

Ephrem Feleke

Computer Science Student | Python Developer

GitHub: @dynamite7551

Built as a Python programming project to explore practical software development and problem-solving.


