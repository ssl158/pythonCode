from datetime import UTC, datetime

from httpx2 import AsyncClient


async def test_create_task_with_only_title_defaults(client: AsyncClient) -> None:
    r = await client.post("/todos", json={"title": "a"})
    assert r.status_code == 201
    body = r.json()
    print(body)
    assert body["due_date"] is None
    assert body["owner"] == "alice"


async def test_create_task_with_all_fields(client: AsyncClient) -> None:
    r = await client.post(
        "/todos",
        json={"title": "a", "due_date": "2026-12-20T10:00:00+00:00"},
    )
    assert r.status_code == 201
    body = r.json()
    assert body["due_date"] == "2026-12-20T10:00:00Z"
    assert body["owner"] == "alice"


async def test_patch_update_due_date_success(client: AsyncClient) -> None:
    created_id = (
        await client.post(
            "/todos",
            json={
                "title": "a",
                "due_date": "2026-12-20T10:00:00+00:00",
            },
        )
    ).json()["id"]
    r = await client.patch(f"/todos/{created_id}", json={"due_date": "2026-12-25T09:00:00+00:00"})
    assert r.status_code == 200
    body = r.json()
    assert datetime.fromisoformat(body["due_date"]) == datetime(2026, 12, 25, 9, 0, tzinfo=UTC)


async def test_patch_due_date_to_none(client: AsyncClient) -> None:
    created_id = (
        await client.post(
            "/todos",
            json={
                "title": "a",
                "due_date": "2026-12-20T10:00:00+00:00",
            },
        )
    ).json()["id"]
    r = await client.patch(f"/todos/{created_id}", json={"due_date": None})
    assert r.status_code == 200
    body = r.json()
    assert body["due_date"] is None


async def test_create_reject_naive_datetime(client: AsyncClient) -> None:
    r = await client.post("/todos", json={"title": "a", "due_date": "2026-12-20T10:00:00"})
    assert r.status_code == 422
    body = r.json()
    assert body["detail"][0]["type"] == "timezone_aware"


async def test_create_reject_past_datetime(client: AsyncClient) -> None:
    r = await client.post("/todos", json={"title": "a", "due_date": "2020-01-01T00:00:00+00:00"})
    assert r.status_code == 422
    body = r.json()
    assert body["detail"][0]["type"] == "datetime_future"


async def test_create_accept_future_datetime(client: AsyncClient) -> None:
    r = await client.post("/todos", json={"title": "a", "due_date": "2030-01-01T00:00:00+00:00"})
    assert r.status_code == 201
    body = r.json()
    assert datetime.fromisoformat(body["due_date"]) == datetime(2030, 1, 1, 0, 0, tzinfo=UTC)


async def test_update_accept_past_datetime_intentional_asymmetry(
    client: AsyncClient,
) -> None:
    created_id = (
        await client.post(
            "/todos",
            json={
                "title": "a",
                "due_date": "2026-12-20T10:00:00+00:00",
            },
        )
    ).json()["id"]
    r = await client.patch(f"/todos/{created_id}", json={"due_date": "2020-01-01T00:00:00+00:00"})
    assert r.status_code == 200
    body = r.json()
    assert datetime.fromisoformat(body["due_date"]) == datetime(2020, 1, 1, 0, 0, tzinfo=UTC)
