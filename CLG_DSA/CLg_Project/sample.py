form fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return{"Message":"placmnet drive api is running "}