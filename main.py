from fastapi import FastAPI
import mysql.connector
from pydantic import BaseModel

app = FastAPI()

# @app.get('/')
# def greet():
#     return{
#         'message':'Welcome to FastAPI'
#     }

# @app.get('/health')
# def health():
#     return{
#         'message':'Your API is healthy'
#     }

def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="2706",
        database="student_db"
    )
    return connection

@app.get("/db-check")
def check_database():
    try:
        connection = get_db_connection()

        if connection.is_connected():
            connection.close()

            return{
                "status": "success",
                "message": "MySQL connected successfully"
            }
    except mysql.connector.Error as error:
        return {
            "status":"error",
            "message":str(error)
        }

class Student(BaseModel):
    name:str
    email:str
    course:str

@app.post("/students", status_code=201)
def create_student(student: Student): #student is object of Student class
    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO students(name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (
        student.name,
        student.email,
        student.course
    )

    cursor.execute(query, values)

    connection.commit()

    student_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return {
        "message": "Student created successfully",
        "student_id": student_id
    }