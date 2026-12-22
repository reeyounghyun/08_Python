# 03 · 집합

값을 중복 없이, 순서 없이 모아 둔다. 중복 제거, 포함 여부 확인, 두 모음 비교에 쓴다.

## 만들기

- 중괄호 안에 값을 나열한다. 같은 값은 하나만 남는다.
- `set(목록)`은 목록에서 중복을 없앤 집합을 만든다.
- 빈 집합은 `set()`이다. `{}`는 빈 딕셔너리다.


```python
tags = {"ai", "python", "ai", "web"}
print(len(tags))
print(sorted(tags))

orders = ["냉면", "비빔밥", "냉면", "냉면"]
print(sorted(set(orders)))
```


```python
print(type({}).__name__)
print(type(set()).__name__)
print(set())
```

**주의** · 집합에는 순서가 없다. 출력 순서는 실행할 때마다 달라질 수 있고, 위치로 꺼낼 수도 없다.


```python
tags[0]
```

## 포함 여부

`in`으로 값이 있는지 확인한다. 리스트는 앞에서부터 하나씩 비교하지만 집합은 값으로 바로 찾는다. 요소가 많을수록 집합이 훨씬 빠르다.


```python
allowed_tools = {"search", "calculator", "weather"}

print("search" in allowed_tools)
print("delete" in allowed_tools)
print(len(allowed_tools))
```

## 추가와 삭제

- `add(값)`: 하나를 넣는다. 이미 있으면 아무 일도 일어나지 않는다.
- `update(목록)`: 여러 개를 넣는다.
- `remove(값)`: 지운다. 없으면 오류다.
- `discard(값)`: 지운다. 없어도 오류가 나지 않는다.


```python
seen = {"a"}

seen.add("b")
seen.add("a")
print(sorted(seen))

seen.update(["c", "d"])
print(sorted(seen))

seen.remove("a")
seen.discard("z")
print(sorted(seen))
```

**주의** · 없는 값을 `remove`하면 `KeyError`가 난다. 있는지 모르는 값은 `discard`로 지운다.


```python
seen.remove("z")
```

## 집합 연산

| 연산자 | 메서드 | 결과 |
| --- | --- | --- |
| `a \| b` | `a.union(b)` | 합집합: 둘 중 한쪽에라도 있는 값 |
| `a & b` | `a.intersection(b)` | 교집합: 양쪽에 모두 있는 값 |
| `a - b` | `a.difference(b)` | 차집합: a에만 있는 값 |
| `a ^ b` | `a.symmetric_difference(b)` | 대칭차집합: 한쪽에만 있는 값 |


```python
# ✍ 따라 입력
```


```python
a = {1, 2, 3}
print(sorted(a.union([3, 4])))
print(sorted(a.intersection([2, 3, 9])))
```

## 포함 관계

- `a <= b` (`a.issubset(b)`): a의 값이 모두 b에 있는가
- `a >= b` (`a.issuperset(b)`): b의 값이 모두 a에 있는가
- `a.isdisjoint(b)`: 겹치는 값이 하나도 없는가


```python
allowed = {"search", "calculator", "weather"}
requested = {"search", "delete"}

print({"search"} <= allowed)
print(requested <= allowed)
print(sorted(requested - allowed))
print(requested.isdisjoint({"x"}))
```

## 순서를 지키며 중복 없애기

`set()`은 중복을 없애지만 원래 순서를 잃는다. 처음 나온 순서를 지키려면 `list(dict.fromkeys(목록))`을 쓴다. 딕셔너리는 키가 중복되지 않고 넣은 순서를 지키기 때문이다.


```python
orders = ["냉면", "비빔밥", "냉면", "김치찌개", "비빔밥"]

print(sorted(set(orders)))
print(list(dict.fromkeys(orders)))
```

## 집합에 넣을 수 있는 값

집합은 값으로 저장 위치를 계산하므로(해시) 바뀌지 않는 값만 넣을 수 있다. 숫자, 문자열, 튜플은 되고 리스트, 집합, 딕셔너리는 안 된다.


```python
visited = {(0, 0), (1, 2), (0, 0)}

print(len(visited))
print((1, 2) in visited)
```


```python
{[1, 2], [3, 4]}
```
