import pytest
from httpx import AsyncClient
from ..app.main import app

@pytest.mark.asyncio
async def test_pagination_is_stable():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Fetch all via pagination
        all_ids = set()
        for page in range(3):  # 10 per page = 3 pages
            resp = await ac.get(f"/tasks?skip={page*10}&limit=10")
            data = resp.json()
            # This will fail due to BUG #6 (envelope mismatch) and BUG #3 (params swapped)
            items = data.get("data", {}).get("items", data.get("items", []))
            page_ids = {item["id"] for item in items}
            
            # Check for duplicates across pages
            overlap = all_ids & page_ids
            assert len(overlap) == 0, f"Found duplicates: {overlap}"
            all_ids.update(page_ids)
