# 01 · 문법 기초와 변수

들여쓰기로 블록을 만들고, 변수와 기본 자료형을 다룬다.

## 파이썬은 들여쓰기가 중요!

`if` 아래에서 들여쓴 줄까지가 if 블록이다. 왼쪽 끝으로 돌아온 줄은 if와 상관없이 실행된다.


```python
# ✍ 따라 입력
price = 12000

if price > 10000:
    print("1만원초기")
print("코드 끝")
```

    1만원초기
    코드 끝
    

**주의** · 들여쓰기가 틀리면 그 줄에 도달하기 전에, 파일을 읽는 단계에서 오류가 난다.


```python
if True:
print("블록 안")
```


      Cell In[45], line 2
        print("블록 안")
        ^
    IndentationError: expected an indented block after 'if' statement on line 1
    


## 주석과 pass

- 한 줄 주석은 `#`으로 시작한다. 여러 줄 주석 문법은 없어서 줄마다 `#`을 붙인다.
- 블록은 비워 둘 수 없다. 아직 쓸 내용이 없으면 `pass`를 넣는다.


```python
if price > 50000:
    pass

print("pass 다음 줄")
```

    pass 다음 줄
    

## 타입은 값이 가진다.

- 타입은 변수가 아니라 값이 가진다. 같은 이름에 다른 타입의 값을 다시 붙일 수 있다.
- `b = a`는 값을 복사하지 않고, 같은 값에 이름표를 하나 더 붙인다.


```python
value = 100
print(type(value))

value = "백 원"
print(type(value))
```

    <class 'int'>
    <class 'str'>
    


```python
# 리스트(값)를 복사하는 게 아니라 해당 주소(위치)를 전달해준다.
a = [1, 2]
b = a #[1,2]
b.append(3)
print(a)
```

    [1, 2, 3]
    

## 기본 자료형

| 타입 | 예 | 설명 |
| --- | --- | --- |
| `int` | `3` | 정수 (크기 제한 없음) |
| `float` | `0.1` | 실수 |
| `str` | `"홍길동"` | 문자열 (글자 하나도 `str`이다) |
| `bool` | `True`, `False` | 참과 거짓 (첫 글자가 대문자) |
| `None` | `None` | 값이 없음 |


```python
count = 3 #int
rate = 0.1 #float
name = "홍길동" #string
is_admin = False #bool
memo = None #NoneType

#던더 : 메서드의 출력/비교/호출/연산자 동작의 정의
print(type(count).__name__, type(rate).__name__, type(name).__name__)
print(type(is_admin).__name__, type(memo).__name__)
```

    int float str
    bool NoneType
    


```python
print(type(count))
```

    <class 'int'>
    

## 형변환

타입 이름을 함수처럼 호출한다. `int("42")`는 문자열 `"42"`를 정수 `42`로 바꾼다.


```python
# ✍ 따라 입력
print(int("42") +1)
```

    43
    


```python
print(str(3) + "개")
```

    3개
    

**주의** · 파이썬은 타입을 적지 않지만, 다른 타입끼리 알아서 섞지 않는다. 문자열과 숫자를 `+`하면 오류다.


```python
# [강한 타입 언어] : 문자열과 숫자를 섞으면 TypeError 가 발생(타입을 자동으로 안바꿔줌)
# "가격: " + 9000
```


```python
# 정수가 아닌 실수형으로 바꾸면 ValueError 발생
int("12.5")
```


    ---------------------------------------------------------------------------

    ValueError                                Traceback (most recent call last)

    Cell In[54], line 2
          1 # 정수가 아닌 실수형으로 바꾸면 ValueError 발생
    ----> 2 int("12.5")
    

    ValueError: invalid literal for int() with base 10: '12.5'


## 이름 짓기 관례

- 변수와 함수는 `snake_case`, 클래스는 `PascalCase`, 상수는 `UPPER_SNAKE_CASE`로 쓴다.
- 문법 규칙이 아니라 PEP 8 관례다. FastAPI, LangChain 코드도 모두 이 관례를 따른다.
- 대소문자를 구분하고, 숫자로 시작하거나 예약어(`if`, `for` 등)를 쓸 수 없다.


```python
user_name = "홍길동"
MAX_RETRY = 3

print(user_name, MAX_RETRY)
```

    홍길동 3
    
