# arcloom-retry

将 `RETRY_TRANSIENT` 传给 `retry_policy`。工具用 `ToolFailure(code, retryable=True)` 标识可安全重试的临时故障，宿主用 `Limits.tool_attempts` 控制单次动作上限。

## 安装和验证

Python 3.9+。在当前仓库根目录运行。下列命令假设依赖仓库已按原名检出到同级目录。

```shell
python -m pip install ../arcloom .
python -m unittest discover -s tests -v
```

[ArcLoom 核心](https://github.com/LittleBlacky/arcloom)
