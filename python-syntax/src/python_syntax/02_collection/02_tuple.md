# 02 · 튜플

만든 뒤에는 내용을 바꿀 수 없는 목록이다. 여러 값을 한 묶음으로 다룰 때 쓴다.

## 만들기

- 소괄호 안에 쉼표로 나열한다. 괄호 없이 쉼표만 있어도 튜플이다.
- 요소가 하나면 끝에 쉼표를 붙인다. `("a")`는 괄호로 감싼 문자열일 뿐이다.
- 빈 튜플은 `()`이고, 다른 목록은 `tuple(값)`으로 바꾼다.


```python
point = (3, 5)
pair = 1, 2
single = ("a",)
not_tuple = ("a")

print(point, pair)
print(type(single).__name__, type(not_tuple).__name__)
print(tuple(["x", "y"]), ())
```

## 꺼내기

인덱싱, 슬라이싱, `len`, `in`, `count`, `index`는 리스트와 같다. 슬라이싱 결과는 튜플이다.


```python
menu = ("김치찌개", 9000, "찌개")

print(menu[0], menu[-1])
print(menu[:2])
print(len(menu))
print(9000 in menu)
```

## 바꿀 수 없다

튜플은 만든 뒤에 요소를 바꾸거나, 더하거나, 지울 수 없다. 그래서 `append`, `remove` 같은 메서드가 없다.


```python
point[0] = 10
```


```python
point.append(7)
```

## 바뀐 값이 필요하면 새로 만든다

- `+`로 이어 붙이면 새 튜플이 만들어진다.
- 여러 곳을 고쳐야 하면 `list()`로 바꿔 고친 뒤 `tuple()`로 되돌린다.


```python
point = (3, 5)
moved = point + (7,)
print(point, moved)

temp = list(point)
temp[0] = 10
point = tuple(temp)
print(point)
```

## 언패킹

- 튜플이나 리스트의 요소를 변수 여러 개에 한 번에 나눠 담는다.
- 변수 개수와 요소 개수가 같아야 한다.
- 별표(`*`)를 붙인 변수는 남은 요소를 리스트로 받는다.
- 쓰지 않을 값은 관례상 `_`에 담는다.


```python
# ✍ 따라 입력
```


```python
# ✍ 따라 입력
```

**주의** · 변수 개수와 요소 개수가 다르면 오류가 난다.


```python
a, b = (1, 2, 3)
```

## 여러 값을 한 번에 돌려받기

값을 여러 개 돌려주는 함수는 실제로는 튜플 하나를 돌려준다. 받는 쪽에서 언패킹한다. 내장 함수 `divmod(a, b)`는 몫과 나머지를 튜플로 돌려준다.


```python
result = divmod(17, 5)
print(result)

q, r = divmod(17, 5)
print(q, r)
```

## 비교와 정렬

튜플끼리는 첫 요소부터 차례로 비교한다. 첫 요소가 같으면 다음 요소를 비교한다. 그래서 튜플의 리스트를 `sorted`하면 첫 요소, 그다음 요소 순서로 정렬된다.


```python
print((1, "b") < (2, "a"))
print((1, "b") < (1, "c"))

menu = [(9000, "김치찌개"), (8000, "된장찌개"), (9000, "갈비탕")]
print(sorted(menu))
```

## 튜플의 리스트

모양이 같은 묶음 여러 개는 튜플을 리스트에 담는다. LangChain 프롬프트도 메시지를 `("system", "...")`, `("human", "...")` 같은 튜플의 리스트로 적는다.


```python
messages = [
    ("system", "너는 식당 안내원이다."),
    ("human", "오늘 영업하나요?"),
]

role, content = messages[1]
print(role)
print(content)
print(len(messages))
```

## 리스트와 튜플 고르기

| | 리스트 | 튜플 |
| --- | --- | --- |
| 모양 | `[1, 2]` | `(1, 2)` |
| 내용 바꾸기 | 된다 | 안 된다 |
| 주로 담는 것 | 개수가 늘고 줄어드는 같은 종류의 값 | 개수가 정해진 한 묶음 (좌표, 이름과 가격) |
| 집합의 원소, 딕셔너리의 키 | 안 된다 | 된다 |
