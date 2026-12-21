"""Simulates several jobs of one run failing at once. Every shard fails on attempt 1 and passes on a rerun.

The disk shards hit an error that a rule recognizes. The other one fails without saying why.
"""

import errno
import os


def test_shard():
    if os.environ.get("GITHUB_RUN_ATTEMPT", "1") != "1":
        return
    shard = os.environ.get("DEMO_SHARD", "")
    if shard.startswith("disk"):
        raise OSError(errno.ENOSPC, "No space left on device")
    assert shard != "unclear"
