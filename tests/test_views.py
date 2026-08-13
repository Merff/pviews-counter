from app import keys


async def test_root_responds_ok(client):
    resp = await client.get("/")
    assert resp.status_code == 200
    assert resp.text == "OK"


class TestGetViews:
    async def test_returns_422_for_invalid_permalink(self, client):
        resp = await client.get("/views/-")
        assert resp.status_code == 422

    async def test_returns_0_when_no_views(self, client):
        resp = await client.get("/views/123")
        assert resp.status_code == 200
        assert resp.text == "0"

    async def test_returns_existing_count(self, client, redis_client):
        await redis_client.set(keys.views_key("coub", "4abl"), 7)
        resp = await client.get("/views/4abl")
        assert resp.status_code == 200
        assert resp.text == "7"


class TestCoubIncrementViews:
    async def test_returns_422_for_invalid_permalink(self, client):
        resp = await client.post("/coubs/-/increment_views")
        assert resp.status_code == 422

    async def test_increments_views_count_in_redis(self, client, redis_client):
        resp = await client.post("/coubs/4abl/increment_views")
        assert resp.status_code == 200
        assert resp.text == "1"
        assert await redis_client.get(keys.views_key("coub", "4abl")) == "1"

    async def test_adds_coub_to_new_views_list(self, client, redis_client):
        resp = await client.post("/coubs/4abl/increment_views")
        assert resp.status_code == 200
        assert await redis_client.smembers(keys.updates_key("coub")) == {"4abl"}


class TestClipIncrementViews:
    async def test_returns_422_for_invalid_permalink(self, client):
        resp = await client.post("/clips/-/increment_views")
        assert resp.status_code == 422

    async def test_increments_views_count_in_redis(self, client, redis_client):
        resp = await client.post("/clips/4abl/increment_views")
        assert resp.status_code == 200
        assert resp.text == "1"
        assert await redis_client.get(keys.views_key("clip", "4abl")) == "1"

    async def test_adds_clip_to_new_views_list(self, client, redis_client):
        resp = await client.post("/clips/4abl/increment_views")
        assert resp.status_code == 200
        assert await redis_client.smembers(keys.updates_key("clip")) == {"4abl"}


class TestStoryIncrementViews:
    async def test_returns_422_for_invalid_id(self, client):
        resp = await client.post("/stories/-/increment_views")
        assert resp.status_code == 422

    async def test_increments_views_count_in_redis(self, client, redis_client):
        resp = await client.post("/stories/123/increment_views")
        assert resp.status_code == 200
        assert resp.text == "1"
        assert await redis_client.get(keys.views_key("story", "123")) == "1"

    async def test_adds_story_to_new_views_list(self, client, redis_client):
        resp = await client.post("/stories/123/increment_views")
        assert resp.status_code == 200
        assert await redis_client.smembers(keys.updates_key("story")) == {"123"}
