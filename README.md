# Expense Management System

A Python and MySQL-based application for managing personal expenses.

## Features
- User registration and login
- Add new expenses
- View expense records
- Update existing expenses
- Delete expenses
- Search expenses by name
- Calculate total spending using SQL aggregation
- Store expenses by category and date

## Technologies Used
- Python
- MySQL
- MySQL Connector/Python

## Requirements
- Python 3.12 or compatible version
- MySQL Server
- MySQL Connector/Python

## Installation

1. Clone this repository:
   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project folder:
   ```bash
   cd Expense-Management
   ```

3. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```

4. Activate the environment on Windows:
   ```powershell
   .venv\Scripts\activate
   ```

5. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Database Setup

1. Install and start MySQL Server.
2. Create a database named `expense_management`.
3. Create the required tables using the SQL setup script.
4. Configure your own database credentials using environment variables.

## Run the Project

```bash
python main.py
```

## Author

Anushka Pant :D