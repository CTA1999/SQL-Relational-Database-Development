import sqlite3

conn = sqlite3.connect("SchoolDB.db")
cursor = conn.cursor()

cursor.execute('''
create table if not exists students(
    student_id integer primary key autoincrement,
    first_name text not null,
    last_name text not null,
    email text unique,
    major text,
    enrollment_year integer);
    ''')

cursor.execute('''
create table if not exists department(
    department_id integer primary key autoincrement,
    department_name text not null,
    office_location text);
    ''')

cursor.execute('''
create table if not exists professor(
    professor_id integer primary key autoincrement,
    first_name text not null,
    last_name text not null,
    email text unique,
    department_id integer,
    foreign key (department_id) references departments (department_id));
    ''')

cursor.execute('''
create table if not exists courses(
    course_id integer primary key autoincrement,
    course_code text not null unique,
    course_title text not null,
    credits integer not null,
    department_id integer,
    professor_id integer,
    foreign key (department_id) references departments (department_id),
    foreign key (professor_id) references professor (professor_id));
    ''')
cursor.execute('''drop table enrollments''')
cursor.execute('''
create table if not exists enrollments (
    enrollment_id integer primary key autoincrement,
    student_id integer not null,
    course_id integer not null,
    semester text not null,
    year text not null,
    status text not null,
    foreign key (student_id) references students(student_id),
    foreign key (course_id) references courses(course_id));
    ''')
cursor.execute('''drop table grades''')
cursor.execute('''CREATE TABLE IF NOT EXISTS grades (
    grade_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL,
    grade TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);'''
               )



conn.commit()
conn.close()






