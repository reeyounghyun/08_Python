from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI()

@app.get("/") 
async def root():
    return {"message" :"안녕하세요"}


@app.get("/items") 
async def add_items(request : Request):
    # Request에서 확인 가능한 내용
    # body() : 본문
    # header : 헤더
    host = request.client.host # 클라이언트의 ip를 가져옴
    content_type = request.headers.get("content-Type")
    body = await request.body() # bytes로 본문을 반환하기 떄문에 응답에담기위해서는 await 필요

    return {"clienthost" : host, "Content-Type": content_type}

# 포스트요청
@app.post("/items") 
async def read_items(request : Request):
    # Request에서 확인 가능한내용
    # body() : 본문
    # headers : 헤더
    host = request.client.host # 클라이언트의 ip
    content_type = request.headers.get("Content-Type")
    body = await request.body() # bytes로 본문을 반환하기 때문에 응답에 담기위해서는 await필요

    return {"clienthost" : host, "Content-Type": content_type, "Body" : body.decode("utf-8")}


#RequestBody 클래스타입으로 베이스 모델을 상속받아 구현
class Teacher(BaseModel):
    is_working : bool
    name : str
    nickname : str | None = None # 선택 (Optional)
    
@app.post("/teachers")
async def teacher_info(teacher: Teacher):

    if teacher.nickname:
        return f"안녕하세요 닉네임은 {teacher.nickname}이고 현제 일하는 상태는 이름은{teacher.is_working}이며, {teacher.name}입니다."
    return f"안녕하세요 현제 일하는 상태는 {teacher.is_working}이며, 이름은{teacher.name}입니다."

# 경로 매개변수(path parameter) : url에 선언을 한다.
# HTTP Body 영역(request body) : 클래스 타입의 매개변수
# 쿼리 매개변수(query parameter) : 클래스 타입의 매개변수 그 외에 나머지들.

class student(BaseModel):
    name : str
    age : int

@app.post("/student_no/{student_id}")
async def student_into(student_id : int, info : student, lecture_name: str ):

  if student_id:
    return{"student_no" : student_id, "name" : info.name, "age":info.age,"lecture_name" :lecture_name}
