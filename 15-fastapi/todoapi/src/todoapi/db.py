"""数据库连接层 —— Engine / Base / Session 工厂（异步版）。

Python 3.14 + SQLAlchemy 2.1
连接串由环境变量 DATABASE_URL 决定，未设置时回落到本地 SQLite 文件。
"""

import os
from pathlib import Path

from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

# 数据库文件放在项目根(15-fastapi/todoapi/tode.db), 不进src
DB_PATH = Path(__file__).resolve().parents[2] / "todo.db"

# 唯一真相源: 应用 / alembic / 测试 全部读者一个常量
DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    f"sqlite+aiosqlite:///{DB_PATH.as_posix()}",  # 必须正斜杠
)

# connect_args 是方言专属的：SQLite 要 check_same_thread，asyncpg 不认这个参数，
# 传过去会 TypeError: connect() got an unexpected keyword argument
_connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_async_engine(
    DATABASE_URL,
    connect_args=_connect_args,
    echo=False,  # 改成 True 可以看到 SQLAlchemy 生成的每一条 SQL
)

SessionLocal = async_sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False,  # commit 后对象不过期，否则响应序列化时会 DetachedInstanceError
)


class Base(DeclarativeBase):
    """所有 ORM 模型的父类，持有 metadata。"""
