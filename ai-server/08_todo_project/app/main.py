from fastapi import FastAPI
from app.core.config import settings
from app.routers import todo_router

# 앱을 만들고 각 기능들을 등록하는 역할만 한다.

app = FastAPI(title=settings.app_name)

# 라우터 등록
app.include_router(todo_router.router)

@app.get("/health", tags=["health"])
async def health() -> dict[str,str]:
  return {"status" : "ok"}