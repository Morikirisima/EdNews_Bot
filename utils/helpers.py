from typing import List

ADMIN_IDS = [5399115621]

async def is_admin(user_id: int) -> bool:
    return user_id in ADMIN_IDS