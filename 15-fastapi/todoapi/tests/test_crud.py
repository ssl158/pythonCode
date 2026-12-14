from httpx2 import AsyncClient


async def test_list_is_empty_at_start(client: AsyncClient) -> None:
    r = await client.get("/todos")
    assert r.status_code == 200
    assert r.json() == []


async def test_create_todo(client: AsyncClient) -> None:
    r = await client.post("/todos", json={"title": "写第十五课的作业"})
    assert r.status_code == 201
    body = r.json()
    assert body["id"] == 1
    assert body["title"] == "写第十五课的作业"
    assert body["done"] is False
    assert "created_at" in body


async def test_create_rejects_empty_title(client: AsyncClient) -> None:
    """空标题被 pydantic 挡住 —— 注意这里 Python 代码一行校验都没写。"""
    r = await client.post("/todos", json={"title": ""})
    assert r.status_code == 422


async def test_create_rejects_too_long_title(client: AsyncClient) -> None:
    r = await client.post("/todos", json={"title": "x" * 101})
    assert r.status_code == 422


async def test_create_rejects_wrong_type(client: AsyncClient) -> None:
    """布尔字段传 2 —— 宽松模式下转换不了，422。

    注意 "yes" / "no" / "on" / "off" / 1 / 0 是【会被接受】的，
    pydantic v2 的宽松模式认这些。要一律拒绝得用 ConfigDict(strict=True)。
    """
    r = await client.post("/todos", json={"title": "x", "done": 2})
    assert r.status_code == 422


async def test_get_one(client: AsyncClient) -> None:
    created = (await client.post("/todos", json={"title": "a"})).json()
    r = await client.get(f"/todos/{created['id']}")
    print(r.json())
    assert r.status_code == 200
    assert r.json()["title"] == "a"


async def test_get_missing_returns_404(client: AsyncClient) -> None:
    r = await client.get("/todos/999")
    assert r.status_code == 404
    assert "不存在" in r.json()["detail"]


async def test_patch_only_changes_given_fields(client: AsyncClient) -> None:
    created = (await client.post("/todos", json={"title": "原标题"})).json()

    r = await client.patch(f"/todos/{created['id']}", json={"done": True})
    assert r.status_code == 200
    body = r.json()
    assert body["done"] is True
    assert body["title"] == "原标题"  # 没传的字段必须保留


async def test_delete_then_get_404(client: AsyncClient) -> None:
    created = (await client.post("/todos", json={"title": "待删"})).json()
    assert (await client.delete(f"/todos/{created['id']}")).status_code == 204
    assert (await client.get(f"/todos/{created['id']}")).status_code == 404


async def test_data_persists_within_one_client(client: AsyncClient) -> None:
    """同一个 client 的多次请求共享【同一个】store 实例。

    这条是 fixture 写对没写对的判官：
    如果依赖覆盖每请求新建 store，这里第二条断言就会拿到空列表。
    """
    assert (await client.post("/todos", json={"title": "a"})).status_code == 201
    assert len((await client.get("/todos")).json()) == 1
    assert (await client.post("/todos", json={"title": "b"})).json()["id"] == 2


async def test_new_client_starts_empty(client: AsyncClient) -> None:
    """换一个测试 = 换一个 client = 换一个 store。

    和 test_list_is_empty_at_start 是一对：那条无论前面跑过什么，
    拿到的都是空列表，说明测试之间真的隔离了。
    """
    assert (await client.get("/todos")).json() == []


async def test_patch_priority(client: AsyncClient) -> None:
    created_id = (await client.post("/todos", json={"title": "a"})).json()["id"]
    r = await client.patch(f"/todos/{created_id}", json={"priority": 5})
    assert r.status_code == 200
    assert r.json()["priority"] == 5


async def test_patch_client_error_id(client: AsyncClient) -> None:
    await client.post("/todos", json={"title": "a"})
    r = await client.patch("/todos/2", json={"priority": 5})
    assert r.status_code == 404
    body = r.json()
    assert body["detail"] == "todo 2 不存在"


async def test_delete_missing_todo_returns_404(client: AsyncClient) -> None:
    """删不存在的 id -> 404"""
    r = await client.delete("/todos/9999")
    assert r.status_code == 404


async def test_cannot_delete_others_todo(raw_client: AsyncClient) -> None:
    # 1) bob 删 alice 的 → 404
    # 2) alice 自己还能读到它 → 200   ← 这条才是真正的断言
    create_id = (
        await raw_client.post(
            "/todos",
            json={"title": "alice 的私有任务"},  # 字段名按你的 schema 调整
            headers={"Authorization": "Bearer alice-token"},
        )
    ).json()["id"]

    delete_resp = await raw_client.delete(
        f"/todos/{create_id}",
        headers={"Authorization": "Bearer bob-token"},
    )
    assert delete_resp.status_code == 404

    get_resp = await raw_client.get(
        f"/todos/{create_id}",
        headers={"Authorization": "Bearer alice-token"},
    )
    assert get_resp.status_code == 200
    assert get_resp.json()["id"] == create_id
