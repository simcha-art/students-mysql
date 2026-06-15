# |method              | goal                         |endpoint                         |
# |--------------------|------------------------------|---------------------------------|
# |create student      | יצירת תלמיד חדש             |post("/students")                |
# |update student      | עדכון נתונים של התלמיד      |put("/students/{student_id}")    |
# |delete stuednt      | מחיקת תלמיד מהמערכת         |delete("/students/{student_id}") |
# |get_all_students    | קריאה של כל התלמידים במערכת |get("/students")                 |
# |get_student_by_id   | קריאה של תלמיד ספציפי       |get("/students/{student_id}")     |
# |count_all_students  | המספר של כל התלמידים במערכת |get("/students/number_of_students) |

from fastapi import APIRouter, HTTPException
from student_repository import students_manager
from logs.logger_config import logger

router = APIRouter()

@router.get("")
def get_all_students():
    logger.info("start getting all students...")
    students = students_manager.get_all_students()
    if not students:
        logger.warning("No students in database")
    logger.info("getting all students completed")
    return students

@router.get("/number_of_students")
def count_all_students():
    logger.info("start counting all students...")
    result = students_manager.count_all_students()
    if not result:
        logger.warning("no students in the database")
    logger.info("count all students completed")
    return {"number_of_students": result}

@router.get("/{student_id}")
def get_student_by_id(student_id: int):
    logger.info(f"start getting student by id: {student_id}...")
    student = students_manager.get_student_by_id(student_id)
    if not student:
        logger.warning(f"student {student_id} not found")
        raise HTTPException(404, f"student {student_id} not found")
    logger.info(f"get student {student_id} complete")
    return student


@router.post("", status_code=201)
def add_student(data: dict):
    logger.info(f"start adding new student...")
    for key in data.keys():
        if key not in ("id", "name", "email", "course", "age", "status"):
            raise HTTPException(422, f"feild {key} is not valid")
    new_id = students_manager.create_student(data)
    logger.info(f"student {new_id} created successfully")
    return f"student {data.get("id")} created successfully"


@router.put("/{student_id}")
def update_student_name(student_id: int, name: str):
    logger.info(f"start updating name of {student_id}")

    student = get_student_by_id(student_id)
    if not student:
        raise HTTPException(404, f"student {student_id} not found")
    
    success = students_manager.update_student(student_id, {"name": name})
    if not success:
        raise HTTPException(400, "already up to date")
    
    logger.info(f"name of student {student_id} updated successfully")
    return f"name of student {student_id} updated successfully"


@router.delete("/{student_id}")
def delete_student(student_id: int):
    logger.info(f"start deleting student {student_id}")
    success = students_manager.delete_student(student_id)
    if not success:
        raise HTTPException(404, f"student {student_id} not found")
    logger.info(f"student {student_id} deleted successfully")
    return f"student {student_id} deleted successfully"


