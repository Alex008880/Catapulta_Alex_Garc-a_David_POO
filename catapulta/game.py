"""L\u00f3gica de juego: inventario, creaci\u00f3n de catapulta y simulaci\u00f3n."""
from .parts import Stick, RubberBand, Stopper, Cork, Glue
from .catapulta import Catapult
from .enemy import Enemy
from typing import List

class Game:
    def __init__(self):
        # Inventario de ejemplo que el usuario podr\u00eda tener
        self.inventory = {
            "sticks": [Stick(length=25.0, quality=0.8), Stick(length=30.0, quality=0.9)],
            "rubberbands": [RubberBand(count=2, elasticity=0.9), RubberBand(count=1, elasticity=0.8)],
            "stoppers": [Stopper(size=0.6, material_bonus=0.7)],
            "corks": [Cork(mass=5.0, shape_factor=0.6), Cork(mass=8.0, shape_factor=0.4)],
            "glues": [Glue(amount=5.0, strength=0.9)],
        }
        self.catapult = Catapult()
        self.enemies: List[Enemy] = [
            Enemy(name="Goblin", health=20, distance=40.0, size=3.0),
            Enemy(name="Orco", health=35, distance=70.0, size=5.0),
            Enemy(name="Drag\u00f3n chico", health=60, distance=120.0, size=8.0),
        ]

    def list_inventory(self) -> dict:
        return self.inventory

    def build_catapult(self, sticks_idx=None, rubbers_idx=None, stopper_idx=0, cork_idx=0, glue_idx=0):
        # limpiar catapulta actual
        self.catapult = Catapult()
        if sticks_idx:
            for i in sticks_idx:
                try:
                    self.catapult.add_stick(self.inventory["sticks"][i])
                except Exception:
                    pass
        if rubbers_idx:
            for i in rubbers_idx:
                try:
                    self.catapult.add_rubberband(self.inventory["rubberbands"][i])
                except Exception:
                    pass
        try:
            self.catapult.set_stopper(self.inventory["stoppers"][stopper_idx])
        except Exception:
            pass
        try:
            self.catapult.set_cork(self.inventory["corks"][cork_idx])
        except Exception:
            pass
        try:
            self.catapult.set_glue(self.inventory["glues"][glue_idx])
        except Exception:
            pass

    def get_enemies(self) -> List[Enemy]:
        return self.enemies

    def attack_enemy(self, enemy_index: int) -> dict:
        enemy = self.enemies[enemy_index]
        result = self.catapult.shoot(target_distance=enemy.distance, target_size=enemy.size)
        if result["hit"]:
            enemy.take_damage(result["damage"])
        return {"result": result, "enemy": enemy}
