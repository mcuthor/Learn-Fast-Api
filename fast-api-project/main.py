from fastapi import FastAPI
from post import router as post_router

app = FastAPI()
app.include_router(post_router)

@app.get("/")
def home():
    return {"message": "Learning FastAPI"}
@app.get("/about")
def about():
    return {"message": "This is a FastAPI project"}
