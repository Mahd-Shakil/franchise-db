# Franchise Database Management GUI

This application provides a graphical user interface (GUI) for managing a franchise database. It allows users to perform CRUD (Create, Read, Update, Delete) operations on various tables such as Employees, Stores, Products, and Franchise Agreements.

## Requirements

- Python 3
- `tkinter` library
- `mysql-connector-python` library

## Installation

1.  **Python 3**: Ensure you have Python 3 installed on your system.

2.  **Tkinter**: `tkinter` is usually included with Python. If it's not, you can install it using your system's package manager.

    *   On macOS (using Homebrew):
        ```bash
        brew install python-tk
        ```

3.  **MySQL Connector**: Install the required Python library for connecting to the MySQL database.
    ```bash
    pip install mysql-connector-python
    ```

## How to Run the Program

1.  **Set up the database**:
    *   Make sure you have a MySQL server running.
    *   Execute the `create_franchiseDB.sql` script to create the database and tables.
    *   Execute the `populate_franchiseDB.sql` script to populate the tables with initial data.

### Update Database Credentials

Before running the application, you must update the database connection credentials in the `db_connector.py` file. Open this file and replace the placeholder values for `host`, `user`, and `password` with your MySQL server details.

For example:
```python
# Replace the placeholder values with your MySQL credentials
conn = mysql.connector.connect(
    host='your_database_host',
    user='your_mysql_username',
    password='your_mysql_password',
    database='franchise_db'
)
```

2.  **Run the application**:
    ```bash
    python3 main.py
    ```

## Known Issues

### Minor Bug: Window Not Responding

There is a minor known bug where the application window may occasionally become unresponsive. If you experience this, clicking on the top bar of the window usually resolves the issue and makes the application responsive again.
