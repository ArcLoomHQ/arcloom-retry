import unittest

from arcloom import Harness
from arcloom.contracts import Decision, Failure, Limits, Reply, Task, Tool, ToolCall, ToolFailure, ToolSpec
from arcloom_retry import RETRY_TRANSIENT


class ReadModel:
    name = "read"

    def decide(self, context):
        if not context.history:
            return Decision(ToolCall("read", {}))
        return Decision(Reply("done"))


class RetryTests(unittest.TestCase):
    def test_permanent_failures_are_not_retried(self):
        self.assertFalse(RETRY_TRANSIENT.should_retry(Failure("invalid"), 1))

    def test_execution_stops_at_attempt_limit(self):
        def read(arguments, invocation):
            raise ToolFailure("timeout", retryable=True)

        tool = Tool(ToolSpec("read", "", ()), "1", read)
        result = Harness(
            ReadModel(), (tool,), retry_policy=RETRY_TRANSIENT, limits=Limits(tool_attempts=3),
        ).run(Task("id", "read"))
        self.assertEqual(result.tool_calls, 3)
        self.assertEqual(result.state.history[0].failure.code, "timeout")
