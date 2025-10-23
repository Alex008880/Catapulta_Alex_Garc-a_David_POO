"""Implementaci\u00f3n de la catapulta.
"""
from typing import List
from .parts import Stick, RubberBand, Stopper, Cork, Glue
import random

class Catapult:
    def __init__(self):
        self.sticks: List[Stick] = []
        self.rubberbands: List[RubberBand] = []
        self.stopper: Stopper | None = None
        self.cork: Cork | None = None
        self.glue: Glue | None = None

    def add_stick(self, stick: Stick):
        self.sticks.append(stick)

    def add_rubberband(self, rb: RubberBand):
        self.rubberbands.append(rb)

    def set_stopper(self, stopper: Stopper):
        self.stopper = stopper

    def set_cork(self, cork: Cork):
        self.cork = cork

    def set_glue(self, glue: Glue):
        self.glue = glue

    def compute_stats(self):
        # Combina las estadisticas de las piezas
        stability = sum(s.stats()["stability"] for s in self.sticks) if self.sticks else 0.0
        power = sum(rb.stats()["power"] for rb in self.rubberbands) if self.rubberbands else 0.0
        precision = self.stopper.stats()["precision"] if self.stopper else 0.2
        integrity = self.glue.stats()["integrity"] if self.glue else 0.2
        mass = self.cork.stats()["mass"] if self.cork else 5.0
        aerodynamics = self.cork.stats()["aerodynamics"] if self.cork else 0.5

        # Ajustes combinados
        total_force = power * (1.0 + stability * 0.5) * integrity
        accuracy = precision * (0.8 + aerodynamics * 0.2) * (0.9 + stability * 0.1)

        # ruido aleatorio moderado
        total_force *= random.uniform(0.9, 1.1)
        accuracy *= random.uniform(0.9, 1.05)

        return {
            "force": round(total_force, 3),
            "accuracy": round(accuracy, 3),
            "mass": mass,
            "aerodynamics": round(aerodynamics, 3),
        }

    def shoot(self, target_distance: float, target_size: float) -> dict:
        """Simula un disparo hacia un objetivo.
        Devuelve dict con resultado y probabilidad de impacto.
        """
        stats = self.compute_stats()
        # Distancia ideal proporcional a fuerza/mass
        range_est = stats["force"] / max(0.1, stats["mass"]) * 100.0
        # Probabilidad básica de alcance
        reach_prob = max(0.0, 1.0 - abs(range_est - target_distance) / max(target_distance, 1.0))
        # Probabilidad de impacto según accuracy y tamaño del objetivo
        impact_prob = min(1.0, stats["accuracy"] * (target_size / 10.0) * reach_prob)

        hit = random.random() < impact_prob
        damage = 0
        if hit:
            # daño escalar por fuerza y masa
            damage = int(stats["force"] * (stats["mass"] / 5.0) * 10)
        return {
            "hit": hit,
            "impact_prob": round(impact_prob, 3),
            "damage": damage,
            "stats": stats,
        }
