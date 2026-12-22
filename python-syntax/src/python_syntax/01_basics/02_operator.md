# 02 · 연산자

파이썬의 연산자와 그 동작을 익힌다.

## 산술 연산자

`/`는 항상 실수를 돌려준다. 몫은 `//`, 나머지는 `%`, 거듭제곱은 `**`다.


```python
print(7 / 2)
print(6 / 2) # 나눗샘 결과
print(7 // 2) # 몫
print(7 % 2) # 나머지
print(2 ** 10) #거듭제곱
```

    3.5
    3.0
    3
    1
    1024
    


```python
count = 0
count += 1 # 1
count += 1 # 2
print(count) # 2
```

    2
    

## 비교 연산자 이어 쓰기

수학 식처럼 비교를 이어 쓸 수 있다. `0 < age <= 120`은 `0 < age and age <= 120`과 같다.


```python
# ✍ 따라 입력
age = 25

#print((0 < age )&& age >= 120)
print(0 < age) #수식

print(age == 25, age !=15) #,를 사용하여 결과를 연달아 출력할 수 있다.
```

    True
    True True
    

## 논리 연산자

기호 대신 영어 단어 `and`, `or`, `not`을 쓴다.


```python
# 논리 연산자 &&, ||, ! 이것 대신에 and or not 으로 사용할수 있다.
is_member = True
is_blocked = False

# not 우선순위가 높다
# not -> and -> or
print(is_member and not is_blocked)
print(is_member or is_blocked)
```

    True
    True
    

## and와 or는 값을 돌려준다

- `A or B`: A가 참으로 평가되면 A, 아니면 B를 돌려준다.
- `A and B`: A가 거짓으로 평가되면 A, 아니면 B를 돌려준다.
- 빈 문자열, `0`, `None`은 거짓으로 평가된다. 그래서 `or`는 "비어 있으면 기본값" 패턴에 쓴다.


```python
# ✍ 따라 입력
#Falsy 종류 : False, None, 0, 0.0, "", 빈 컬렉션 [], (), {}, set()

# 빈 문자열을 거짓으로 취급되는 값으로 그래서 
#- A가 참으로 취급되면 → A를 돌려준다.
#- A가 거짓으로 취급되면 → B를 돌려준다.
nickname = ""
print(nickname or "손님")

nickname = "홍길동"
print(nickname or "손님")
```

    손님
    홍길동
    


```python
# or는 앞이 참이면 앞을, 아니면 뒤를 반환한다.
print(0 or None)

#and는 앞이 거짓이면 앞을, 아니면 뒤를 반환한다.
print(3 and "다음 값")
print(0 and "다음 값")
```

    None
    다음 값
    0
    

## == 와 is

- `==`는 값이 같은지 본다.
- `is`는 같은 객체인지 본다.
- `is`는 `None`을 확인할 때만 쓴다. `None`은 프로그램에 하나뿐인 객체이기 때문이다.


```python
a = [1, 2]
b = [1, 2] # a와 주소가 다르고 값만 같음
c = a # 주소 같은 객체를 가리키는 것

print(a == b)
print(a is b)
print(a is c)
```

    True
    False
    True
    


```python
token = None

print(token is None)
print(token is not None)
```

    True
    False
    

**주의** · 문자열과 숫자는 `==`로 비교한다. `is`로 비교하면 내용이 같아도 `False`가 나올 수 있다.


```python
x = "hello"
y = "".join(["hel", "lo"])

print(x == y)
print(x is y)
```

    True
    False
    

## in 과 not in

문자열, 리스트, 딕셔너리 등에 값이 들어 있는지 확인한다. 딕셔너리는 키를 찾는다.


```python
#딕셔너리 (key : value) 키가 있는지 확인
print("py" in "python")
print(3 in [1, 2, 3])
print("role" in {"role": "user"})
print("x" not in "python")
```

    True
    True
    True
    True
    
