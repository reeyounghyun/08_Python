# 01 · 리스트

순서가 있고 내용을 바꿀 수 있는 목록이다. 파이썬에서 가장 많이 쓰는 자료구조다.

## 만들기

- 대괄호 안에 쉼표로 요소를 나열한다. 빈 리스트는 `[]`다.
- `list(값)`은 문자열이나 `range` 같은 반복 가능한 값을 리스트로 바꾼다. `range(5)`는 0부터 4까지의 정수다.
- `[값] * n`은 같은 값 n개로 된 리스트를 만든다.


```python
menu = ["김치찌개", "된장찌개", "비빔밥"]
mixed = ["홍길동", 30, True, None]
empty = []

print(menu)
print(mixed)
print(empty, len(empty))
```


```python
print(list("abc"))
print(list(range(5)))
print([0] * 3)
```

## 인덱싱

- 위치(인덱스)는 0부터 센다.
- 음수 인덱스는 뒤에서부터 센다. `-1`이 마지막 요소다.


```python
menu = ["김치찌개", "된장찌개", "비빔밥", "냉면"]

print(menu[0])
print(menu[2])
print(menu[-1])
print(menu[-2])
```

**주의** · 없는 위치를 꺼내면 `IndexError`가 난다.


```python
menu[4]
```

## 슬라이싱

- `[시작:끝]`은 시작부터 끝 바로 앞까지 잘라 새 리스트로 돌려준다.
- 시작이나 끝을 비우면 처음부터, 또는 마지막까지라는 뜻이다.
- `[시작:끝:간격]`은 간격만큼 건너뛰며 자른다. `[::-1]`은 뒤집은 새 리스트다.
- 슬라이싱은 범위를 벗어나도 오류 없이 있는 만큼만 돌려준다.


```python
# ✍ 따라 입력
```

## 길이와 찾기

- `len`은 요소 개수, `in`과 `not in`은 포함 여부를 알려 준다.
- `count`는 그 값이 몇 개인지, `index`는 처음 나오는 위치를 돌려준다.


```python
orders = ["냉면", "비빔밥", "냉면", "김치찌개"]

print(len(orders))
print("냉면" in orders)
print("라면" not in orders)
print(orders.count("냉면"))
print(orders.index("냉면"))
```

## 추가

- `append(값)`: 맨 뒤에 하나를 붙인다.
- `insert(위치, 값)`: 그 위치에 끼워 넣는다.
- `extend(목록)`: 다른 목록의 요소를 모두 붙인다.
- 세 메서드 모두 원본 리스트를 바꾸고 `None`을 돌려준다.


```python
# ✍ 따라 입력
```

**주의** · `append`에 리스트를 넘기면 리스트 하나가 통째로 한 요소가 된다. 요소를 하나씩 붙이려면 `extend`를 쓴다.


```python
a = [1, 2]
a.append([3, 4])
print(a, len(a))

b = [1, 2]
b.extend([3, 4])
print(b, len(b))
```

## + 와 +=

- `a + b`는 두 리스트를 이은 새 리스트를 만든다. 원본은 그대로다.
- `a += b`는 `a.extend(b)`처럼 원본에 이어 붙인다.


```python
base = ["밥"]
side = ["김치", "국"]

meal = base + side
print(meal)
print(base)

base += side
print(base)
```

## 삭제

- `remove(값)`: 그 값을 찾아 처음 나온 하나만 지운다.
- `pop()`: 맨 뒤 요소를 꺼내 돌려주고 지운다. `pop(위치)`는 그 위치의 요소를 꺼낸다.
- `del 리스트[위치]`: 위치로 지운다. 슬라이스를 주면 그 구간을 지운다.
- `clear()`: 모두 지운다.


```python
items = ["a", "b", "a", "c", "d"]

items.remove("a")
print(items)

last = items.pop()
print(last, items)

first = items.pop(0)
print(first, items)
```


```python
nums = [10, 20, 30, 40, 50]

del nums[0]
print(nums)

del nums[1:3]
print(nums)

nums.clear()
print(nums)
```

**주의** · 없는 값을 `remove`하면 오류가 난다.


```python
items.remove("x")
```

## 수정

위치에 새 값을 대입한다. 슬라이스에 대입하면 그 구간을 통째로 바꾼다.


```python
menu = ["김치찌개", "된장찌개", "비빔밥"]

menu[1] = "순두부찌개"
print(menu)

menu[0:2] = ["냉면"]
print(menu)
```

## 정렬: sort와 sorted

- `리스트.sort()`는 원본을 정렬하고 `None`을 돌려준다.
- `sorted(리스트)`는 원본을 두고 정렬된 새 리스트를 돌려준다.
- `reverse=True`는 큰 것부터 정렬한다.
- `key=`에 함수를 넘기면 그 결과를 기준으로 정렬한다.


```python
# ✍ 따라 입력
```


```python
words = ["banana", "kiwi", "apple"]
print(sorted(words, key=len))

names = ["bob", "Alice", "Carol"]
print(sorted(names))
print(sorted(names, key=str.lower))
```

## 뒤집기

`reverse()`는 원본의 순서를 거꾸로 바꾸고, `[::-1]`은 뒤집은 새 리스트를 만든다.


```python
steps = [1, 2, 3]
print(steps[::-1])
print(steps)

steps.reverse()
print(steps)
```

## 합계, 최댓값, 최솟값

숫자 리스트는 `sum`, `max`, `min`으로 바로 계산한다.


```python
prices = [9000, 8000, 13000]

print(sum(prices))
print(max(prices), min(prices))
print(sum(prices) / len(prices))
```

## 중첩 리스트

리스트 안에 리스트를 담을 수 있다. 대괄호를 이어 붙여 안쪽 요소를 꺼낸다.


```python
table = [
    ["김치찌개", 9000],
    ["비빔밥", 10000],
]

print(table[1])
print(table[1][0])
print(len(table))
```

## 대입과 복사

- `b = a`는 같은 리스트에 이름표를 하나 더 붙인다. 한쪽을 고치면 다른 쪽에도 보인다.
- 따로 쓰려면 새 리스트를 만든다. `a.copy()`, `list(a)`, `a[:]` 모두 새 리스트를 만든다.


```python
original = ["a", "b"]
same = original
copied = original.copy()

original.append("c")
print(same)
print(copied)
```

**주의** · `copy()`는 바깥 리스트만 새로 만든다(얕은 복사). 안쪽 리스트는 원본과 함께 쓰므로, 안쪽을 고치면 복사본에도 보인다. 안쪽까지 모두 새로 만들려면 `copy.deepcopy()`를 쓴다.


```python
import copy

original = [["a"], ["b"]]
shallow = original.copy()
deep = copy.deepcopy(original)

original[0].append("x")
print(shallow)
print(deep)
```

## 문자열과 리스트 오가기

- `문자열.split(구분자)`는 문자열을 잘라 리스트로 만든다.
- `구분자.join(리스트)`는 문자열 리스트를 하나의 문자열로 잇는다.


```python
line = "김치찌개,된장찌개,비빔밥"
menu = line.split(",")

print(menu)
print(" / ".join(menu))
```
