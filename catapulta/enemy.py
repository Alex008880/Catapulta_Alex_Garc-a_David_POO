"""Definici\u00f3n de enemigos."""
from dataclasses import dataclass

@dataclass
class Enemy:
    name: str
    health: int
    distance: float  # distancia al jugador en "metros" (unidad abstracta)
    size: float  # tama\u00f1o del objetivo (mayor = m\u00e1s f\u00e1cil de impactar)

    def is_alive(self) -> bool:
        return self.health > 0

    def take_damage(self, amount: int) -> int:
        self.health = max(0, self.health - amount)
        return self.health
