# from fastapi import APIRouter, status
# from app.schemas.task_schema import TaskCreate

# router = APIRouter()

# tasks = []

# @router.get("/tasks")
# def get_tasks():
#     return tasks

# @router.post("/tasks", status_code=status.HTTP_201_CREATED)
# def create_task(task: TaskCreate):

#     task_data = task.dict()

#     tasks.append(task_data)

#     return {
#         "message": "Task created",
#         "task": task_data
#     }


# @router.get("/tasks/{task_id}")
# def get_single_task(task_id: int):

#     return {
#         "task_id": task_id
#     }

# @router.put("/tasks/{task_id}")
# def update_task(task_id: int):

#     return {
#         "message": f"Task {task_id} updated"
#     }

# @router.delete("/tasks/{task_id}")
# def delete_task(task_id: int):

#     return {
#         "message": f"Task {task_id} deleted"
#     }

# @router.get("/search")
# def search_task(status: str):

#     return {
#         "status": status
#     }


from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app.middleware.auth_middleware import get_current_user

from app.schemas.task_schema import TaskCreate
from app.models.task_model import Task
from app.database.database import get_db

from app.middleware.auth_middleware import get_current_user

router = APIRouter()

@router.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):

    new_task = Task(
    title=task.title,
    description=task.description,
    completed=task.completed,
    user_id=current_user["user_id"]
)

    db.add(new_task)

    db.commit()

    db.refresh(new_task)

    return {
        "message": "Task created",
        "task": new_task
    }

@router.get("/tasks")
def get_tasks(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    tasks = db.query(Task).all()

    return tasks



@router.get("/tasks/{task_id}")
def get_single_task(task_id: int, db: Session = Depends(get_db)):

    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:

        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task

@router.put("/tasks/{task_id}")
def update_task(
    task_id: int,
    updated_task: TaskCreate,
    db: Session = Depends(get_db)
):

    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:

        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task.title = updated_task.title
    task.description = updated_task.description
    task.completed = updated_task.completed

    db.commit()

    db.refresh(task)

    return {
        "message": "Task updated successfully",
        "task": task
    }

@router.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):

    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:

        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    db.delete(task)

    db.commit()

    return {
        "message": "Task deleted successfully"
    }