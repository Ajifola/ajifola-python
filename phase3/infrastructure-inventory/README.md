# Ajifola Infrastructure Inventory Manager

A Python-based command-line application for managing IT infrastructure server records. The application allows users to add, view, search, update, and delete server information while maintaining persistent storage in a JSON file.

## Project Overview

The Ajifola Infrastructure Inventory Manager was developed as a practical Python project to demonstrate programming logic, data structures, file handling, input validation, error handling, data persistence, and automated testing.

It provides a simple way to maintain server inventory records, including server names, IPv4 addresses, and operational status.

## Features

- **View Servers:** Display all registered servers.
- **Add Servers:** Register new servers with validated information.
- **Search Servers:** Find servers by name.
- **Update Servers:** Modify server IP addresses and operational status.
- **Delete Servers:** Remove server records.
- **Infrastructure Summary:** Display total, active, and offline server counts and availability percentage.
- **JSON Persistence:** Store inventory records in a JSON file.
- **Input Validation:** Reject empty fields, invalid IPv4 addresses, duplicate server names, and unsupported statuses.
- **Error Handling:** Handle missing, corrupted, or inaccessible inventory files.
- **Data Protection:** Restore previous inventory records when a save operation fails.
- **Atomic File Saving:** Write changes to a temporary file before replacing the original inventory file.
- **Safe Updates:** Avoid unnecessary saves when no changes have been made.
- **Reusable Display Logic:** Use a shared function to display server information consistently.
- **Safe Interruption:** Handle keyboard interruption (`Ctrl+C`) and exit cleanly.
- **Automated Testing:** Verify application behaviour using Python's built-in `unittest` framework.

## Technologies Used

- Python 3
- JSON
- `ipaddress`
- `pathlib`
- `os`
- `unittest`
- PowerShell
- Visual Studio Code
- Git and GitHub

## Project Structure

The infrastructure inventory application is located inside the Phase 3 directory of the main Python learning repository.

```text
ajifola-python/
│
└── phase3/
    │
    ├── lists.py
    ├── sets.py
    ├── dictionaries.py
    ├── nested_data.py
    │
    └── infrastructure-inventory/
        │
        ├── main.py
        ├── servers.json
        ├── README.md
        │
        └── tests/
            └── test_inventory.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ajifola/ajifola-python.git
```

### 2. Navigate to the project directory

```bash
cd ajifola-python/phase3/infrastructure-inventory
```

### 3. Run the application

```bash
python main.py
```

No external Python packages are required. The application uses Python's standard library.

## Running the Application

After starting the application, an interactive menu provides the following operations:

1. View all servers
2. Add a new server
3. Search for a server
4. Update server details
5. Delete a server
6. View infrastructure summary
7. Exit

Follow the on-screen prompts to manage your infrastructure inventory.

Use `Ctrl+C` to interrupt the application safely.

## Running the Tests

The project includes automated tests covering server operations, input validation, JSON loading, file-saving behaviour, and application controls.

Navigate to the project directory and execute:

```bash
python -m unittest discover -s tests -v
```

### Test Results

The application currently has **23 passing automated tests**.

The tests cover:

- IPv4 address validation.
- Server creation and input validation.
- Duplicate server rejection.
- Server searching, updating, and deletion.
- Invalid server status rejection.
- Updating a server without making changes.
- Menu input with surrounding whitespace.
- Safe handling of keyboard interruption.
- Missing inventory files.
- Corrupted JSON files.
- Inventory loading errors.
- Save failure recovery.
- Atomic file saving.

All 23 tests passed during the latest verified test run.

## Data Storage

Server records are stored in `servers.json`.

Example:

```json
[
    {
        "name": "Database Server",
        "ip": "192.168.1.25",
        "status": "Active"
    },
    {
        "name": "Monitoring Server",
        "ip": "192.168.1.30",
        "status": "Active"
    }
]
```

The application reads the inventory when it starts and saves changes to the JSON file.

If the inventory file is missing, the application starts with an empty inventory. If the file is corrupted or cannot be accessed, the application stops rather than risk overwriting the existing data.

## Data Protection and Reliability

The application includes several measures to protect inventory records:

- Validates user input before modifying records.
- Preserves existing records when an operation fails to save.
- Uses a temporary file when saving inventory changes.
- Flushes and synchronizes written data before replacing the original file.
- Cleans up temporary files after a failed save when possible.
- Avoids reporting a successful operation when saving fails.

These measures help reduce the risk of accidental data loss during normal application use.

## Learning Objectives

This project demonstrates practical application of:

- Python lists and dictionaries.
- Functions and modular programming.
- Conditional statements and loops.
- JSON file handling.
- Exception handling.
- Input validation.
- File and path management.
- Data persistence.
- Unit testing and test automation.
- Basic software reliability practices.

## Future Improvements

Possible future enhancements include:

- Server filtering by operational status.
- Exporting inventory reports.
- Logging application activities.
- Adding database integration.
- Developing a web-based infrastructure dashboard.

## Author

**Ajifola**

GitHub: https://github.com/Ajifola

Project Repository: https://github.com/Ajifola/ajifola-python

---

*Built as part of the Ajifola Python learning journey, with a focus on practical programming, infrastructure management, and software engineering fundamentals.*