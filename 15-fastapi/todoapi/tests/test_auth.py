from httpx2 import AsyncClient


async def test_list_requires_token(raw_client: AsyncClient) -> None:
    """没带 token → 我们自己抛 401，不是框架兜的。

    断言 detail 而不是只断言状态码：HTTPBearer 默认 auto_error=True 时
    框架也返回 401 + 同样的 WWW-Authenticate，只有 detail 能区分谁抛的。
    """
    r = await raw_client.get("/todos")
    assert r.status_code == 401
    assert r.headers["www-authenticate"] == "Bearer"
    assert r.json()["detail"] == "无效或缺失的令牌"


async def test_list_rejects_bad_token(raw_client: AsyncClient) -> None:
    r = await raw_client.get("/todos", headers={"Authorization": "Bearer not-a-real-token"})
    assert r.status_code == 401


async def test_list_accepts_valid_token(raw_client: AsyncClient) -> None:
    r = await raw_client.get("/todos", headers={"Authorization": "Bearer alice-token"})
    assert r.status_code == 200
    assert r.json() == []


async def test_todos_are_isolated_between_users(raw_client: AsyncClient) -> None:
    """alice 建的任务，bob 的列表里看不到。"""
    alice = {"Authorization": "Bearer alice-token"}
    bob = {"Authorization": "Bearer bob-token"}
    await raw_client.post("/todos", json={"title": "alice 的任务"}, headers=alice)
    assert len((await raw_client.get("/todos", headers=alice)).json()) == 1
    assert (await raw_client.get("/todos", headers=bob)).json() == []


async def test_cannot_read_others_todo(raw_client: AsyncClient) -> None:
    """读别人的 todo → 404，不是 403（不泄露存在性）。"""
    alice = {"Authorization": "Bearer alice-token"}
    bob = {"Authorization": "Bearer bob-token"}
    created = (await raw_client.post("/todos", json={"title": "a"}, headers=alice)).json()
    r = await raw_client.get(f"/todos/{created['id']}", headers=bob)
    assert r.status_code == 404


async def test_create_cannot_forge_owner(raw_client: AsyncClient) -> None:
    """客户端不能在 body 里声明 owner —— 只能由 token 决定。"""
    r = await raw_client.post(
        "/todos",
        json={"title": "a", "owner": "bob"},
        headers={"Authorization": "Bearer alice-token"},
    )
    assert r.status_code == 422
    assert r.json()["detail"][0]["type"] == "extra_forbidden"
