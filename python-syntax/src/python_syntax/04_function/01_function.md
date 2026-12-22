# 01 · 함수 정의

`def`로 함수를 만들고, 기본값과 키워드 인자로 호출 방식을 바꾼다.

## def와 return


```python
# ✍ 따라 입력
```

## docstring

`def` 바로 아래 문자열은 함수 설명(docstring)이다. 편집기, `help()`, LangChain의 `@tool`이 이 설명을 읽는다.


```python
def get_weather(city):
    """도시 이름을 받아 날씨를 돌려준다."""
    return f"{city}: 맑음"

print(get_weather("서울"))
print(get_weather.__doc__)
```

## return이 없으면 None


```python
def log(message):
    print(f"[로그] {message}")

result = log("시작")
print(result)
```

## 여러 값 돌려주기

`return` 뒤에 쉼표로 값을 이어 쓰면 튜플 하나로 묶여 나온다. 받는 쪽에서 언패킹한다.


```python
def split_name(full_name):
    return full_name[0], full_name[1:]

last, first = split_name("홍길동")
print(last, first)
print(type(split_name("홍길동")).__name__)
```

## 기본값과 키워드 인자

- `매개변수=값`으로 기본값을 정한다. 기본값이 있는 매개변수는 없는 것보다 뒤에 둔다.
- 호출할 때 `이름=값`으로 넘기면 순서와 상관없이 그 매개변수에 들어간다.


```python
# ✍ 따라 입력
```

## 함수는 호출하기 전에 정의되어 있어야 한다

`def`도 위에서 아래로 실행되는 코드다. 그래서 함수를 부르는 줄보다 `def`가 먼저 실행되어 있어야 한다. 다만 함수 안에서 다른 함수를 부를 때는, 실제로 호출되는 시점에 정의되어 있기만 하면 된다.


```python
not_defined_yet()
```

**주의** · 기본값은 `def` 줄이 실행될 때 한 번만 만들어진다. 리스트나 딕셔너리를 기본값으로 두면 모든 호출이 같은 객체를 쓴다.


```python
def add_item_wrong(item, items=[]):
    items.append(item)
    return items

print(add_item_wrong("a"))
print(add_item_wrong("b"))
```

바뀔 수 있는 값이 기본값으로 필요하면 `None`을 기본값으로 두고 함수 안에서 새로 만든다.


```python
# ✍ 따라 입력
```
