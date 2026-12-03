"""One processing budget shared by the worker and its scoped local tool leases."""

# Multi-step vision replies can legitimately take longer than three minutes.
# No retries are implied; an uncertain result remains uncertain after this limit.
TURN_TIMEOUT_SECONDS = 900
TOOL_LEASE_SECONDS = TURN_TIMEOUT_SECONDS + 60
