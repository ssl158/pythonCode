"""数据库连接层 —— Engine / Base / Session 工厂。

Python 3.14 + SQLAlchemy 2.x。依赖：uv add sqlalchemy
"""

from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# 数据库文件放在项目根(15-fastapi/todoapi/tode.db), 不进src
DB_PATH = Path(__file__).resolve().parents[2] / "todo.db"

engine = create_engine(
    f"sqlite:///{DB_PATH.as_posix()}",  # 必须正斜杠；Windows 反斜杠会让 URL 解析失败
    connect_args={"check_same_thread": False},  # FastAPI 的同步路由跑在线程池里，必需
    echo=False,  # 改成 True 可以看到 SQLAlchemy 生成的每一条 SQL
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False  # commit 后对象不过期，否则响应序列化时会 DetachedInstanceError
)


class Base(DeclarativeBase):
    """所有 ORM 模型的父类，持有 metadata。"""
