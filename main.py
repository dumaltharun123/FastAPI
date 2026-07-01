from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello API"}

@app.get("/about")
def about():
    return {"course": "FastAPI"}