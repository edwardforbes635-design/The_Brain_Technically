"""
Hippocampus → episodic memory store + relevance engine.
"""
class Hippocampus:
    def __init__(self):
        self.episodes = []

    def store(self, episode: dict) -> dict:
        self.episodes.append(episode)
        return {"ok": True, "stored": True, "count": len(self.episodes)}

    def retrieve(self, query: str, top_k: int = 3) -> list:
        return self.episodes[-top_k:]
