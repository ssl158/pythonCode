# ---------- 1. 领域异常：本模块自己的"语言" ----------
class UserNotFound(Exception):
    """用户不存在 —— 上层可据此决定要不要创建"""


class UserServiceUnavailable(Exception):
    """用户服务不可用 —— 上层只能报错"""


# ---------- 2. 底层：只发请求，什么都不管 ----------
def _http_get(uid: int) -> dict:
    if uid < 0:
        raise ConnectionError("无法连接 192.168.1.41:8080")
    if uid == 404:
        return {}
    return {"id": uid, "name": f"user{uid}"}


# ---------- 3. 下层 DAO：只翻译，不吞 ----------
def get_user(uid: int) -> dict:
    try:
        raw = _http_get(uid)
    except ConnectionError as e:
        raise UserServiceUnavailable("用户服务连接失败") from e
    if not raw:
        raise UserNotFound(uid)
    return raw


# ---------- 4. 中层 Service：这里有信息做决定 ----------
def ensure_user(uid: int) -> dict:
    try:
        return get_user(uid)
    except UserNotFound:
        return {"id": uid, "name": f"new{uid}"}  # 查不到就建一个，能救
    # UserServiceUnavailable 故意不接 —— 这层救不了，让它继续上冒


# ---------- 5. 顶层：兜底，转成人能懂的话 ----------
def handle(uid: int) -> None:
    try:
        u = ensure_user(uid)
        print(f"[200] {u['name']}")
    except UserServiceUnavailable as e:
        print(f"[503] 服务不可用，请稍后重试（{e}）")
    except Exception as e:
        print(f"[500] 未知错误：{e}")


if __name__ == "__main__":
    handle(1)  # [200] user1
    handle(404)  # [200] new404      ← 异常被中层"消化"成了正常流程
    handle(-1)  # [503] 服务不可用…  ← 一路穿到顶层
