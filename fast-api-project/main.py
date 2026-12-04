from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Learning FastAPI"}
@app.get("/about")
def about():
    return {"message": "This is a FastAPI project"}
