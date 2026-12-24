from pydantic import BaseModel, Field

# 저장하고 응답할 Todo 모델
class Todo(BaseModel):
  id: int
  task: str
  completed : bool = False

# 등록 요청에서 받은 Body 형태의 모델
class NewTodo(BaseModel):
  task: str = Field(min_length=1, max_length=200)

# 수정 요청에서 받을 Body 형태의 모델
class TodoUpdate(BaseModel):
  #None 은 없을수도 있어서 추가함
  # 있으면 최소 1길이부터 200길이까지 가질수 있음.
  task: str | None = Field(default = None, min_length=1, max_length=200)
  completed: bool | None # 수정할때 완료 여부를 받는값

