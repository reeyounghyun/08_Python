# 04 · 딕셔너리와 JSON

키와 값으로 데이터를 다루고, 딕셔너리를 JSON 문자열과 서로 바꾼다.

## 만들기

리터럴, `dict()`, `zip`(두 목록을 짝짓는 함수)으로 만들 수 있다.


```python
user = {"name": "홍길동", "age": 30}
user2 = dict(name="김철수", age=25)
user3 = dict(zip(["name", "age"], ["이영희", 28]))

print(user2)
print(user3)
```

## 꺼내기: []와 get

- 반드시 있어야 하는 값은 `d[키]`로 꺼낸다. 없으면 바로 오류가 나서 실수를 빨리 찾는다.
- 없어도 되는 값은 `d.get(키, 기본값)`으로 꺼낸다.


```python
# ✍ 따라 입력
```

**주의** · 없는 키를 `[]`로 꺼내면 `null`이 아니라 `KeyError`가 난다.


```python
user["email"]
```

## 추가, 수정, 삭제

대입하면 키가 없을 때 추가되고, 있을 때 바뀐다. `pop`은 값을 꺼내면서 지운다.


```python
user["email"] = "hong@example.com"
user["age"] = 31

removed = user.pop("email")
print(removed)
print(user)
```

## keys, values, items


```python
config = {"model": "small", "temperature": 0.2}

print(list(config.keys()))
print(list(config.values()))
print(list(config.items()))
```

## 합치기: {**a, **b}와 update

- `{**a, **b}`는 원본을 두고 새 딕셔너리를 만든다. 같은 키는 뒤에 온 값이 이긴다.
- `a.update(b)`는 원본 `a`를 고친다.


```python
# ✍ 따라 입력
```

## 중첩된 dict와 list

JSON과 같은 모양이다. 대괄호를 이어 붙여 안쪽 값을 꺼낸다.


```python
# ✍ 따라 입력
```

## dict와 JSON 문자열

- JSON은 문자열이다. `json.dumps`는 dict → 문자열, `json.loads`는 문자열 → dict다.
- 한글을 그대로 두려면 `ensure_ascii=False`를 준다.
- JSON의 `true`/`null`은 파이썬의 `True`/`None`이 된다.


```python
import json

data = {"answer": "가능합니다", "ok": True, "detail": None}

print(json.dumps(data, ensure_ascii=False))
print(json.dumps({"a": "가"}))
```


```python
# ✍ 따라 입력
```

**주의** · 파이썬 dict를 출력한 모양(작은따옴표)은 JSON이 아니다. LLM이 형식을 조금만 틀려도 이 오류가 난다.


```python
json.loads("{'answer': '네'}")
```
