import pytest
from httpx2 import AsyncClient


@pytest.mark.parametrize(
    ("query", "expected_status", "expected_count", "expected_done"),
    [
        ("done=true", 200, 1, True),
        ("", 200, 2, None),
        ("done=false", 200, 1, False),
    ],
)
async def test_list_filter_by_done(
    two_todos: AsyncClient,
    query: str,
    expected_status: int,
    expected_count: int,
    expected_done: bool | None,
) -> None:
    """三种取值：不传 / true / false。

    预先造两条，一条 done=True 一条 False，才能区分"过滤了"和"什么都没过滤"。
    只造一条的话，`?done=true` 返回 1 条 —— 但全量查询也返回 1 条，测不出区别。
    """
    r = await two_todos.get(f"/todos?{query}")
    body = r.json()
    print(body)
    assert r.status_code == expected_status
    assert len(body) == expected_count
    if expected_count == 1:
        assert body[0]["done"] is expected_done


async def test_list_filter_rejects_non_bool(two_todos: AsyncClient) -> None:
    """?done=abc -> 422，且 loc 指向 query.done（不是 body）。"""
    r = await two_todos.get("/todos?done=abc")
    assert r.status_code == 422
    assert r.json()["detail"][0]["loc"] == ["query", "done"]


async def test_list_filter_empty_value_is_422(two_todos: AsyncClient) -> None:
    """?done= 空值 -> 422。这是实测行为，写进测试固化下来。"""
    r = await two_todos.get("/todos?done=")
    assert r.status_code == 422
    assert r.json()["detail"][0]["loc"] == ["query", "done"]


async def test_pagination_limit_returns_correct_items(client: AsyncClient) -> None:
    await client.post("/todos", json={"title": "a"})
    await client.post("/todos", json={"title": "b"})
    await client.post("/todos", json={"title": "c"})

    r = await client.get("/todos?limit=2")
    assert r.status_code == 200
    body = r.json()
    assert len(body) == 2
    assert body[0]["id"] == 1
    assert body[1]["id"] == 2


async def test_pagination_limit_and_offset(client: AsyncClient) -> None:
    await client.post("/todos", json={"title": "a"})
    await client.post("/todos", json={"title": "b"})
    await client.post("/todos", json={"title": "c"})

    r = await client.get("/todos?limit=2&offset=2")
    assert r.status_code == 200
    body = r.json()
    assert len(body) == 1
    assert body[0]["id"] == 3


async def test_pagination_invalid_limit_zero(client: AsyncClient) -> None:
    await client.post("/todos", json={"title": "a"})
    r = await client.get("/todos?limit=0")
    assert r.status_code == 422
    body = r.json()
    assert body["detail"][0]["loc"] == ["query", "limit"]


async def test_pagination_limit_exceeds_maximum(client: AsyncClient) -> None:
    await client.post("/todos", json={"title": "a"})
    r = await client.get("/todos?limit=101")
    assert r.status_code == 422
    body = r.json()
    assert body["detail"][0]["loc"] == ["query", "limit"]


async def test_pagination_negative_offset_rejected(client: AsyncClient) -> None:
    await client.post("/todos", json={"title": "a"})
    r = await client.get("/todos?offset=-1")
    assert r.status_code == 422
    body = r.json()
    assert body["detail"][0]["loc"] == ["query", "offset"]


async def test_filtering_combined_with_pagination(client: AsyncClient) -> None:
    await client.post("/todos", json={"title": "a", "done": True})
    await client.post("/todos", json={"title": "b", "done": False})
    await client.post("/todos", json={"title": "c", "done": True})

    r = await client.get("/todos?done=false&limit=1")
    assert r.status_code == 200
    assert r.json()[0]["id"] == 2
