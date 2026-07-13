from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "FastAPI is running successfully on AWS EC2!"
    }

@app.get("/about")
def about():
    return {"message": "About API"}