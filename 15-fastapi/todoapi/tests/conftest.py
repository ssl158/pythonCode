"""测试公共装配 —— pytest 会自动发现本文件的 fixture，测试文件里不需要 import。

用它一次性解决三件事：
1. 建库逻辑只写一遍（原来 client 和 _make_client 各写了一份）
2. fixture 集中在文件顶部，读者一眼看全
3. with_auth 参数化出两份客户端，而不是复制两份
"""

import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import pytest
from httpx2 import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.pool import StaticPool

from todoapi.api import get_store
from todoapi.app import app
from todoapi.auth import get_current_user
from todoapi.db import Base
from todoapi.store import TodoStore


@asynccontextmanager
async def _make_client(*, with_auth: bool) -> AsyncIterator[AsyncClient]:
    """建一个全新的内存库 + 客户端。

    with_auth=False 时不替换 get_current_user，请求会真的走认证逻辑 ——
    专门给 test_auth.py 用（override 掉的部分永远没人测，判据 13）。
    """
    db_url = os.environ.get("TEST_DATABASE_URL", "sqlite+aiosqlite://")

    if "sqlite" not in db_url.lower() and "test" not in db_url.lower():
        pytest.exit(f"TEST_DATABASE_URL ({db_url}) 既不是 SQLite 也不包含 'test' 字样")
    if "sqlite" in db_url.lower():
        engine = create_async_engine(
            db_url,
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
    else:
        engine = create_async_engine(db_url)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    factory = async_sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    store = TodoStore(factory)

    app.dependency_overrides[get_store] = lambda: store
    if with_auth:
        app.dependency_overrides[get_current_user] = lambda: "alice"

    transport = ASGITransport(app=app)
    try:
        async with AsyncClient(transport=transport, base_url="http://test") as c:
            yield c
    finally:
        app.dependency_overrides.clear()
        await engine.dispose()


@pytest.fixture
async def client() -> AsyncIterator[AsyncClient]:
    """已注入 alice 身份的客户端 —— 绝大多数业务测试用它。"""
    async with _make_client(with_auth=True) as c:
        yield c


@pytest.fixture
async def raw_client() -> AsyncIterator[AsyncClient]:
    """不注入身份的客户端 —— 只给 test_auth.py 用。"""
    async with _make_client(with_auth=False) as c:
        yield c


@pytest.fixture
async def two_todos(client: AsyncClient) -> AsyncClient:
    """一真一假两条，供 done 过滤与标题冲突测试用。"""
    await client.post("/todos", json={"title": "a", "done": True})
    await client.post("/todos", json={"title": "b", "done": False})
    return client
