from fastapi import FastAPI
from pydantic import BaseModel
from routers import student_router, teacher_router

app = FastAPI()

# Router
# - API 핸들러의 모듈화
# - 재사용성이 높아진다.
# - 네임스페이스 관리
# - 미들웨어 추가 가능

app.include_router(student_router.student)
app.include_router(teacher_router.teacher)

# 실행시킬 때 
# 1. main.py 경로로 이동 후
# 2. uv run main.py
# 3. uv run fastapi dev main.py
# 2, 3번은 동일한 방법이며 [fastapi dev] 를 추가하면 파일 변화가 생겼을 때 자동으로 재시작해준다

@app.get("/")
async def root():
    return {"message" :"안녕하세요"}