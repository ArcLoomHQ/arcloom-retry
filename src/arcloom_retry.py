"""Opt in to retries for transient, safely repeatable tool calls."""

from arcloom.contracts import Failure, RetryPolicy


def retry_transient(failure: Failure, attempt: int) -> bool:
    return failure.retryable


RETRY_TRANSIENT = RetryPolicy("retry-transient@1", retry_transient)
