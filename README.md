# arcloom-retry

给可安全重复的工具增加有上限的临时错误重试策略。

**Python 3.9+** · [版本 0.1.0](pyproject.toml) · [源码](src/) · [ArcLoom 内核](https://github.com/ArcLoomHQ/arcloom) · [Apache-2.0](LICENSE)

## 安装

在 [ArcLoomHQ](https://github.com/ArcLoomHQ) 下检出以下依赖仓库，与本仓库放在同一级目录。安装命令包含下方示例和测试所需的本地组件。

[arcloom](https://github.com/ArcLoomHQ/arcloom)

激活虚拟环境，在本仓库根目录执行。

```shell
python -m pip install ../arcloom .
```

## 快速开始

比较超时和参数错误。真正的尝试上限由宿主执行。将以下代码保存到临时目录下的 `demo.py`，用当前环境执行 `python demo.py`。

```python
from arcloom.contracts import Failure
from arcloom_retry import RETRY_TRANSIENT

for failure in (Failure("timeout", retryable=True), Failure("invalid_arguments")):
    print(failure.code, RETRY_TRANSIENT.should_retry(failure, 1))
```

预期输出

```text
timeout True
invalid_arguments False
```

## 使用说明

将 `RETRY_TRANSIENT` 传给 `retry_policy`。工具用 `ToolFailure(code, retryable=True)` 标识可安全重试的临时故障，宿主用 `Limits.tool_attempts` 控制单次动作上限。

## 测试与验证

在仓库根目录运行[测试用例](tests/)。

```shell
python -m unittest discover -s tests -v
```

上面的快速示例和回归测试不需要远程模型凭据。提交问题时请附上 Python 版本、最小输入和预期结果，并删去本地凭据与用户数据。

## 许可证

本项目采用 [Apache License 2.0](LICENSE)，SPDX 标识为 `Apache-2.0`。
