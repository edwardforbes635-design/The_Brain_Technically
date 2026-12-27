"""
Hippocampus — episodic memory store + relevance engine.
Uses Eve-style living DNA permeation so every episode is uniquely signed.
"""
from __future__ import annotations
from typing import Dict, Any, List, Optional
from datetime import datetime
import hashlib
import uuid
import copy


class LivingEpisodeStrand:
    """One-of-a-kind strand permeated into every stored episode."""

    def __init__(self, organism: str = "EveBrain"):
        self.dna_id = str(uuid.uuid4())
        self.signature = hashlib.sha256(
            f"{organism}:{self.dna_id}:{datetime.utcnow().isoformat()}".encode()
        ).hexdigest()[:16]
        self.organism = organism
        self.tick = 0

    def permeate(self, episode: Dict[str, Any]) -> Dict[str, Any]:
        episode["dna_id"] = self.dna_id
        episode["signature"] = self.signature
        episode["organism"] = self.organism
        episode["permeated"] = True
        return episode


class Hippocampus:
    """
    Episodic memory.
    Stores, retrieves, and can strengthen episodes.
    Every episode is DNA-permeated (Eve living-memory style).
    """

    def __init__(self, max_episodes: int = 64):
        self.strand = LivingEpisodeStrand()
        self.episodes: List[Dict[str, Any]] = []
        self.max_episodes = max_episodes
        self.fitness: Dict[str, float] = {}

    def store(self, content: Dict[str, Any], tags: Optional[List[str]] = None) -> Dict[str, Any]:
        self.strand.tick += 1
        episode = {
            "id": f"{self.strand.signature[:4]}-e{self.strand.tick}",
            "tick": self.strand.tick,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "content": content,
            "tags": tags or [],
            "fitness": 0.5,
        }
        episode = self.strand.permeate(episode)
        self.episodes.append(episode)
        self.fitness[episode["id"]] = episode["fitness"]

        # Cap size — drop weakest
        if len(self.episodes) > self.max_episodes:
            weakest = min(self.episodes, key=lambda e: self.fitness.get(e["id"], 0))
            self.episodes.remove(weakest)
            self.fitness.pop(weakest["id"], None)

        return episode

    def retrieve(self, query: Optional[str] = None, tag: Optional[str] = None, top_k: int = 5) -> List[Dict[str, Any]]:
        candidates = self.episodes
        if tag:
            candidates = [e for e in candidates if tag in e.get("tags", [])]
        if query:
            q = query.lower()
            candidates = [
                e for e in candidates
                if q in str(e.get("content", "")).lower() or q in " ".join(e.get("tags", [])).lower()
            ]
        # Prefer higher fitness
        candidates = sorted(candidates, key=lambda e: self.fitness.get(e["id"], 0), reverse=True)
        return candidates[:top_k]

    def strengthen(self, episode_id: str, delta: float = 0.1) -> Optional[Dict[str, Any]]:
        for e in self.episodes:
            if e["id"] == episode_id:
                new_fit = max(0.0, min(1.0, self.fitness.get(episode_id, 0.5) + delta))
                self.fitness[episode_id] = new_fit
                e["fitness"] = new_fit
                e["last_strengthened"] = datetime.utcnow().isoformat() + "Z"
                return e
        return None

    def status(self) -> Dict[str, Any]:
        return {
            "count": len(self.episodes),
            "signature": self.strand.signature,
            "dna_id": self.strand.dna_id,
            "max": self.max_episodes,
        }
