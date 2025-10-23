import pytest
from catapulta.parts import Stick, RubberBand, Stopper, Cork, Glue
from catapulta.catapulta import Catapult


def test_compute_stats_and_shoot(): 
    c = Catapult()
    c.add_stick(Stick(length=30.0, quality=0.9))
    c.add_rubberband(RubberBand(count=2, elasticity=0.8))
    c.set_stopper(Stopper(size=0.5, material_bonus=0.6))
    c.set_cork(Cork(mass=6.0, shape_factor=0.7))
    c.set_glue(Glue(amount=5.0, strength=0.9))

    stats = c.compute_stats()
    assert stats["force"] > 0
    assert 0.0 <= stats["accuracy"] <= 2.0

    res = c.shoot(target_distance=50.0, target_size=5.0)
    assert "hit" in res and "impact_prob" in res and "damage" in res
