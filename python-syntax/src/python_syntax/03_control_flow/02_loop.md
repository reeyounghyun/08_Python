# 02 · 반복문

목록의 요소를 하나씩 꺼내는 `for`와 조건이 참인 동안 도는 `while`을 다룬다.

## for

리스트, 튜플, 문자열, 딕셔너리처럼 반복 가능한 값에서 요소를 하나씩 꺼낸다.


```python
for name in ["홍길동", "김철수"]:
    print(name)
```

## range

숫자를 세며 반복한다. 끝 숫자는 포함하지 않는다. `list()`로 감싸면 만들어지는 숫자를 볼 수 있다.


```python
print(list(range(5)))
print(list(range(2, 6)))
print(list(range(10, 0, -3)))
```

## enumerate: 번호와 요소를 함께

`(번호, 요소)` 튜플을 만들어 주고, 언패킹해서 받는다. `start=`로 시작 번호를 정한다.


```python
# ✍ 따라 입력
```

## zip: 여러 목록을 짝지어

같은 위치의 요소끼리 묶는다. 길이가 다르면 짧은 쪽에 맞춰 끝난다.


```python
# ✍ 따라 입력
```

## 딕셔너리 반복

딕셔너리를 그대로 넣으면 키만 나온다. 키와 값을 함께 쓰려면 `items()`를 쓴다.


```python
# ✍ 따라 입력
```

## break와 continue

`continue`는 이번 차례를 건너뛰고, `break`는 반복을 끝낸다.


```python
for n in [1, 2, 0, 3, -1, 4]:
    if n == 0:
        continue
    if n < 0:
        break
    print(n)
```

## while

반복 횟수를 미리 모를 때 쓴다. 끝나는 조건이 없으면 멈추지 않으므로, 최대 횟수를 함께 둔다.


```python
attempt = 0
max_attempts = 3
done = False

while not done and attempt < max_attempts:
    attempt += 1
    print(f"{attempt}번째 시도")
    done = attempt == 2

print("완료" if done else "실패")
```

**주의** · 반복하는 도중에 그 리스트에서 요소를 지우면 다음 요소를 건너뛴다. 남길 요소로 새 리스트를 만든다.


```python
nums = [1, 2, 2, 3]

for n in nums:
    if n == 2:
        nums.remove(n)

print(nums)
```
