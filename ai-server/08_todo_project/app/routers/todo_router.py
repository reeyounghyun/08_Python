from fastapi import APIRouter, status
from app.dependencies import TodoServiceDep
from app.schemas.todo import TodoResponse

# 자바로 하면 Controller 이다.
router = APIRouter(prefix="/todos", tags =["todos"])


# 전체 조회 - 조건 : completed : bool | None = None
# Todo를 전달 -> TodoResponse로 변경 되어 응답된다.
@router.get("", response_model=list[TodoResponse])
async def find_all_todos(service : TodoServiceDep, completed : bool | None = None):
    return service.get_todos(completed)