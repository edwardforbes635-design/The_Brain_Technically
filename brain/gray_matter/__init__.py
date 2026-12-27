"""
Gray matter → processing units / compute cores.
Local computation, integration, feature extraction.
"""
class ProcessingUnit:
    def __init__(self, name: str, cores: int = 1):
        self.name = name
        self.cores = cores
        self.state = {}

    def compute(self, inputs: dict) -> dict:
        """Override in subclasses for specific processing."""
        return {"ok": True, "unit": self.name, "inputs": list(inputs.keys())}
