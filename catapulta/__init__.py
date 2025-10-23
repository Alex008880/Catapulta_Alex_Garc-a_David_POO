"""Paquete de Catapulta: exporta las clases principales."""
from .parts import Stick, RubberBand, Stopper, Cork, Glue
from .catapulta import Catapult
from .enemy import Enemy
from .game import Game

__all__ = [
    "Stick",
    "RubberBand",
    "Stopper",
    "Cork",
    "Glue",
    "Catapult",
    "Enemy",
    "Game",
]
