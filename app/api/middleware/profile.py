import uuid

from fastapi import Request

from app.constants.app import API_PREFIX, PROFILE_COOKIE, PROFILE_COOKIE_MAX_AGE


def _read_profile_id(request: Request) -> uuid.UUID:
    try:
        return uuid.UUID(request.cookies.get(PROFILE_COOKIE, ""))
    except ValueError:
        return uuid.uuid4()


async def profile_middleware(request: Request, call_next):
    """Progress is tied to a random id in a cookie, so it is saved without creating an account."""
    if not request.url.path.startswith(API_PREFIX):
        return await call_next(request)
    request.state.profile_id = _read_profile_id(request)
    response = await call_next(request)
    response.set_cookie(
        PROFILE_COOKIE,
        str(request.state.profile_id),
        max_age=PROFILE_COOKIE_MAX_AGE,
        httponly=True,
        samesite="lax",
    )
    return response


def get_profile_id(request: Request) -> uuid.UUID:
    return request.state.profile_id
