import platform
import time

import nonebot
from nonebot import on_fullmatch
from nonebot.plugin import PluginMetadata

__plugin_meta__ = PluginMetadata(
    name="NoneBot2 状态",
    description="完全匹配 #nb 时发送 NoneBot2 运行状态",
    usage="#nb",
    type="application",
    homepage="https://github.com/LiteSuggarDEV/.nonebot_plugin_nonebot",
    supported_adapters=None,
)

_start_time = time.monotonic()

nb_status = on_fullmatch("#nb", priority=5, block=True)


def format_uptime(seconds: float) -> str:
    """把秒数格式化为 天 小时 分钟"""
    minutes = int(seconds // 60)
    hours, minutes = divmod(minutes, 60)
    days, hours = divmod(hours, 24)
    return f"{days} 天 {hours} 小时 {minutes} 分钟"


def build_status_text(now: float | None = None) -> str:
    """拼出状态文本，``now`` 便于测试注入"""
    now = time.monotonic() if now is None else now
    return (
        "NoneBot2 状态\n"
        f"版本: {nonebot.__version__}\n"
        f"平台: {platform.system()} {platform.release()}\n"
        f"运行时长: {format_uptime(now - _start_time)}"
    )


@nb_status.handle()
async def _():
    await nb_status.finish(build_status_text())
