from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"ID": 1, "Name": "Lokesh", "Dept": "CSE", "salary": 20001}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)