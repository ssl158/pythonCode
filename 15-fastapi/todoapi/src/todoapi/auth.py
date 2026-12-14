"""认证 -- 把 [谁在请求] 接进依赖链.

Python 3.14 + FastAPI 0.165。无额外依赖（HTTPBearer 是 FastAPI 内置）。
现在用固定 token 表；生产环境换成 JWT 或 session，接口不变。
"""

from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

"""没带 token → 我们自己抛 401，不是框架兜的。

断言 detail 而不是只断言状态码：HTTPBearer 默认 auto_error=True 时
框架也返回 401 + 同样的 WWW-Authenticate，只有 detail 能区分谁抛的。
"""
_bearer = HTTPBearer(auto_error=False)


# token -> 用户名。真实项目：JWT 验签，或查 sessions 表
TOKENS: dict[str, str] = {"alice-token": "alice", "bob-token": "bob"}


async def get_current_user(
    cred: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)] = None,
) -> str:
    """从`Authorization: Bearer <token>` 解析出用户名"""
    if cred is None or cred.credentials not in TOKENS:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效或缺失的令牌",
            headers={"WWW-Authenticate": "Bearer"},  # RFC 7235 要求 401 带这个头
        )
    return TOKENS[cred.credentials]


CurrentUser = Annotated[str, Depends(get_current_user)]
