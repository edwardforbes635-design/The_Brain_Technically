"""
Assemble the technical brain from its modules.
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

    def status(self) -> dict:
        return {
            "ok": True,
            "vitals": self.brainstem.vital_status(),
            "power": self.power.status(),
            "lobes": list(self.lobes.keys()),
            "modules_ready": True,
        }

if __name__ == "__main__":
    brain = TechnicalBrain()
    print(brain.status())
