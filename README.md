# .nonebot_plugin_nonebot

完全匹配 `#nb` 时回复 NoneBot2 的运行状态。

## 回复示例

```
NoneBot2 状态
版本: 2.4.4
平台: Linux 6.8.0
运行时长: 0 天 1 小时 23 分钟
```

- 版本：当前 `nonebot` 包版本（`nonebot.__version__`）
- 平台：宿主机操作系统与内核版本（`platform.system()` + `platform.release()`）
- 运行时长：从插件加载时刻起算，精确到分钟

只有消息内容完全等于 `#nb` 才会触发，`#nb 一下` 这类带后缀的消息不会命中。

## 安装

```bash
# 使用 nb-cli 安装
nb plugin install nonebot-plugin-nonebot

# 使用 pip 安装
pip install nonebot-plugin-nonebot
```

## 开发

使用 uv 管理环境：

```bash
uv sync
uv run pytest .
uv run pyright
uv run ruff check .
```
