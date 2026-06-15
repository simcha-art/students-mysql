# |method              | goal                         |endpoint                         |
# |--------------------|------------------------------|---------------------------------|
# |create student      | יצירת תלמיד חדש             |post("/students")                |
# |update student      | עדכון נתונים של התלמיד      |put("/students/{student_id}")    |
# |delete stuednt      | מחיקת תלמיד מהמערכת         |delete("/students/{student_id}") |
# |get_all_students    | קריאה של כל התלמידים במערכת |get("/students")                 |
# |get_student_by_id   | קריאה של תלמיד ספציפי       |get("/students/{student_id}")     |
# |count_all_students  | המספר של כל התלמידים במערכת |get("/students/number_of_students) |

from db import db_conn

class StudentRepo():
    def create_student(self, data: dict):
        id = data.get("id")
        name = data.get("name")
        age = data.get("age")
        course = data.get("course")
        email = data.get("email")
        query = """
        INSERT INTO students
        (id, name, age, course, email)
        VALUES
        (%s, %s, %s, %s, %s)
        """
        params = [id, name, age, course, email]
        with db_conn.conn.cursor(dictionary=True) as cursor:
            cursor.execute(query, params)
            db_conn.conn.commit()
            return cursor.lastrowid


    def update_student(self, student_id: int, data: dict):
        set_clause = ", ".join(f"{feild} = %s" for feild in data.keys())
        query = f"""
        UPDATE students
        SET
        {set_clause}
        WHERE id = %s
        """

        values = list(data.values())
        params = values + [student_id]

        with db_conn.conn.cursor(dictionary=True) as cursor:
            cursor.execute(query, params)
            db_conn.conn.commit()
            return cursor.rowcount > 0


    def delete_student(self, student_id: int):
        with db_conn.conn.cursor() as cursor:
            cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
            db_conn.conn.commit()
            return cursor.rowcount > 0

    def get_all_students(self):
        with db_conn.conn.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT * FROM students")
            return cursor.fetchall()

    def get_student_by_id(self, student_id: int):
        with db_conn.conn.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
            return cursor.fetchone()

    def count_all_students(self):
        with db_conn.conn.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT COUNT(*) AS number_of_students FROM students")
            return cursor.fetchone()["number_of_students"]

    
students_manager = StudentRepo()

