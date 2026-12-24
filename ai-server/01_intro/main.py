from fastapi import FastAPI

# 경로 클라이언트한테 변수를 보낼 수 있는 방법은
# 1. 주소에 보낼 수 있는 파라미터, 바디에 보낼 수 있는 방법 두가지
# 헤더에 있는 값도 볼 수 있음

# uv init: python 3.14 : uv 프로젝트 생성
# uv sync : pyproject.toml 파일에 작성된 내용을 반영 -> .venv: 가상환경이 생김
# uv add : 의존성 추가(라이브러리 추가)
# uv add fastapi[standard] -> fastapi와 관련있는(많이 사용되는) 라이브러리들을 함께 설치 (uvicorn 등등)

app = FastAPI()

# 실행시킬 때 
# 1. main.py 경로로 이동 후
# 2. uv run main.py
# 3. uv run fastapi dev main.py
# 2, 3번은 동일한 방법이며 [fastapi dev] 를 추가하면 파일 변화가 생겼을 때 자동으로 재시작해준다


@app.get("/") # path parameter : 경로 변수 # query parameter : ?name=beat  # request body 안에 
async def root():
    return {"message" :" Hello worid"}

