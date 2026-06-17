from fastapi import FastAPI

from app.routes.task_routes import router as task_router
from app.routes.auth_routes import router as auth_router




from app.database.database import engine
from app.database.database import Base

from app.models.task_model import Task
from app.models.user_model import User

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(task_router)
app.include_router(auth_router)

@app.get("/")
def home():
    return {"message": "Smart Task API Running"}