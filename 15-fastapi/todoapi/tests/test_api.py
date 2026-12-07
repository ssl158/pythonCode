"""API 测试 —— 用 TestClient 在进程内跑，不需要真的起服务器。

关键在 client 这个 fixture：它把 get_store 整体替换成一个新的 TodoStore，
所以每个测试都从「空数据库」开始，互不污染。
"""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from todoapi.api import get_store
from todoapi.app import app
from todoapi.store import TodoStore


@pytest.fixture
def client() -> Iterator[TestClient]:
    """每个测试一个全新的 store，靠依赖覆盖实现。

    ⚠️ 必须用闭包抓住【同一个实例】。
    如果直接写 app.dependency_overrides[get_store] = TodoStore（类本身），
    FastAPI 每个请求都会调一次 TodoStore() 新建空 store ——
    POST 存在 A 里、GET 从 B 里查，必然 404，而且看起来像「路由写错了」。

    用 `with TestClient(app)` 而不是直接 `TestClient(app)`：
    这样会触发 startup / shutdown 事件（以后加数据库连接池时是必需的）。
    """
    store = TodoStore()

    def override() -> TodoStore:
        return store

    app.dependency_overrides[get_store] = override
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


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
