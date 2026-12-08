"""数据库存储（SQLite + SQLAlchemy） —— 演示用的最小实现。

真实项目换成数据库时，**只改这个文件**，api.py 一行不用动。
这就是第十四课说的「cli 层只管 IO，逻辑进 counter」在 Web 里的版本：
api 层只管 HTTP，存储细节全在这里。
"""

from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, sessionmaker

from .db import SessionLocal
from .models import Todo, TodoCreate, TodoUpdate
from .orm import TodoRow


class TodoNotFoundError(KeyError):
    """找不到。KeyError 子类，方便上层区分「业务性缺失」和「真的出 bug」。"""


class TodoTitleExistsError(ValueError):
    """标题已存在。ValueError 子类 —— 语义是「值不合法」，不是「找不到」。"""


class TodoStore:
    def __init__(self, session_factory: sessionmaker[Session] = SessionLocal) -> None:
        self._session_factory = session_factory

    def list_all(self, done: bool | None = None) -> list[Todo]:
        with self._session_factory() as session:
            stmt = select(TodoRow)
            if done is not None:
                stmt = stmt.where(TodoRow.done == done)
            return [Todo.model_validate(r, from_attributes=True) for r in session.scalars(stmt)]

    def get(self, todo_id: int) -> Todo:
        with self._session_factory() as session:
            row = session.get(TodoRow, todo_id)
            if row is None:
                raise TodoNotFoundError(todo_id)
            return Todo.model_validate(row, from_attributes=True)

    def create(self, data: TodoCreate) -> Todo:
        row = TodoRow(
            title=data.title,
            done=data.done,
            priority=data.priority,
            created_at=datetime.now(UTC),
        )
        with self._session_factory() as session:
            try:
                session.add(row)
                session.commit()
            except IntegrityError as err:
                session.rollback()
                if "UNIQUE constraint failed" in str(err.orig):
                    raise TodoTitleExistsError(f"标题'{data.title}'已存在") from err
                raise
            return Todo.model_validate(row, from_attributes=True)

    def update(self, todo_id: int, data: TodoUpdate) -> Todo:
        with self._session_factory() as session:
            row = session.get(TodoRow, todo_id)
            if row is None:
                raise TodoNotFoundError(todo_id)
            try:
                for k, v in data.model_dump(exclude_unset=True).items():
                    if v is not None:
                        setattr(row, k, v)
                session.commit()
            except IntegrityError as err:
                session.rollback()
                if "UNIQUE constraint failed" in str(err.orig):
                    raise TodoTitleExistsError(f"标题'{data.title}'已存在") from err
                raise
            return Todo.model_validate(row, from_attributes=True)

    def delete(self, todo_id: int) -> None:
        with self._session_factory() as session:
            row = session.get(TodoRow, todo_id)
            if row is None:
                raise TodoNotFoundError(todo_id)
            try:
                session.delete(row)
                session.commit()
            except IntegrityError:
                session.rollback()
                raise
