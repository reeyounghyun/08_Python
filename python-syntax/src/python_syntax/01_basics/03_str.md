# 03 · 문자열

문자열을 자르고 바꾸고, f-string과 템플릿으로 문장을 만든다.

## 문자열 초기화

작은따옴표와 큰따옴표는 같다. 따옴표 세 개로 감싸면 여러 줄 문자열이 된다.


```python
quote = "그는 '좋아요'라고 했다"
print(quote)

text = """첫째 줄
둘째 줄"""
print(len(text.splitlines()))
```

## 인덱싱과 슬라이싱

- `s[i]`로 글자 하나를 꺼낸다. 
    -   `-1`은 마지막 글자를 의미한다.
- `s[시작:끝:간격]`은 시작 인덱스부터 간격만큼 이동하며 글자를 가져온다. 
    - 시작 인덱스는 포함하고 끝 인덱스는 포함하지 않는다.
- `s[시작:끝]`처럼 간격을 생략하면 `1`이 된다. 
    - 간격이 양수일 때 시작을 비우면 처음부터, 끝을 비우면 마지막 글자까지 가져온다.


```python
# ✍ 따라 입력
```

**주의** · 문자열은 바꿀 수 없다(불변). 메서드는 원본을 고치지 않고 새 문자열을 돌려준다.


```python
word[0] = "l"
```

## 자주 쓰는 메서드


```python
raw = "  Hello, World  "

print(raw.strip())
print(raw.strip().lower())
print(raw.replace("World", "Python").strip())
print("a,b,c".split(","))
print(", ".join(["사과", "배"]))
print("user_01".startswith("user"))
```

## f-string

문자열 앞에 `f`를 붙이고 `{ }` 안에 값을 넣는다. 콜론 뒤에 서식을 적는다.


```python
# ✍ 따라 입력
```

## 템플릿 문자열: format과 {{ }}

- 값을 나중에 채울 틀은 `str.format`으로 만든다. `{이름}` 자리에 키워드 인자가 들어간다.
- `**딕셔너리`는 딕셔너리를 키워드 인자로 풀어 넣는다.
- 중괄호 문자 자체를 쓰려면 `{{`, `}}`로 두 번 적는다.


```python
template = "{name}님의 질문: {question}"
print(template.format(name="홍길동", question="환불 규정"))

values = {"name": "김철수", "question": "배송 기간"}
print(template.format(**values))
```


```python
# ✍ 따라 입력
```

**주의** · 템플릿 안의 중괄호를 두 번 적지 않으면, 파이썬은 그 안의 글자를 채울 변수 이름으로 읽고 `KeyError`를 낸다.


```python
'형식: {"answer": "..."}'.format()
```
