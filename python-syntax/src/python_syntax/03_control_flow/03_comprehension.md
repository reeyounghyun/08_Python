# 03 · 컴프리헨션

반복문 한 줄로 리스트, 딕셔너리, 집합을 만든다.

## 리스트 컴프리헨션

읽을 때는 `for` 부분부터 읽는다: "nums의 n마다 n의 제곱".


```python
# ✍ 따라 입력
```


```python
squares2 = []
for n in nums:
    squares2.append(n ** 2)

print(squares2 == squares)
```

## 거르기와 바꾸기: if의 위치

- 뒤에 오는 `if`는 조건에 맞는 요소만 남긴다(filter).
- 앞에 오는 `A if 조건 else B`는 모든 요소를 남기되 값을 바꾼다(삼항식).


```python
# ✍ 따라 입력
```

**주의** · 뒤쪽 `if`에는 `else`를 붙일 수 없다. 바꾸려면 `if-else`를 앞으로 옮긴다.


```python
[n for n in nums if n > 2 else 0]
```

## 딕셔너리와 집합 컴프리헨션

중괄호를 쓰고, `키: 값`을 적으면 딕셔너리, 값만 적으면 집합이다.


```python
# ✍ 따라 입력
```

## 딕셔너리 리스트 다루기

메시지 목록처럼 딕셔너리를 담은 리스트에서 필요한 값만 뽑는다.


```python
# ✍ 따라 입력
```

## 제너레이터 식

합계나 개수처럼 값 하나만 필요하면 대괄호 없이 함수에 바로 넣는다. 리스트를 만들지 않아 메모리를 덜 쓴다(11_generator).


```python
print(sum(n for n in nums if n > 2))
print(sum(1 for m in messages if m["role"] == "user"))
print(any(m["role"] == "system" for m in messages))
```

조건이 여러 개이거나 컴프리헨션 안에 컴프리헨션이 들어가면 읽기 어렵다. 그럴 때는 `for`문으로 쓴다.
