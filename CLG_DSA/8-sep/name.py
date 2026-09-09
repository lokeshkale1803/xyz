from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI()


# CREATE student
# This endpoint accepts student information
@app.post("/students")
def create_student(name: str, course: str, marks: int):

# Create a student dictionary
    student = {
    "name": name,
    "course": course,
    "marks": marks
    }

# Return the data received from the client
    return {
    "message": "Student created successfully",
    "student": student
    }