# Student Management System

## Overview
A Python and MySQL-based application for managing student records.

## Features
- Add student records
- View all students
- Search students by ID
- Update student CGPA
- Delete student records
- Menu-driven interface
- Input validation
- Duplicate student ID handling

## Technologies Used
- Python
- MySQL
- MySQL Connector/Python

## Database Structure
Database: `student_management`

Table: `students`

| Column | Data Type |
|---|---|
| student_id | INT (Primary Key) |
| name | VARCHAR(100) |
| age | INT |
| branch | VARCHAR(50) |
| cgpa | DECIMAL(3,2) |

## How to Run
1. Install Python.
2. Install MySQL Server.
3. Create the database and students   table.
4. Configure your database connection.
5. Install the dependency:

```bash
pip install mysql-connector-python
```

6. Run:

```bash
python main.py
```
## Project Status
Currently under development

## Author
SHIVAJYOTHI MADASI
B.Tech CSE (AI & ML) Student