from fastapi import FastAPI
from router.student import router_student

app= FastAPI()

app.include_router(router_student)

@app.get("/")
def home():
    return{
        "message": "chạy thành công"
    }