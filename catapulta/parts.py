"""Definici\u00f3n de piezas para construir la catapulta.
Cada pieza aporta valores que afectan la fuerza y la precisi\u00f3n.
"""
from dataclasses import dataclass
from typing import Dict

@dataclass
class Stick:
    length: float  # en cm
    quality: float  # 0.0 a 1.0

    def stats(self) -> Dict[str, float]:
        # Los palos largos y de mejor calidad aumentan la estabilidad
        return {"stability": self.length / 30.0 * self.quality}

@dataclass
class RubberBand:
    count: int  # n\u00famero de gomas
    elasticity: float  # 0.0 a 1.0

    def stats(self) -> Dict[str, float]:
        # La fuerza escala con el n\u00famero de gomas y su elasticidad
        return {"power": self.count * self.elasticity}

@dataclass
class Stopper:
    size: float  # 0.0 a 1.0
    material_bonus: float  # 0.0 a 1.0

    def stats(self) -> Dict[str, float]:
        # Mejora la precision al mantener el proyectil
        return {"precision": self.size * (0.5 + 0.5 * self.material_bonus)}

@dataclass
class Cork:
    mass: float  # masa del proyectil en gramos
    shape_factor: float  # 0.0 a 1.0

    def stats(self) -> Dict[str, float]:
        # Un proyectil m\u00e1s pesado tiene ms inercia, afecta impacto
        return {"mass": self.mass, "aerodynamics": 1.0 - (1.0 - self.shape_factor)}

@dataclass
class Glue:
    amount: float  # ml de pegamento
    strength: float  # 0.0 a 1.0

    def stats(self) -> Dict[str, float]:
        # El pegamento mejora la integridad de la estructura
        return {"integrity": min(1.0, self.amount / 10.0) * self.strength}
