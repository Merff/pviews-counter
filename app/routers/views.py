from collections.abc import Callable

from fastapi import APIRouter, Depends
from fastapi.responses import PlainTextResponse
from redis.asyncio import Redis

from .. import keys, utils
from ..dependencies import get_redis

router = APIRouter()


@router.get("/", response_class=PlainTextResponse)
async def root() -> str:
    return "OK"


@router.get("/views/{item_id}", response_class=PlainTextResponse)
async def get_views(item_id: str, redis: Redis = Depends(get_redis)) -> PlainTextResponse:
    permalink = utils.extract_permalink(item_id)
    if not permalink:
        return PlainTextResponse("BAD PERMALINK", status_code=422)

    value = await redis.get(keys.views_key("coub", permalink))
    return PlainTextResponse(value if value is not None else "0")


async def _increment_views(
    item_id: str,
    *,
    kind: str,
    extract: Callable[[str], str | None],
    bad_id_message: str,
    redis: Redis,
) -> PlainTextResponse:
    parsed_id = extract(item_id)
    if not parsed_id:
        return PlainTextResponse(bad_id_message, status_code=422)

    async with redis.pipeline(transaction=False) as pipe:
        pipe.incr(keys.views_key(kind, parsed_id))
        pipe.sadd(keys.updates_key(kind), parsed_id)
        try:
            views_count, _ = await pipe.execute()
        except Exception:
            return PlainTextResponse("ERR OCCURED")

    return PlainTextResponse(str(views_count))


@router.post("/coubs/{item_id}/increment_views", response_class=PlainTextResponse)
async def increment_coub_views(item_id: str, redis: Redis = Depends(get_redis)) -> PlainTextResponse:
    return await _increment_views(
        item_id,
        kind="coub",
        extract=utils.extract_permalink,
        bad_id_message="BAD PERMALINK",
        redis=redis,
    )


@router.post("/clips/{item_id}/increment_views", response_class=PlainTextResponse)
async def increment_clip_views(item_id: str, redis: Redis = Depends(get_redis)) -> PlainTextResponse:
    return await _increment_views(
        item_id,
        kind="clip",
        extract=utils.extract_permalink,
        bad_id_message="BAD PERMALINK",
        redis=redis,
    )


@router.post("/stories/{item_id}/increment_views", response_class=PlainTextResponse)
async def increment_story_views(item_id: str, redis: Redis = Depends(get_redis)) -> PlainTextResponse:
    return await _increment_views(
        item_id,
        kind="story",
        extract=utils.extract_id,
        bad_id_message="BAD ID",
        redis=redis,
    )
