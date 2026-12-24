# 08_todo_project 코드 흐름

`/todos/1`을 요청했을 때를 예로 들면 이렇게 흘러갑니다.

```
사용자  GET /todos/1
  ↓
① 컨트롤러   routers/todo_router.py             get_todo()
  ↓
② 서비스     service/todo_service.py            get_todo()
  ↓
③ 리포지토리  repositories/todo_repository.py    find_by_id()
  ↓
   todos 목록에서 1번을 찾아 거꾸로 돌려줌 (③ → ② → ① → 사용자)
```

## 각자 하는 일

- **① 컨트롤러:** 요청을 받아 서비스에 넘기고, 결과를 `TodoResponse` 모양으로 응답합니다. 직접 찾지는 않습니다.
- **② 서비스:** 규칙을 판단합니다. 리포지토리가 `None`을 주면 `TodoNotFoundError`를 냅니다.
- **③ 리포지토리:** 데이터를 찾기만 합니다. 있으면 `Todo`, 없으면 `None`을 돌려줍니다.

## 없는 번호(`/todos/99`)일 때

③이 `None`을 돌려주고 → ②가 예외를 내면 → `core/exceptions.py`가 받아서 404로 응답합니다.

## 셋을 연결해 주는 곳

셋을 연결해 주는 곳은 `dependencies.py`입니다. 요청이 오면 FastAPI가 `Depends`를 보고 리포지토리를 넣은 서비스를 만들어 컨트롤러에 전달합니다.

## 스프링과 비교

| 스프링 | 이 프로젝트 |
|---|---|
| `@RestController` | `routers/` |
| `@Service` | `service/` |
| `@Repository` | `repositories/` |
| 엔티티 / 응답 DTO | `models/` / `schemas/` |
| 의존성 주입 (`@Autowired`) | `dependencies.py`의 `Depends` |
| `@ControllerAdvice` | `core/exceptions.py` |

`main.py`는 앱을 만들고 라우터와 예외 처리를 등록하는 시작점입니다.
