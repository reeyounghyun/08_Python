from dataclasses import dataclass

# @dataclass : init 같은 기본 메서드를 자동으로 만들어 준다

@dataclass
class Todo:
    id: int
    task: str
    completed: bool = False
