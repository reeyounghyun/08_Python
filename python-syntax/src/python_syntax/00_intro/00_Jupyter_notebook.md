# VS Code Jupyter 노트북 단축키 연습

### Jupyter 노트북(`.ipynb`)

- `.ipynb`는 Jupyter 노트북 파일의 확장자입니다. 이 파일에는 설명, 코드, 실행 결과를
  함께 담을 수 있습니다.
- **Markdown 셀**에는 설명을 쓰고, **코드 셀**은 하나씩 실행해 바로 아래에서 결과를 확인합니다.

### 커널

커널은 노트북의 코드 셀을 실행하는 프로그램입니다.

한 셀에서 만든 변수는 같은 커널을 사용하는 다른 셀에서도 쓸 수 있습니다.

--- 

## 실습

노트북 오른쪽 위 **Select Kernel**에서 `01-python`을 선택하세요.  
Windows에서는 경로가 `.venv/Scripts/python.exe`인 항목이 수업 프로젝트의 가상환경입니다.  
목록에서 바로 보이지 않으면 **Select Another Kernel… → Python Environments**에서 찾을 수 있습니다.

## 학습 목표

- 명령 모드와 편집 모드 전환하기
- 단축키로 셀을 실행하고 관리하기

## 1. 명령 모드와 편집 모드

VS Code에서는 선택한 셀의 포커스가 어디에 있는지로 모드를 구분합니다.

[VS Code 셀 모드 안내](https://code.visualstudio.com/docs/datascience/jupyter-notebooks#_code-cell-modes)

### 명령 모드 (Command Mode)

- 셀 자체에 포커스가 있어 셀을 선택하거나 추가·삭제할 수 있습니다.
- 코드 입력 영역에서 `Esc`를 누르거나, 셀 왼쪽의 세로 막대를 클릭합니다.

### 편집 모드 (Edit Mode)

- 셀의 입력 영역에 커서가 있어 코드나 Markdown을 수정할 수 있습니다.
- 명령 모드에서 `Enter`를 누르거나, 코드 입력 영역을 클릭합니다.

### 연습 1 · 모드 전환

1. 아래 셀의 코드 입력 영역을 클릭해 커서가 나타나는지 확인합니다.
2. `Esc`를 눌러 셀 자체에 포커스를 옮깁니다.
3. `Enter`를 눌러 커서를 다시 코드 입력 영역으로 옮깁니다.


```python
print("모드 전환 연습용 셀입니다.")
```

    모드 전환 연습용 셀입니다.
    

## 2. 셀 실행 단축키

아래 단축키는 VS Code에서 **Jupyter Keymap**이 활성화된 기본 설정을 기준으로 합니다.

이 확장은 VS Code의 Jupyter 확장과 함께 설치됩니다.

[Jupyter Keymap 확장 안내](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter-keymap)

| 단축키 | 설명 |
|--------|------|
| `Shift + Enter` | 현재 셀을 실행하고 다음 셀로 이동합니다. 마지막 셀이면 아래에 새 셀을 추가합니다. |
| `Ctrl + Enter` | 현재 셀을 실행하고 같은 셀에 머무릅니다. 편집 모드였다면 포커스가 셀 자체로 이동합니다. |
| `Alt + Enter` | 현재 셀을 실행하고 바로 아래에 새 셀을 삽입한 뒤 그 셀로 이동합니다. |

### 연습 2 · 셀 실행

아래 세 코드 셀에서 주석에 적힌 단축키를 하나씩 눌러 출력과 포커스 위치를 확인하세요.


```python
import time
print("Shift + Enter 연습 중...")
print(f"현재 시간: {time.strftime('%H:%M:%S')}")
print("실행 완료! 다음 셀로 이동했나요?")
```

    Shift + Enter 연습 중...
    현재 시간: 10:04:30
    실행 완료! 다음 셀로 이동했나요?
    


```python
import random
number = random.randint(1, 100)
print(f"랜덤 숫자: {number}")
print("실행 완료! 현재 셀에 머물러 있나요?")
```

    랜덤 숫자: 62
    실행 완료! 현재 셀에 머물러 있나요?
    


```python
print("Alt + Enter 연습 중...")
print("바로 아래에 새 셀이 생기고 포커스가 그 셀로 이동했나요?")
```

    Alt + Enter 연습 중...
    바로 아래에 새 셀이 생기고 포커스가 그 셀로 이동했나요?
    

## 3. 셀 관리 단축키

연습할 셀을 선택하고 `Esc`를 눌러 명령 모드로 전환하세요. 이 단축키는 셀의 입력 영역 밖에 포커스가
있을 때 동작합니다.

[Jupyter Keymap 단축키 목록](https://github.com/microsoft/vscode-jupyter-keymap/blob/main/package.json)

| 단축키 | 설명 | 
|--------|------|
| `A` | **위에 새 셀 추가** (Above) |
| `B` | **아래에 새 셀 추가** (Below) |
| `D` → `D` | **선택한 셀 삭제** (두 번 연달아 누름) |
| `Z` | **직전 변경 실행 취소** (셀 삭제 직후에 누르면 복구) |
| `C` | **셀 복사** |
| `V` | **셀 붙여넣기** |
| `X` | **셀 잘라내기** |

### 연습 3 · 셀 추가, 복사, 삭제

1. 아래 코드 셀을 선택한 뒤 `B`로 연습용 셀을 추가합니다.
2. 새 셀을 선택하고 `C`를 누른 뒤 `V`를 눌러 복사본을 붙여넣습니다.
3. 복사본을 선택하고 `D`를 연달아 두 번 누른 뒤 `Z`를 눌러 복구합니다.


```python
print("셀 관리 단축키 연습용 셀입니다.")
```

## 4. 연습 · 셀 순서와 커널 상태

아래 준비 셀을 실행한 뒤, `unit_price`와 `quantity`를 곱해 `total_price`에 담고 메뉴와
금액을 출력하세요.

출력은 `김치찌개 18000`입니다.

준비 셀에서 수량을 `3`으로 바꾸고 계산 셀만 실행해 보세요. 이어서 두 셀을 순서대로 실행하고
결과를 비교합니다.

VS Code에서 커널을 재시작한 뒤 두 셀을 다시 실행해 보세요.

마지막으로 Markdown 셀을 한 개 추가해 `### 주문 기록` 제목과 확인한 결과를 적고 저장하세요.


```python
menu_name = "김치찌개"
unit_price = 9000
quantity = 2
```


```python

```

[이전 · uv와 Jupyter 시작하기](./00_intro.ipynb)

[다음 장 · 기본 문법](./01_syntax.ipynb)
