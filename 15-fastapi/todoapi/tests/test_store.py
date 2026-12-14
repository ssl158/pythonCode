async def test_default_store_is_usable() -> None:
    """冒烟: 用[默认工厂] (即 db.Sessionlocal) 构造 store 能跑通.

    这条专门放 [依赖覆盖绕过 db.py] 的盲区 --- 上面31条全绿时
    这条会是唯一一条能发现问题红灯.
    """

    from todoapi.store import TodoStore

    store = TodoStore()
    # 只验证他能被调用而且不抛出 TypeError, 不关心具体内容
    result = await store.list_all("alice")
    assert isinstance(result, list)


def test_list_stmt_has_order_by() -> None:
    """分页必须有确定的顺序 —— SQLite 的 rowid 顺序是巧合，换 Postgres 就没了。

    白盒断言：缺 ORDER BY 时 SQLite 仍按 rowid 返回，行为断言永远测不出差异。
    直接检查 store 生成的语句，而不是在测试里重写一遍 —— 后者改实现不会红。
    """
    from todoapi.store import _list_stmt

    sql = str(_list_stmt("alice", None, 2, 0)).upper()
    assert "ORDER BY" in sql
