import sqlite3
import pandas as pd
import random
import numpy as np

np.random.seed(42)
random.seed(42)

df = pd.read_csv('firstNames.csv', header=None, names=['firstName'])
lastName = pd.read_csv('lastNames.csv')

df['lastName'] = lastName

df['firstName'] = df['firstName'].astype(str)
df['lastName'] = df['lastName'].astype(str)


#-----------------------Populate Student Table---------------------------
def populate_students_table(df,db_path="SchoolDB.db"):

    df['email'] = df.apply(lambda r: f"{str(r.firstName).lower()}.{str(r.lastName).lower()}@school.edu", axis = 1)

    majors = ["Computer Science", "Mathematics", "Physics", "Biology", "Chemistry",
        "Psychology", "Economics", "Business", "English", "History"]
    df["major"] = df.apply(lambda r: random.choice(majors), axis = 1)

    df["enrollment_year"] = df.apply(lambda r: 2025, axis = 1)


    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='students'")

    for i, row in df.iterrows():
        cursor.execute('''
        INSERT INTO students (first_name, last_name, email, major, enrollment_year)
        VALUES (?,?,?,?,?)
        ''', (row.firstName, row.lastName, row.email, row.major,row.enrollment_year))
    conn.commit()
    conn.close()


populate_students_table(df)

#conn = sqlite3.connect("SchoolDB.db")
#cursor = conn.cursor()
#cursor.execute('''
#SELECT * FROM students''')
#rows = cursor.fetchall()
#print('Students Table')
#for row in rows:
#    print(row)





#-------------------populate department ID--------------------------
def populate_department_table(db_path="SchoolDB.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM department")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='department'")

    departments = [
        ("Computer Science", "Building A"),
        ("Mathematics", "Building B"),
        ("Physics", "Building C"),
        ("Biology", "Building D"),
        ("Chemistry", "Building E"),
        ("Psychology", "Building F"),
        ("Economics", "Building G"),
        ("Business", "Building H"),
        ("English", "Building I"),
        ("History", "Building J")
    ]

    for dname, location in departments:
        cursor.execute('''
            INSERT INTO department (department_name, office_location)
            VALUES (?, ?)
        ''', (dname, location))
    conn.commit()
    conn.close()


populate_department_table()

#conn = sqlite3.connect("SchoolDB.db")
#cursor = conn.cursor()
#cursor.execute('''
#SELECT * FROM department''')
#rows = cursor.fetchall()
#print('Department Table')
#for row in rows:
#    print(row)




#-----------------Populate Professors---------------------------
def populate_professor_table(db_path="SchoolDB.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM professor")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='professor'")


    cursor.execute("SELECT department_id, department_name FROM department")
    rows = cursor.fetchall()

    department_map = {name: dep_id for dep_id, name in rows}

    departments = list(department_map.keys())

    num_professors = 20

    base_professors = pd.DataFrame({
        "major": departments
    })

    remaining = num_professors - len(departments)

    extra_professors = pd.DataFrame({
        "major": np.random.choice(departments, remaining)
    })

    professor_df= pd.concat([base_professors, extra_professors], ignore_index=True)

    professor_df["first_name"] = np.random.choice(df['firstName'].dropna().values, num_professors)
    professor_df["last_name"] = np.random.choice(df['lastName'].dropna().values, num_professors)


    professor_df["email"] = professor_df.apply(
        lambda r: f"{r.first_name.lower()}.{r.last_name.lower()}@school.edu",
        axis=1
    )

    professor_df["department_id"] = professor_df["major"].map(department_map)


    for i, row in professor_df.iterrows():
        cursor.execute('''
            INSERT INTO professor (first_name, last_name, email, department_id)
            VALUES (?, ?, ?, ?)
        ''', (row.first_name, row.last_name, row.email, row.department_id))
    conn.commit()
    conn.close()


populate_professor_table()


#conn = sqlite3.connect("SchoolDB.db")
#cursor = conn.cursor()
#print('Professor Table')
#cursor.execute('''
#SELECT * FROM professor''')
#rows = cursor.fetchall()
#for row in rows:
#    print (row)



#-------------------------Populate Courses-------------------------------
def populate_courses_table(db_path="SchoolDB.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM courses")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='courses'")



    cursor.execute("SELECT department_id, department_name FROM department")
    dept_rows = cursor.fetchall()
    dept_df = pd.DataFrame(dept_rows, columns=["department_id", "department_name"])

    cursor.execute("SELECT professor_id, department_id, first_name, last_name FROM professor")
    prof_rows = cursor.fetchall()
    prof_df = pd.DataFrame(
        prof_rows,
        columns=["professor_id", "department_id", "first_name", "last_name"]
    )

    prof_df["professor_id"] = prof_df["professor_id"].astype(int)
    prof_df["department_id"] = prof_df["department_id"].astype(int)


    num_courses_per_dept = 3

    course_list = []

    for _, dept in dept_df.iterrows():
        dept_id = dept["department_id"]
        dept_name = dept["department_name"]

        # Professors *in this department only*
        prof_choices = prof_df[prof_df["department_id"] == dept_id]

        if len(prof_choices) == 0:
            print(f"⚠ Warning: No professors in department '{dept_name}'. Skipping.")
            continue

        for i in range(num_courses_per_dept):

            professor_id = int(np.random.choice(prof_choices["professor_id"].values))

            # generate course code
            prefix = dept_name[:3].upper()
            used_codes = set()
            while True:
                code = f"{prefix}{np.random.randint(100, 500)}"
                if code not in used_codes:
                    used_codes.add(code)
                    break
            course_code = code

            # generate title
            course_title = f"Intro to {dept_name}"

            # credits 2–3
            credits = np.random.randint(2, 4)

            # Save tuple
            course_list.append((course_code, course_title, credits, dept_id, professor_id))




    for course in course_list:
        cursor.execute('''
        INSERT INTO courses (course_code, course_title, credits, department_id, professor_id)
        VALUES (?,?,?,?,?)''',
                       course)
    conn.commit()
    conn.close()

populate_courses_table()

conn = sqlite3.connect("SchoolDB.db")
cursor = conn.cursor()
cursor.execute('''
    SELECT c.course_id,
           c.course_code,
           c.course_title,
           c.credits,
           c.department_id,
           c.professor_id
    FROM courses c
''')


print('Courses Table')
rows = cursor.fetchall()
for r in rows:
    print(r)


#---------------------------Populate Enrollment Table-------------------------
def populate_enrollment_table(db_path="SchoolDB.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM enrollments")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='enrollments'")



    cursor.execute("SELECT student_id FROM students")
    student_ids = [row[0] for row in cursor.fetchall()]

    cursor.execute("SELECT course_id FROM courses")
    course_ids = [row[0] for row in cursor.fetchall()]

    semesters = ["Fall", "Spring", "Summer"]
    years = ['2026']
    status = ['active']

    num_courses_per_student = 3
    enrollment_data = []

    for student in student_ids:
        chosen_courses = random.sample(course_ids, num_courses_per_student)
        for course in chosen_courses:
            enrollment_data.append(
                (student, course, random.choice(semesters), random.choice(years), random.choice(status))
            )
    cursor.executemany(
        "INSERT INTO enrollments (student_id, course_id, semester, year, status) VALUES (?,?,?,?,?)",
        enrollment_data
    )

    conn.commit()
    conn.close()

populate_enrollment_table()

#conn = sqlite3.connect("SchoolDB.db")
#cursor = conn.cursor()
#print('enrollment table')
#cursor.execute("SELECT * FROM enrollments")
#for row in cursor.fetchall():
    #print(row)

#------------------------ Populate Grades Table ----------------------
def populate_grades_table(db_path="SchoolDB.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM grades")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='grades'")


    grade_scale = ["A", "B", "C", "D", "F"]
    probabilities = [0.35, 0.35, 0.2, 0.07, 0.03]

    cursor.execute("SELECT student_id, course_id FROM enrollments")
    enrollments = cursor.fetchall()

    grades_data = []
    for (student_id, course_id) in enrollments:
        grade = np.random.choice(grade_scale, p=probabilities)
        grades_data.append((student_id, course_id, grade))

    cursor.executemany(
        "INSERT INTO grades (student_id, course_id, grade) VALUES (?, ?, ?)",
        grades_data
    )
    conn.commit()
    conn.close()



populate_grades_table()

conn = sqlite3.connect("SchoolDB.db")
cursor = conn.cursor()
cursor.execute('''select * from grades''')
rows = cursor.fetchall()
print("grades table")
for row in rows:
    print(row)

#------------------Update enrollments table --------------------------
def update_enrollments_status(db_path="SchoolDB.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute('''UPDATE enrollments
    SET status = 'Dropped'
    WHERE EXISTS (
        SELECT 1 
        FROM grades g
        WHERE g.student_id = enrollments.student_id
          AND g.course_id = enrollments.course_id
          AND g.grade = 'F'
    );
    ''')
    conn.commit()
    conn.close()

update_enrollments_status()


conn = sqlite3.connect("SchoolDB.db")
cursor = conn.cursor()
cursor.execute('''select * from enrollments''')
rows = cursor.fetchall()
print("updated enrollment table")
for row in rows:
    print(row)

#-----------------Logic Functions----------------------
def calculate_gpa(student_id, db="SchoolDB.db"):
    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT grade FROM grades WHERE student_id = ?
    """, (student_id,))
    grades = [row[0] for row in cursor.fetchall()]

    conn.close()

    points_map = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}
    if not grades:
        return None

    gpa = sum(points_map[g] for g in grades) / len(grades)
    return round(gpa, 2)

def academic_standing(student_id):
    gpa = calculate_gpa(student_id)
    if gpa is None:
        return "No record"
    if gpa < 2.0:
        return "Probation"
    if gpa < 3.0:
        return "Good"
    return "Honors"




