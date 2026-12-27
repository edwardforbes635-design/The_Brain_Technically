"""
Thalamus → I/O router / message bus.
"""
class Thalamus:
    def route(self, signal: dict, target: str) -> dict:
        return {"ok": True, "routed_to": target, "signal_keys": list(signal.keys())}
