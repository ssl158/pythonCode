from httpx2 import AsyncClient


async def test_post_title_duplication_is_409(client: AsyncClient) -> None:
    await client.post("/todos", json={"title": "a"})
    r = await client.post("/todos", json={"title": "a"})
    assert r.status_code == 409
    assert r.json()["detail"] == "标题'a'已存在"


async def test_create_different_titles_ok(client: AsyncClient) -> None:
    r1 = await client.post("/todos", json={"title": "a"})
    r2 = await client.post("/todos", json={"title": "b"})
    assert r1.status_code == 201
    assert r2.status_code == 201


async def test_patch_existence_title_is_409(two_todos: AsyncClient) -> None:
    r = await two_todos.patch("/todos/2", json={"title": "a"})
    assert r.status_code == 409
    body = r.json()
    assert body["detail"] == "标题'a'已存在"


async def test_patch_title_to_my_title(two_todos: AsyncClient) -> None:
    r = await two_todos.patch("/todos/1", json={"title": "a"})
    assert r.status_code == 200
    assert r.json()["title"] == "a"
