"""
White matter → interconnects / data buses / network fabric.
High-bandwidth, low-latency signal transport between regions.
"""
class Interconnect:
    def __init__(self, name: str, bandwidth_gbps: float = 100.0):
        self.name = name
        self.bandwidth_gbps = bandwidth_gbps

    def transmit(self, source: str, dest: str, payload: dict) -> dict:
        return {
            "ok": True,
            "link": self.name,
            "from": source,
            "to": dest,
            "payload_keys": list(payload.keys()),
            "latency_ms": 0.1,
        }
