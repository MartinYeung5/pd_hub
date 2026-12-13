"""Stable integration boundary for changing Bittensor APIs."""
from typing import Protocol
class WeightPublisher(Protocol):
    def publish(self, netuid: int, uids: list[int], weights: list[float]) -> str: ...
class MockWeightPublisher:
    def publish(self, netuid, uids, weights): return f"mock:{netuid}:{len(uids)}"
