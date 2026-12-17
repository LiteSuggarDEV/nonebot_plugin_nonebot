import time

import pytest
from nonebug import App


def _private_event(text: str):
    from nonebot.adapters.onebot.v11 import Message, PrivateMessageEvent
    from nonebot.adapters.onebot.v11.event import Sender

    return PrivateMessageEvent(
        time=int(time.time()),
        self_id=1,
        post_type="message",
        sub_type="friend",
        user_id=1,
        message_type="private",
        message_id=1,
        message=Message(text),
        original_message=Message(text),
        raw_message=text,
        font=0,
        sender=Sender(user_id=1),
        to_me=True,
    )


@pytest.mark.asyncio
async def test_fullmatch_status_reply(app: App, monkeypatch):
    """#nb 精确匹配时回复状态"""
    import nonebot_plugin_nonebot as plugin

    text = "NoneBot2 状态\n版本: 0.0.0\n平台: Test\n运行时长: 1 天 2 小时 3 分钟"
    monkeypatch.setattr(plugin, "build_status_text", lambda: text)

    async with app.test_matcher(plugin.nb_status) as ctx:
        bot = ctx.create_bot()
        event = _private_event("#nb")
        ctx.receive_event(bot, event)
        ctx.should_call_send(event, text, True)


@pytest.mark.asyncio
async def test_partial_match_ignored(app: App):
    """包含 #nb 但不完全匹配时不回复"""
    import nonebot_plugin_nonebot as plugin

    async with app.test_matcher(plugin.nb_status) as ctx:
        bot = ctx.create_bot()
        ctx.receive_event(bot, _private_event("#nb 一下"))
        ctx.should_not_pass_rule()


def test_format_uptime():
    from nonebot_plugin_nonebot import format_uptime

    assert format_uptime(0) == "0 天 0 小时 0 分钟"
    assert format_uptime(59) == "0 天 0 小时 0 分钟"
    assert format_uptime(60) == "0 天 0 小时 1 分钟"
    assert format_uptime(3661) == "0 天 1 小时 1 分钟"
    assert format_uptime(90061) == "1 天 1 小时 1 分钟"


def test_build_status_text():
    import nonebot

    from nonebot_plugin_nonebot import build_status_text

    text = build_status_text()
    lines = text.splitlines()
    assert lines[0] == "NoneBot2 状态"
    assert lines[1] == f"版本: {nonebot.__version__}"
    assert lines[2].startswith("平台: ")
    assert lines[3].startswith("运行时长: ")
    assert lines[3].endswith(" 分钟")
