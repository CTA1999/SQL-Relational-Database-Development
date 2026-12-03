# SQL-Relational-Database-Development

# School Database Management and Analytics

## Project Overview

This project demonstrates the design and development of a relational database management system using SQLite3, SQL, and Python. The database simulates a university's academic information system by managing student, professor, department, course, enrollment, and grade data.

The project focuses on relational database design, automated data ingestion, data transformation, data integrity, and academic performance analysis.

## Project Objectives

- Design and develop a relational database.
- Establish relationships between multiple tables using primary and foreign keys.
- Automate data ingestion and database population using Python.
- Generate synthetic academic datasets.
- Retrieve, manipulate, and update records using SQL queries.
- Calculate academic performance metrics.
- Apply business rules to manage student enrollment and academic standing.

## Technologies Used

- Python
- SQL
- SQLite3
- Pandas
- NumPy
- Random
- Git/GitHub

## Database Structure

The database consists of six interconnected tables:

| Table | Description |
|---|---|
| students | Stores student information, majors, and enrollment years. |
| department | Stores academic departments and office locations. |
| professor | Stores professor information and department assignments. |
| courses | Stores course information, credits, departments, and assigned professors. |
| enrollments | Tracks student course enrollments, semesters, and enrollment statuses. |
| grades | Stores student grades for individual courses. |

## Database Relationships

- Each department can have multiple professors.
- Each department can offer multiple courses.
- Each professor can teach multiple courses.
- Each student can enroll in multiple courses.
- Each course can have multiple students.
- Grades are associated with students and courses.

## Project Workflow

### 1. Database Design

Created a relational database using SQLite3 and SQL. Defined table structures, primary keys, foreign keys, and constraints to support structured data storage and data integrity.

### 2. Data Ingestion and Transformation

Imported first-name and last-name datasets from CSV files using Pandas.

Transformed the source data to generate:

- Student and professor email addresses
- Academic majors
- Department assignments
- Course codes
- Enrollment records
- Academic grades

### 3. Automated Database Population

Developed Python functions to automate the population of database tables.

Used NumPy and Random to generate synthetic academic records. Implemented parameterized SQL queries and batch insertion to populate the database.

Random seeds were established to support reproducibility.

### 4. SQL Queries and Data Manipulation

Used SQL commands and techniques including:

- CREATE TABLE
- SELECT
- INSERT INTO
- UPDATE
- DELETE
- WHERE
- EXISTS
- Subqueries
- Parameterized queries
- Primary and foreign keys
- UNIQUE and NOT NULL constraints

### 5. Academic Performance Analysis

Developed Python functions to retrieve student grades, calculate GPA, and determine academic standing.

The academic standing classifications are:

| GPA | Academic Standing |
|---|---|
| Below 2.0 | Probation |
| 2.0 to below 3.0 | Good |
| 3.0 and above | Honors |

### 6. Automated Business Logic

Implemented a SQL subquery to update enrollment statuses based on student grades.

Students receiving an F in a course have the corresponding enrollment status updated to "Dropped" under the project's simulated academic rules.

## Project Structure

```text
School-Database/
│
├── SchoolDB-tables.py
├── SchoolDB-populate.py
├── firstNames.csv
├── lastNames.csv
├── SchoolDB.db
└── README.md
```

| File | Description |
|---|---|
| SchoolDB-tables.py | Defines the relational database schema. |
| SchoolDB-populate.py | Generates, transforms, and inserts data into the database. |
| firstNames.csv | Source dataset containing first names. |
| lastNames.csv | Source dataset containing last names. |
| SchoolDB.db | Generated SQLite database. |
| README.md | Project documentation. |

## Installation and Setup

### 1. Install dependencies

```bash
pip install pandas numpy
```

SQLite3 and Random are included in Python's standard library.

### 2. Prepare the source data

Place the firstNames.csv and lastNames.csv files in the project directory.

### 3. Create the database

```bash
python SchoolDB-tables.py
```

### 4. Populate the database

```bash
python SchoolDB-populate.py
```

The table creation script requires minor corrections before it can run reliably against a new database.

## Skills Demonstrated

- Relational database design
- SQL programming
- Data ingestion and transformation
- Database management
- Automated data workflows
- Synthetic data generation
- Data integrity constraints
- Metric calculation
- Business logic implementation
- Analytical problem-solving



## Conclusion

This project demonstrates how Python and SQL can be integrated to design relational databases, automate data processing, manage structured datasets, and generate meaningful performance metrics.

The skills demonstrated in this project are transferable to data analytics, business intelligence, operational reporting, inventory management, and data engineering applications.
