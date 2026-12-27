"""
Assemble the technical brain from its modules.
Now includes automatic synapse layer.
"""
from brain.gray_matter import ProcessingUnit
from brain.white_matter import Interconnect
from brain.corpus_callosum import CorpusCallosum
from brain.lobes.frontal import FrontalLobe
from brain.lobes.parietal import ParietalLobe
from brain.lobes.temporal import TemporalLobe
from brain.lobes.occipital import OccipitalLobe
from brain.basal_ganglia import BasalGanglia
from brain.hippocampus import Hippocampus
from brain.thalamus import Thalamus
from brain.brainstem import Brainstem
from brain.cerebellum import Cerebellum
from brain.plasticity import Plasticity
from brain.power_delivery import PowerDelivery
from brain.synapse import AutomaticSynapseLayer, fire as synapse_fire, status as synapse_status

class TechnicalBrain:
    def __init__(self):
        self.brainstem = Brainstem()
        self.power = PowerDelivery()
        self.thalamus = Thalamus()
        self.hippocampus = Hippocampus()
        self.basal_ganglia = BasalGanglia()
        self.cerebellum = Cerebellum()
        self.plasticity = Plasticity()
        self.callosum = CorpusCallosum()
        self.lobes = {
            "frontal": FrontalLobe(),
            "parietal": ParietalLobe(),
            "temporal": TemporalLobe(),
            "occipital": OccipitalLobe(),
        }
        self.interconnect = Interconnect("main_fabric")
        self.synapses = AutomaticSynapseLayer()

    def connect(self, source: str, target: str, payload: dict = None) -> dict:
        """Automatic synapse: form if needed, then fire."""
        return self.synapses.fire(source, target, payload or {})

    def status(self) -> dict:
        return {
            "ok": True,
            "vitals": self.brainstem.vital_status(),
            "power": self.power.status(),
            "lobes": list(self.lobes.keys()),
            "synapse_count": len(self.synapses.synapses),
            "modules_ready": True,
        }

if __name__ == "__main__":
    brain = TechnicalBrain()
    print("Initial:", brain.status())
    # Demo automatic formation
    print(brain.connect("frontal", "basal_ganglia", {"intent": "move"}))
    print(brain.connect("occipital", "parietal", {"visual": "object"}))
    print(brain.connect("frontal", "basal_ganglia", {"intent": "move_again"}))  # strengthens
    print("After use:", brain.status())
    print("Synapses:", brain.synapses.status())
