"""数据库存储（SQLite + SQLAlchemy） —— 演示用的最小实现。

真实项目换成数据库时，**只改这个文件**，api.py 一行不用动。
这就是第十四课说的「cli 层只管 IO，逻辑进 counter」在 Web 里的版本：
api 层只管 HTTP，存储细节全在这里。
"""

from datetime import UTC, datetime

from sqlalchemy import Select, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from .db import SessionLocal
from .models import Todo, TodoCreate, TodoUpdate
from .orm import TodoRow


def _list_stmt(
    owner: str,
    done: bool | None,
    limit: int,
    offset: int,
) -> Select[TodoRow]:
    """拼装 list_all 的查询语句。

    抽成模块级函数是为了能被测试直接检查（分页必须有确定的 ORDER BY，
    而 SQLite 缺 ORDER BY 时仍按 rowid 返回，行为断言测不出差异）。
    """
    stmt = select(TodoRow).where(TodoRow.owner == owner)
    if done is not None:
        stmt = stmt.where(TodoRow.done == done)
    return stmt.order_by(TodoRow.id).limit(limit).offset(offset)


class TodoNotFoundError(KeyError):
    """找不到。KeyError 子类，方便上层区分「业务性缺失」和「真的出 bug」。"""


class TodoTitleExistsError(ValueError):
    """标题已存在。ValueError 子类 —— 语义是「值不合法」，不是「找不到」。"""


def _is_title_conflict(err: IntegrityError) -> bool:
    orig = err.orig
    if getattr(orig, "sqlstate", None) == "23505":
        # PG：消息形如 duplicate key ... constraint "ix_todos_title"
        return "ix_todos_title" in str(orig)
    if getattr(orig, "sqlite_errorname", None) == "SQLITE_CONSTRAINT_UNIQUE":
        # SQLite：消息形如 UNIQUE constraint failed: todos.title
        return "todos.title" in str(orig)
    return False


class TodoStore:
    def __init__(self, session_factory: async_sessionmaker[AsyncSession] = SessionLocal) -> None:
        self._session_factory = session_factory

    async def list_all(
        self,
        owner: str,
        done: bool | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> list[Todo]:
        async with self._session_factory() as session:
            rows = await session.scalars(_list_stmt(owner, done, limit, offset))
            return [Todo.model_validate(r, from_attributes=True) for r in rows]

    async def get(self, todo_id: int, owner: str) -> Todo:
        async with self._session_factory() as session:
            row = await session.get(TodoRow, todo_id)
            if row is None or row.owner != owner:
                raise TodoNotFoundError(todo_id)
            return Todo.model_validate(row, from_attributes=True)

    async def create(self, data: TodoCreate, owner: str) -> Todo:
        row = TodoRow(
            title=data.title,
            done=data.done,
            priority=data.priority,
            created_at=datetime.now(UTC),
            due_date=data.due_date,
            owner=owner,
        )
        async with self._session_factory() as session:
            try:
                session.add(row)
                await session.commit()
            except IntegrityError as err:
                await session.rollback()
                if _is_title_conflict(err):
                    raise TodoTitleExistsError(f"标题'{data.title}'已存在") from err

                raise
            return Todo.model_validate(row, from_attributes=True)

    async def update(self, todo_id: int, data: TodoUpdate, owner: str) -> Todo:
        async with self._session_factory() as session:
            row = await session.get(TodoRow, todo_id)
            if row is None or row.owner != owner:
                raise TodoNotFoundError(todo_id)
            try:
                nullable = {c.name: c.nullable for c in TodoRow.__table__.columns}
                for k, v in data.model_dump(exclude_unset=True).items():
                    if v is None and not nullable.get(k, False):
                        continue  # 非空字段收到 null → 忽略
                    setattr(row, k, v)
                await session.commit()
            except IntegrityError as err:
                await session.rollback()
                if _is_title_conflict(err):
                    raise TodoTitleExistsError(f"标题'{data.title}'已存在") from err
                raise
            return Todo.model_validate(row, from_attributes=True)

    async def delete(self, todo_id: int, owner: str) -> None:
        async with self._session_factory() as session:
            row = await session.get(TodoRow, todo_id)
            if row is None or row.owner != owner:
                raise TodoNotFoundError(todo_id)
            await session.delete(row)
            await session.commit()
