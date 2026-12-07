"""内存存储 —— 演示用的最小实现。

真实项目换成数据库时，**只改这个文件**，api.py 一行不用动。
这就是第十四课说的「cli 层只管 IO，逻辑进 counter」在 Web 里的版本：
api 层只管 HTTP，存储细节全在这里。
"""

from datetime import UTC, datetime

from .models import Todo, TodoCreate, TodoUpdate


class TodoNotFoundError(KeyError):
    """找不到。KeyError 子类，方便上层区分「业务性缺失」和「真的出 bug」。"""


class TodoStore:
    def __init__(self) -> None:
        self._items: dict[int, Todo] = {}
        self._next_id: int = 1

    def list_all(self) -> list[Todo]:
        return list(self._items.values())

    def get(self, todo_id: int) -> Todo:
        try:
            return self._items[todo_id]
        except KeyError as err:
            raise TodoNotFoundError(todo_id) from err

    def create(self, data: TodoCreate) -> Todo:
        todo = Todo(
            id=self._next_id,
            title=data.title,
            done=data.done,
            priority=data.priority,
            created_at=datetime.now(UTC),
        )
        self._items[todo.id] = todo
        self._next_id += 1
        return todo

    def update(self, todo_id: int, data: TodoUpdate) -> Todo:
        current = self.get(todo_id)
        # exclude_unset=True：只取「客户端真的传了」的字段，
        # 否则没传的字段会变成 None，把原值覆盖掉。
        changes = data.model_dump(exclude_unset=True)
        updated = current.model_copy(update=changes)
        self._items[todo_id] = updated
        return updated

    def delete(self, todo_id: int) -> None:
        if todo_id not in self._items:
            raise TodoNotFoundError(todo_id)
        del self._items[todo_id]
