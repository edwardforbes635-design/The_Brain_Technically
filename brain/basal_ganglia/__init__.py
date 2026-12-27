"""
Basal ganglia → motor control firmware / real-time controller.
Selects and gates actions.
"""
class BasalGanglia:
    def select_action(self, candidates: list) -> dict:
        chosen = candidates[0] if candidates else None
        return {"ok": True, "selected": chosen, "gated": True}
