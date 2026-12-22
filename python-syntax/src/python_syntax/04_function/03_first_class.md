# 03 · 일급 함수와 클로저

함수를 값처럼 주고받고, 바깥 변수를 기억하는 함수(클로저)를 만든다. 변수의 범위도 여기서 다룬다.

## 함수는 값이다

괄호를 붙이면 호출한 결과가, 괄호를 붙이지 않으면 함수 자체가 담긴다.


```python
def shout(text):
    return text.upper() + "!"

speak = shout
print(speak("hi"))
print(speak is shout)
```

## 함수를 인자로 넘기기


```python
def apply_all(values, func):
    return [func(v) for v in values]

print(apply_all(["a", "b"], shout))
```

## lambda

식 하나만 쓰는 이름 없는 함수다. `return`을 적지 않는다. 여러 줄이 필요하면 `def`로 만든다.


```python
# ✍ 따라 입력
```

## 정렬 기준으로 함수 넘기기

`sorted`, `max`, `min`의 `key=`에 함수를 넘기면 그 결과로 비교한다. 튜플을 돌려주면 기준을 여러 개 둘 수 있다.


```python
# ✍ 따라 입력
```

## 함수를 돌려주는 함수와 클로저

안쪽 함수는 바깥 함수의 변수를 기억한다. 바깥 함수가 끝난 뒤에도 그 값을 쓸 수 있다. 이것이 클로저다.


```python
# ✍ 따라 입력
```

## 변수의 범위

- 이름은 지역(함수 안) → 감싸는 함수 → 전역(파일) → 내장 순서로 찾는다(LEGB).
- 함수 안에서 이름에 대입하면 그 함수의 지역 변수가 된다.
- 바깥 함수의 변수에 다시 대입하려면 `nonlocal`을 선언한다.


```python
def make_counter():
    count = 0
    def increase():
        nonlocal count
        count += 1
        return count
    return increase

counter = make_counter()
counter()
print(counter())
```

**주의** · `nonlocal` 없이 바깥 변수에 대입하면, 그 이름은 아직 값이 없는 지역 변수로 처리되어 오류가 난다.


```python
def make_broken_counter():
    count = 0
    def increase():
        count += 1
        return count
    return increase

make_broken_counter()()
```

**주의** · `if`와 `for` 블록은 변수의 범위를 만들지 않는다. 블록 안에서 만든 변수를 블록 밖에서도 쓸 수 있다.


```python
for i in range(3):
    last = i
print(i, last)

if True:
    inside = "if 안에서 만든 변수"
print(inside)
```

## 인자는 같은 객체를 가리킨다

함수에 리스트를 넘기면 복사본이 아니라 같은 리스트를 가리킨다. 안에서 내용을 고치면 밖에서도 바뀐다. 안에서 이름에 새 값을 대입하면 밖은 그대로다.


```python
def append_one(items):
    items.append(1)

def replace(items):
    items = [99]

data = []
append_one(data)
replace(data)
print(data)
```

## functools.partial

함수의 일부 인자를 미리 채운 새 함수를 만든다.


```python
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
print(square(7))
```
