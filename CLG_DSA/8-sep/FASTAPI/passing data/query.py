
from fastapi import FastAPI
app = FastAPI()
@app.get("/students")
def get_students(name: str):
    return {"name": name}

# /students?name=Rahul