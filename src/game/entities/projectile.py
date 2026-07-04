"""
Projéteis do jogo
"""

import pygame
import math
from game.entities.entity import Entity
from game.utils.sprite_generator import sprite_generator
from game.utils.helpers import *

class Projectile(Entity):
    """Classe base para projéteis"""
    
    def __init__(self, x, y, width, height, damage=10, speed=5, direction=(1, 0), 
                 lifetime=3.0, pierce=False, owner=None, projectile_type="basic"):
        super().__init__(x, y, width, height, "projectile")
        
        self.damage = damage
        self.speed = speed
        self.direction = list(direction)
        self.lifetime = lifetime
        self.pierce = pierce
        self.owner = owner
        self.type = projectile_type
        
        # Normaliza a direção
        length = math.sqrt(self.direction[0]**2 + self.direction[1]**2)
        if length > 0:
            self.direction[0] /= length
            self.direction[1] /= length
        
        # Velocidade inicial
        self.velocity[0] = self.direction[0] * self.speed
        self.velocity[1] = self.direction[1] * self.speed
        
        # Tempo de vida
        self.age = 0
        
        # Sprite
        self.sprite_generator = sprite_generator
        self.update_sprite()
    
    def update_sprite(self):
        """Atualiza o sprite"""
        if self.type == "ice":
            self.sprite = self.sprite_generator.generate_object_sprite("box", (8, 8))
            # Colore para azul
            colored_sprite = pygame.Surface(self.sprite.get_size(), pygame.SRCALPHA)
            colored_sprite.fill((100, 180, 255))
            self.sprite = colored_sprite
        elif self.type == "energy":
            self.sprite = self.sprite_generator.generate_object_sprite("box", (12, 4))
            # Colore para roxo
            colored_sprite = pygame.Surface(self.sprite.get_size(), pygame.SRCALPHA)
            colored_sprite.fill((200, 50, 255))
            self.sprite = colored_sprite
        elif self.type == "poison":
            self.sprite = self.sprite_generator.generate_object_sprite("box", (6, 6))
            # Colore para verde
            colored_sprite = pygame.Surface(self.sprite.get_size(), pygame.SRCALPHA)
            colored_sprite.fill((50, 200, 50))
            self.sprite = colored_sprite
        else:
            # Projétil básico (vermelho)
            self.sprite = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            self.sprite.fill((255, 50, 50))
    
    def update(self, dt):
        """Atualiza o projétil"""
        if not self.active:
            return
        
        # Atualiza idade
        self.age += dt
        if self.age >= self.lifetime:
            self.active = False
            return
        
        # Atualiza a entidade base
        super().update(dt)
        
        # Atualiza sprite
        self.update_sprite()
    
    def draw(self, surface, camera):
        """Desenha o projétil"""
        super().draw(surface, camera)
        
        # Efeito de luz para projéteis de energia
        if self.type == "energy":
            screen_pos = camera.world_to_screen((self.x, self.y))
            # Desenha um halo
            for i in range(3):
                alpha = 100 - i * 30
                radius = self.width // 2 + i * 2
                color = (200, 50, 255, alpha)
                pygame.draw.circle(surface, color, (int(screen_pos[0]), int(screen_pos[1])), radius)
    
    def on_collision(self, other):
        """Chamado quando colide com algo"""
        if not self.pierce:
            self.active = False


class IceProjectile(Projectile):
    """Projétil de gelo (congelante)"""
    
    def __init__(self, x, y, direction, owner=None):
        super().__init__(x, y, 8, 8, damage=20, speed=8, direction=direction,
                        lifetime=2.0, pierce=False, owner=owner, projectile_type="ice")
        self.slow_factor = 0.5
        self.slow_duration = 3.0
    
    def on_collision(self, other):
        """Aplica efeito de lentidão"""
        if other.tag != "player" and other.tag != "enemy":
            return
        
        # Causa dano
        other.take_damage(self.damage, self.owner)
        
        # Aplica lentidão
        if other.tag == "enemy":
            other.add_effect(SlowEffect(self.slow_duration, self.slow_factor))
        
        super().on_collision(other)


class EnergyRay(Projectile):
    """Raio de energia (alto dano, knockback)"""
    
    def __init__(self, x, y, direction, owner=None):
        super().__init__(x, y, 12, 4, damage=35, speed=12, direction=direction,
                        lifetime=0.5, pierce=True, owner=owner, projectile_type="energy")
        self.knockback = 10.0
    
    def on_collision(self, other):
        """Aplica dano e knockback"""
        if other.tag != "player" and other.tag != "enemy" and other.tag != "interactive_object":
            return
        
        # Causa dano
        other.take_damage(self.damage, self.owner)
        
        # Aplica knockback
        if hasattr(other, 'velocity'):
            other.velocity[0] += self.direction[0] * self.knockback
            other.velocity[1] += self.direction[1] * self.knockback
        
        # Não desativa no primeiro impacto (pierce)
        # Mas desativa após um tempo
        if not self.pierce:
            self.active = False


class PoisonCloud(Projectile):
    """Nuvem de veneno (dano ao longo do tempo)"""
    
    def __init__(self, x, y, owner=None):
        super().__init__(x, y, 20, 20, damage=0, speed=0, direction=(0, 0),
                        lifetime=5.0, pierce=True, owner=owner, projectile_type="poison")
        self.damage_per_second = 5
        self.tick_interval = 0.5
        self.timer = 0
        self.radius = 20
        
        # Não se move
        self.velocity = [0, 0]
    
    def update(self, dt):
        """Atualiza a nuvem de veneno"""
        super().update(dt)
        
        # Aplica dano a entidades dentro da área
        self.timer += dt
        if self.timer >= self.tick_interval:
            self.timer = 0
            # Aplicaria dano a entidades na área (será tratado no game state)
    
    def draw(self, surface, camera):
        """Desenha a nuvem de veneno"""
        screen_pos = camera.world_to_screen((self.x, self.y))
        
        # Desenha círculo verde com transparência
        alpha = int(150 * (1 - self.age / self.lifetime))
        color = (50, 200, 50, alpha)
        
        # Desenha várias camadas para efeito de nuvem
        for i in range(3):
            radius = self.radius - i * 5
            alpha_layer = alpha - i * 30
            if alpha_layer > 0:
                color_layer = (50, 200, 50, alpha_layer)
                pygame.draw.circle(surface, color_layer, (int(screen_pos[0]), int(screen_pos[1])), radius, 0)
        
        # Desenha borda
        pygame.draw.circle(surface, (100, 255, 100, alpha), 
                          (int(screen_pos[0]), int(screen_pos[1])), self.radius, 1)
