from fastapi import APIRouter

# 이 모듈안에서 사용되는 공통 API를 작성 가능하다.
teacher = APIRouter(
  prefix="/api/teachers",
  tags=["teacher"]
)

@teacher.get("/")
async def get_teachert():
  return{"message" : "선생입니다."}