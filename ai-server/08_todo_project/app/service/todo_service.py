from app.repositories.todo_repository import TodoRepository
from app.models.todo import Todo

# 비즈니스 로직을 담당
class TodoService:
  #의존성주입
  def __init__(self, repository: TodoRepository):
    self.repository = repository

 # 응답이 list[Todo]
  def get_todos(self, completed: bool | None = None) -> list[Todo]:

    return self.repository.find_all(completed)