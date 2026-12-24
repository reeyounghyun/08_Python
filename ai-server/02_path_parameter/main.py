from enum import StrEnum 
#문자열 enum 지원
from fastapi import FastAPI

app = FastAPI()

@app.get("/") 
async def root():
    return {"message" :"안녕하세요"}

# 경로매개변수
# URL의 일부로/item/1
# 파이썬 표준타입을 이용해서 경로매개변수의 타입을 검증 해준다.
@app.get("/items/{item_id}") 
async def read_item(item_id: int): #int타입힌트 적용해줄수 있다.
    return {"item_id" : item_id} # 이쪽에서 소스코드 연결해준다.

class Teacher(StrEnum):
    hong = "홍길동"
    gorilla = "고릴라"

# fastApi사용할때 주의할 점
# api의 경로동작은 순차적으로 진행되기 때문에 중복되는 url을 작성할 경우
# "작은 범위"의 경로를 상단에 작성하는것이 종다
@app.get("/teachers/{Teachers_type}") 
async def read_teacher(Teachers_type: Teacher):
    if Teachers_type is Teacher.hong:
        return {"message" :"홍길동 안녕하세요"}
    else :
        return {"message" :"저는 고릴라 입니다."}