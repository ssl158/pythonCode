import pytest
from httpx2 import AsyncClient


async def test_patch_ignore_null_priority(client: AsyncClient) -> None:
    created_id = (await client.post("/todos", json={"title": "a", "priority": 1})).json()["id"]
    r = await client.patch(f"/todos/{created_id}", json={"priority": None})
    assert r.status_code == 200
    body = r.json()
    assert body["priority"] == 1


@pytest.mark.parametrize("value", [None, "bob"])
async def test_patch_cannot_change_owner(client: AsyncClient, value: str | None) -> None:
    """owner 不可通过 PATCH 修改 —— 任务归属只能由服务端决定。"""
    created_id = (await client.post("/todos", json={"title": "a"})).json()["id"]
    r = await client.patch(f"/todos/{created_id}", json={"owner": value})
    assert r.status_code == 422
    body = r.json()
    assert body["detail"][0]["loc"] == ["body", "owner"]
    assert body["detail"][0]["type"] == "extra_forbidden"


async def test_post_create_with_invalid_field(client: AsyncClient) -> None:
    r = await client.post("/todos", json={"title": "a", "priorit": "alice"})
    assert r.status_code == 422
    body = r.json()
    assert body["detail"][0]["loc"] == ["body", "priorit"]


async def test_post_title_whitespace_trimmed(client: AsyncClient) -> None:
    r = await client.post("/todos", json={"title": "  a  "})
    assert r.status_code == 201
    body = r.json()
    assert body["title"] == "a"


async def test_post_empty_whitespace_title_rejected(client: AsyncClient) -> None:
    r = await client.post("/todos", json={"title": "   "})
    assert r.status_code == 422
    body = r.json()
    assert body["detail"][0]["loc"] == ["body", "title"]


async def test_patch_empty_payload_rejected(client: AsyncClient) -> None:
    created_id = (await client.post("/todos", json={"title": "a"})).json()["id"]
    r = await client.patch(f"/todos/{created_id}", json={})
    assert r.status_code == 422


async def test_patch_extra_field_forbidden(client: AsyncClient) -> None:
    created_id = (await client.post("/todos", json={"title": "a"})).json()["id"]
    r = await client.patch(f"/todos/{created_id}", json={"xxx": 1})
    assert r.status_code == 422
    body = r.json()
    assert body["detail"][0]["loc"] == ["body", "xxx"]


@pytest.mark.parametrize(
    ("payload", "expected_status", "expected_priority"),
    [
        ({"title": "a"}, 201, 3),
        ({"title": "a", "priority": 1}, 201, 1),
        ({"title": "a", "priority": 0}, 422, None),
        ({"title": "a", "priority": 6}, 422, None),
    ],
)
async def test_create_priority(
    client: AsyncClient,
    payload: dict[str, object],
    expected_status: int,
    expected_priority: int | None,
) -> None:
    r = await client.post("/todos", json=payload)
    assert r.status_code == expected_status
    if expected_priority is not None:
        assert r.json()["priority"] == expected_priority


@pytest.mark.parametrize(
    ("payload", "expected_status", "expected_priority"),
    [
        ({"priority": 1}, 200, 1),
        ({"priority": 0}, 422, None),
        ({"priority": 6}, 422, None),
    ],
)
async def test_patch_rejects_invalid_priority(
    client: AsyncClient,
    payload: dict[str, object],
    expected_status: int,
    expected_priority: int | None,
) -> None:
    """PATCH 的 priority 边界 —— 和 POST 是两套模型，必须分开测。"""
    created_id = (await client.post("/todos", json={"title": "a"})).json()["id"]
    r = await client.patch(f"/todos/{created_id}", json=payload)
    assert r.status_code == expected_status
    body = r.json()
    if expected_priority is not None:
        assert body["priority"] == expected_priority
    else:
        assert body["detail"][0]["loc"] == ["body", "priority"]


async def test_patch_null_priority_is_ignored(client: AsyncClient) -> None:
    """PATCH 传 null 不改变字段 —— 内层永远不产生违反 Todo 契约的对象。"""
    created = (await client.post("/todos", json={"title": "a", "priority": 1})).json()
    r = await client.patch(f"/todos/{created['id']}", json={"priority": None})
    assert r.status_code == 200
    assert r.json()["priority"] == 1  # 保持原值，不是 null
