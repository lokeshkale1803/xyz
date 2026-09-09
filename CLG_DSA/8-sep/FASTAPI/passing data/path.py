from fastapi import FastAPI

app = FastAPI()

@app.get("/Student/{student_id}")
def get_student(student_id: int):
    return {"Student_id": student_id}