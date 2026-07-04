"""
Entidades do jogo
"""

from .entity import Entity, Effect, SlowEffect, PoisonEffect, ConfusionEffect
from .player import Player
from .alien import Alien, Lunario, Marciano, Plutoniano, Transnetuniano, create_aliens
from .interactive_object import InteractiveObject, Box, Barrel, MetalBox
from .enemy import Enemy, BasicEnemy, FastEnemy, TankEnemy
from .projectile import Projectile, IceProjectile, EnergyRay, PoisonCloud

__all__ = [
    "Entity", "Effect", "SlowEffect", "PoisonEffect", "ConfusionEffect",
    "Player", "Alien", "Lunario", "Marciano", "Plutoniano", "Transnetuniano", "create_aliens",
    "InteractiveObject", "Box", "Barrel", "MetalBox",
    "Enemy", "BasicEnemy", "FastEnemy", "TankEnemy",
    "Projectile", "IceProjectile", "EnergyRay", "PoisonCloud"
]
