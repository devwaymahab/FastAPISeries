from fastapi import FastAPI

from routers.employees import router as employee_router
from routers.user import router as user_router


app = FastAPI()

app.include_router(employee_router,prefix="/api")
app.include_router(user_router,prefix="/api")

# HOME ENDPOINT
@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Management API"
    }