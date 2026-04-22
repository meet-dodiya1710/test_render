from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "🚀 FastAPI deployed on Render successfully!"}

@app.get("/hello/{name}")
def greet(name: str):
    return {"message": f"Hello {name} 👋"}

@app.get("/check")
def check():
    return {"status": "NEW CODE IS LIVE"}