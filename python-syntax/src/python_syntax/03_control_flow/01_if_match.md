# 01 · if와 match

조건에 따라 흐름을 나누고, 값이나 딕셔너리 모양에 따라 갈래를 고른다.

## if, elif, else

위에서부터 조건을 검사하고, 처음 맞는 블록 하나만 실행한다.


```python
# ✍ 따라 입력
```

## Truthy와 Falsy

- 조건 자리에는 어떤 값이든 올 수 있다.
- `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()`은 거짓으로 평가된다. 나머지는 모두 참이다.


```python
print(bool(0), bool(""), bool([]), bool({}), bool(None))
print(bool("0"), bool([0]), bool(" "))
```

목록이 비었는지 확인할 때는 `len(x) == 0` 대신 `not x`라고 쓰는 것이 관례다.


```python
messages = []

if not messages:
    print("대화가 비어 있다")
```

## match: 값으로 나누기

- `case A | B`는 A 또는 B와 같을 때 실행한다.
- `case _`는 어디에도 맞지 않을 때 실행한다.


```python
# ✍ 따라 입력
```

## match: 조건(가드) 붙이기

`case` 뒤에 이름을 적으면 값이 그 이름에 담기고, `if`로 조건을 더할 수 있다.


```python
count = 120

match count:
    case 0:
        print("없음")
    case n if n > 100:
        print(f"{n}개는 너무 많다")
    case n:
        print(f"{n}개")
```

## match: 딕셔너리 모양으로 나누기

딕셔너리가 어떤 키를 가졌는지에 따라 갈래를 나누고, 그 값을 바로 변수에 꺼내 담는다. 필요한 키가 없으면 다음 `case`로 넘어간다.


```python
# ✍ 따라 입력
```


```python
request = {"type": "search"}

match request:
    case {"type": "search", "query": query}:
        print(f"검색: {query}")
    case _:
        print("처리할 수 없는 요청")
```

**주의** · `case` 뒤의 이름은 비교 대상이 아니라 값을 담을 자리다. 상수와 비교하려는 의도로 이름을 적으면 모든 값이 그 case로 들어가고, 그 이름의 값이 바뀐다.


```python
LIMIT = 10
value = 3

match value:
    case LIMIT:
        print("모든 값이 여기로 온다")

print(LIMIT)
```
