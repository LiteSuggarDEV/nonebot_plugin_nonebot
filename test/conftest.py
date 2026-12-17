import sys
from pathlib import Path

import nonebot
import pytest_asyncio

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


@pytest_asyncio.fixture(scope="session", autouse=True)
async def after_nonebot_init(_nonebot_init: None):
    nonebot.load_from_toml("pyproject.toml")
