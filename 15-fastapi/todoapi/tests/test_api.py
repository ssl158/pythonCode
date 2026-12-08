"""API 测试 —— 用 TestClient 在进程内跑，不需要真的起服务器。

关键在 client 这个 fixture：它把 get_store 整体替换成一个新的 TodoStore，
所以每个测试都从「空数据库」开始，互不污染。
"""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import StaticPool, create_engine
from sqlalchemy.orm import sessionmaker

from todoapi.api import get_store
from todoapi.app import app
from todoapi.db import Base
from todoapi.store import TodoStore


@pytest.fixture
def client() -> Iterator[TestClient]:
    """每个测试一个全新的【内存数据库】，靠依赖覆盖实现隔离。"""
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    factory = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    store = TodoStore(factory)

    def override() -> TodoStore:
        return store

    app.dependency_overrides[get_store] = override
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
    engine.dispose()


def test_health(client: TestClient) -> None:
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_list_is_empty_at_start(client: TestClient) -> None:
    r = client.get("/todos")
    assert r.status_code == 200
    assert r.json() == []


def test_create_todo(client: TestClient) -> None:
    r = client.post("/todos", json={"title": "写第十五课的作业"})
    assert r.status_code == 201
    body = r.json()
    assert body["id"] == 1
    assert body["title"] == "写第十五课的作业"
    assert body["done"] is False
    assert "created_at" in body


def test_create_rejects_empty_title(client: TestClient) -> None:
    """空标题被 pydantic 挡住 —— 注意这里 Python 代码一行校验都没写。"""
    r = client.post("/todos", json={"title": ""})
    assert r.status_code == 422


def test_create_rejects_too_long_title(client: TestClient) -> None:
    r = client.post("/todos", json={"title": "x" * 101})
    assert r.status_code == 422


def test_create_rejects_wrong_type(client: TestClient) -> None:
    """布尔字段传 2 —— 宽松模式下转换不了，422。

    注意 "yes" / "no" / "on" / "off" / 1 / 0 是【会被接受】的，
    pydantic v2 的宽松模式认这些。要一律拒绝得用 ConfigDict(strict=True)。
    """
    r = client.post("/todos", json={"title": "x", "done": 2})
    assert r.status_code == 422


def test_get_one(client: TestClient) -> None:
    created = client.post("/todos", json={"title": "a"}).json()
    r = client.get(f"/todos/{created['id']}")
    print(r.json())
    assert r.status_code == 200
    assert r.json()["title"] == "a"


def test_get_missing_returns_404(client: TestClient) -> None:
    r = client.get("/todos/999")
    assert r.status_code == 404
    assert "不存在" in r.json()["detail"]


def test_patch_only_changes_given_fields(client: TestClient) -> None:
    created = client.post("/todos", json={"title": "原标题"}).json()

    r = client.patch(f"/todos/{created['id']}", json={"done": True})
    assert r.status_code == 200
    body = r.json()
    assert body["done"] is True
    assert body["title"] == "原标题"  # 没传的字段必须保留


def test_delete_then_get_404(client: TestClient) -> None:
    created = client.post("/todos", json={"title": "待删"}).json()
    assert client.delete(f"/todos/{created['id']}").status_code == 204
    assert client.get(f"/todos/{created['id']}").status_code == 404


def test_data_persists_within_one_client(client: TestClient) -> None:
    """同一个 client 的多次请求共享【同一个】store 实例。

    这条是 fixture 写对没写对的判官：
    如果依赖覆盖每请求新建 store，这里第二条断言就会拿到空列表。
    """
    assert client.post("/todos", json={"title": "a"}).status_code == 201
    assert len(client.get("/todos").json()) == 1
    assert client.post("/todos", json={"title": "b"}).json()["id"] == 2


def test_new_client_starts_empty(client: TestClient) -> None:
    """换一个测试 = 换一个 client = 换一个 store。

    和 test_list_is_empty_at_start 是一对：那条无论前面跑过什么，
    拿到的都是空列表，说明测试之间真的隔离了。
    """
    assert client.get("/todos").json() == []


@pytest.mark.parametrize(
    ("payload", "expected_status", "expected_priority"),
    [
        ({"title": "a"}, 201, 3),
        ({"title": "a", "priority": 1}, 201, 1),
        ({"title": "a", "priority": 0}, 422, None),
        ({"title": "a", "priority": 6}, 422, None),
    ],
)
def test_create_priority(
    client: TestClient,
    payload: dict[str, object],
    expected_status: int,
    expected_priority: int | None,
) -> None:
    r = client.post("/todos", json=payload)
    assert r.status_code == expected_status
    if expected_priority is not None:
        assert r.json()["priority"] == expected_priority


def test_patch_priority(client: TestClient) -> None:
    created_id = client.post("/todos", json={"title": "a"}).json()["id"]
    r = client.patch(f"/todos/{created_id}", json={"priority": 5})
    assert r.status_code == 200
    assert r.json()["priority"] == 5


def test_patch_client_error_id(client: TestClient) -> None:
    client.post("/todos", json={"title": "a"})
    r = client.patch("/todos/2", json={"priority": 5})
    assert r.status_code == 404
    body = r.json()
    assert body["detail"] == "todo 2 不存在"


@pytest.mark.parametrize(
    ("payload", "expected_status", "expected_priority"),
    [
        ({"priority": 1}, 200, 1),
        ({"priority": 0}, 422, None),
        ({"priority": 6}, 422, None),
    ],
)
def test_patch_rejects_invalid_priority(
    client: TestClient,
    payload: dict[str, object],
    expected_status: int,
    expected_priority: int | None,
) -> None:
    """PATCH 的 priority 边界 —— 和 POST 是两套模型，必须分开测。"""
    created_id = client.post("/todos", json={"title": "a"}).json()["id"]
    r = client.patch(f"/todos/{created_id}", json=payload)
    assert r.status_code == expected_status
    body = r.json()
    if expected_priority is not None:
        assert body["priority"] == expected_priority
    else:
        assert body["detail"][0]["loc"] == ["body", "priority"]


def test_patch_null_priority_is_ignored(client: TestClient) -> None:
    """PATCH 传 null 不改变字段 —— 内层永远不产生违反 Todo 契约的对象。"""
    created = client.post("/todos", json={"title": "a", "priority": 1}).json()
    r = client.patch(f"/todos/{created['id']}", json={"priority": None})
    assert r.status_code == 200
    assert r.json()["priority"] == 1  # 保持原值，不是 null


@pytest.fixture
def two_todos(client: TestClient) -> TestClient:
    """一真一假两条，供过滤测试用。"""
    client.post("/todos", json={"title": "a", "done": True})
    client.post("/todos", json={"title": "b", "done": False})
    return client


@pytest.mark.parametrize(
    ("query", "expected_status", "expected_count", "expected_done"),
    [
        ("done=true", 200, 1, True),
        ("", 200, 2, None),
        ("done=false", 200, 1, False),
    ],
)
def test_list_filter_by_done(
    two_todos: TestClient,
    query: str,
    expected_status: int,
    expected_count: int,
    expected_done: bool | None,
) -> None:
    """三种取值：不传 / true / false。

    预先造两条，一条 done=True 一条 False，才能区分"过滤了"和"什么都没过滤"。
    只造一条的话，`?done=true` 返回 1 条 —— 但全量查询也返回 1 条，测不出区别。
    """
    r = two_todos.get(f"/todos?{query}")
    body = r.json()
    assert r.status_code == expected_status
    assert len(body) == expected_count
    if expected_count == 1:
        assert body[0]["done"] is expected_done


def test_list_filter_rejects_non_bool(two_todos: TestClient) -> None:
    """?done=abc -> 422，且 loc 指向 query.done（不是 body）。"""
    r = two_todos.get("/todos?done=abc")
    assert r.status_code == 422
    assert r.json()["detail"][0]["loc"] == ["query", "done"]


def test_list_filter_empty_value_is_422(two_todos: TestClient) -> None:
    """?done= 空值 -> 422。这是实测行为，写进测试固化下来。"""
    r = two_todos.get("/todos?done=")
    assert r.status_code == 422
    assert r.json()["detail"][0]["loc"] == ["query", "done"]


def test_post_title_duplication_is_409(client: TestClient) -> None:
    client.post("/todos", json={"title": "a"})
    r = client.post("/todos", json={"title": "a"})
    assert r.status_code == 409
    assert r.json()["detail"] == "标题'a'已存在"


def test_create_different_titles_ok(client: TestClient) -> None:
    r1 = client.post("/todos", json={"title": "a"})
    r2 = client.post("/todos", json={"title": "b"})
    assert r1.status_code == 201
    assert r2.status_code == 201


def test_patch_existence_title_is_409(two_todos: TestClient) -> None:
    r = two_todos.patch("/todos/2", json={"title": "a"})
    assert r.status_code == 409
    body = r.json()
    assert body["detail"] == "标题'a'已存在"


def test_patch_title_to_my_title(two_todos: TestClient) -> None:
    r = two_todos.patch("/todos/1", json={"title": "a"})
    assert r.status_code == 200
    assert r.json()["title"] == "a"
