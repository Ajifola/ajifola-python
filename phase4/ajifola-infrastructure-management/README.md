# Ajifola Infrastructure Management System

A Python-based command-line application for managing server infrastructure, validating IP addresses, monitoring server status, maintaining persistent records, and creating data backups.

## Overview

The **Ajifola Infrastructure Management System** is a practical infrastructure administration tool built with Python.

It provides a structured way to manage server records and perform basic server lifecycle operations through an interactive command-line interface.

The application uses Object-Oriented Programming (OOP), JSON-based data persistence, modular architecture, exception handling, and automated testing.

## Features

- **Server Management (CRUD):** Add, view, search, update, and delete server records.
- **IP Address Validation:** Validate IPv4 and IPv6 addresses using Python's `ipaddress` module.
- **Duplicate Prevention:** Prevent duplicate server names using case-insensitive comparison.
- **Server Lifecycle Management:** Start and stop servers while tracking their status.
- **Persistent Storage:** Save and retrieve server records using JSON.
- **Automated Backups:** Create timestamped backups of server data.
- **Error Handling:** Handle invalid input, missing records, and file-related errors.
- **Automated Testing:** Verify application functionality using pytest.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.15 | Core programming language |
| JSON | Data persistence |
| pytest 9.2.0 | Automated testing |
| Git and GitHub | Version control and project hosting |

The application primarily uses Python's standard library.

## Project Structure

```text
ajifola-infrastructure-management/
│
├── backups/
│
├── data/
│   └── servers.json
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── manager.py
│   ├── server.py
│   └── storage.py
│
├── tests/
│   ├── __init__.py
│   ├── test_manager.py
│   ├── test_server.py
│   └── test_storage.py
│
├── README.md
└── requirements.txt
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Ajifola/ajifola-python.git
```

### 2. Navigate to the project directory

```bash
cd ajifola-python/phase4/ajifola-infrastructure-management
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the Application

From the project root directory, execute:

```bash
python -m src.main
```

The application presents an interactive menu with the following operations:

1. Add Server
2. List Servers
3. Find Server
4. Update Server IP
5. Delete Server
6. Start Server
7. Stop Server
8. Create Backup
9. Exit

## Running Tests

The project includes automated tests for its server, manager, and storage components.

Run the complete test suite:

```bash
python -m pytest -v
```

## Data Storage and Backups

Server records are stored in:

```text
data/servers.json
```

Backups are automatically created in:

```text
backups/
```

Each backup uses a timestamped filename to help distinguish previous versions of the server records.

## Architecture

The application separates its responsibilities into three main components:

- **Server (`server.py`):** Defines server objects, validates IP addresses, and manages individual server states.
- **Server Manager (`manager.py`):** Coordinates server operations, searches, updates, deletion, and persistence.
- **Server Storage (`storage.py`):** Handles JSON file operations and backup creation.

The command-line interface in `main.py` connects these components into one interactive application.

## Learning Outcomes

This project demonstrates practical application of:

- Object-Oriented Programming and encapsulation.
- Classes, objects, and methods.
- Input validation and exception handling.
- JSON file handling and persistent storage.
- Python modules and package organization.
- Automated testing with pytest.
- Building maintainable command-line applications.

## Project Status

**Phase 4 Practical Project — Completed Implementation and Testing**

- [x] Application architecture
- [x] Server CRUD operations
- [x] IP address validation
- [x] Server lifecycle operations
- [x] JSON persistence
- [x] Automated backups
- [x] Exception handling
- [x] Automated tests (23 passing)

## Author

**Ajifola**

GitHub: [https://github.com/Ajifola](https://github.com/Ajifola)

---

*Built as part of the Ajifola Python learning and practical engineering journey.*