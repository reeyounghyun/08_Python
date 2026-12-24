from fastapi import FastAPI, HTTPException
from schemas import Todo,NewTodo, TodoUpdate
from itertools import count

app = FastAPI()

# app.include_router(student_router.student)
# app.include_router(teacher_router.teacher)
@app.get("/")
async def root():
    return {"message": "안녕하세요"}


# 1..2..3.. 으로 호출할때마다 순서대로 반환해줌.
# Todo의 id값으로 사용됨.
id_generator = count(1)

# 데이터 베이스 대신에 메모리에 Todo를 저장
todos: list[Todo] = [
    Todo(id=next(id_generator), task="FastAPI프로젝트 실행하기"),
    Todo(id=next(id_generator), task="Todo API 목록 만들기 실습"),
]


# todo를 찾거나 없으면 404
def get_todo_or_404(todo_id: int) -> Todo:
    for todo in todos:
        if todo.id == todo_id:  # 일치하면 todo리턴
            return todo  # todo 리턴

    raise HTTPException(status_code=404, detail="해당하는 Todo가 없습니다.")

# Todo 단건 조회
@app.get("/todos/{todo_id}")
async def get_todo(todo_id: int):
    todo = get_todo_or_404(todo_id)

    return todo

# Todo 목록 조회(딕셔너리 형태(pydantic을)리스트 형태로 묶어주면 된다.)
@app.get("/todos/")
async def list_todo():

    return todos

# Todo 등록
@app.post("/todos/")
async def new_todo(request: NewTodo):
    todo = Todo(id=next(id_generator), task=request.task)
    todos.append(todo)

    return todo

# Todo 수정
@app.patch("/todos/{todo_id}")
async def update_todo(todo_id: int, request: TodoUpdate):
    todo = get_todo_or_404

    if request.task is not None:
        todo.task = request.task

    if request.completed is not None:
        todo.completed = request.completed

    return todo

# Todo 삭제
@app.delete("/todos/{todo_id}")
async def delete_todo(todo_id: int):
    todo = get_todo_or_404(todo_id)
    todos.remove(todo)