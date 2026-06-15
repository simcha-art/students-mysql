# students manager


יצירת דאטאבייס של תלמידים, עם יכולת של crud ועוד.
<br>
<br>
<br>
<br>

## מבנה הקבצים


``` text
project/

├── db.py # יוצר חיבור
├── student_repository.py   # מנהל את החיבור למבנה הנתונים
├── student_service.py      # אחראי על הלוגיקה העסקית וקריאה לריפו
└── main.py                 # אחראי על התקשורת עם השרת
|__logs/
    |----logger_config.py   # יוצר את הלוגר
    |----app.log            # הקובץ  שבו כתובים הלוגים
|__README.md                # הסבר על המערכת ואיך להריץ
|__.gitignore
|__requirements.txt
```
<br>
<br>
<br>
<br>

## TABLE students
|feild      | constraints                  | goal                  |
|-----------|------------------------------|-----------------------|
|id         |INT PRIMARY KEY AUTO_INCREMENT| מזהה יחודי לכל  תלמיד|
|name       |VARCHAR(100) NOT NULL         | שם התלמיד             |
|age        |INT NOT NULL                  | גיל התלמיד            |
|course     |VARCHAR(100) NOT NULL         | הקורס שהתלמיד לומד    |
|email      |VARCHAR(150) UNIQUE           |מייל של התלמיד, לא חובה|
|status     |VARCHAR(20) DEFAULT 'active'  |האם התלמיד פעיל        |
___
<br>
<br>
<br>
<br>

## methods

|method              | goal                         |endpoint                         |
|--------------------|------------------------------|---------------------------------|
|create student      | יצירת תלמיד חדש             |post("/students")                |
|update student      | עדכון נתונים של התלמיד      |put("/students/{student_id}")    |
|delete stuednt      | מחיקת תלמיד מהמערכת         |delete("/students/{student_id}") |
|get_all_students    | קריאה של כל התלמידים במערכת |get("/students")                 |
|get_student_by_id   | קריאה של תלמיד ספציפי       |get("/students/{student_id}")     |
|count_all_students  | המספר של כל התלמידים במערכת |get("/students/number_of_students) |
___

<br>
<br>
<br>
<br>


### flow

משתמש יוצר תלמיד-> 
בדיקה אם id כבר קיים ->
בדיקה אם מייל קיים->
קריאה לריפו שייצור את התלמיד->
הודעת הצלחה

משתמש מבקש את לראות את כל התלמידים->
המערכת קוראת לריפו שמחזיר את הרשימה->
המערכת מציגה למשתמש את התלמידים

<br>
<br>
<br>
<br>

### How to run

```text

docker run --name simcha-2 -e MYSQL_ROOT_PASSWORD=simcha-2020 -d mysql:8
pip install -r requirements.txt
uvicorn main:app
```