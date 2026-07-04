"""
Inimigos do jogo
"""

import pygame
import math
import random
from config import ENEMY_CONFIGS
from game.entities.entity import Entity, SlowEffect, PoisonEffect, ConfusionEffect
from game.utils.sprite_generator import sprite_generator
from game.utils.helpers import *

class Enemy(Entity):
    """Classe base para inimigos"""
    
    def __init__(self, x, y, enemy_type="basic"):
        config = ENEMY_CONFIGS.get(enemy_type, ENEMY_CONFIGS["basic"])
        super().__init__(x, y, config["size"][0], config["size"][1], "enemy")
        
        self.type = enemy_type
        self.health = config.get("health", 50)
        self.max_health = self.health
        self.damage = config.get("damage", 10)
        self.speed = config.get("speed", 2.0)
        self.color = config.get("color", (200, 50, 50))
        self.detect_range = config.get("detect_range", 200)
        self.attack_range = config.get("attack_range", 40)
        
        # Comportamento
        self.state = "idle"  # idle, chase, attack, hurt, dead
        self.target = None
        self.patrol_points = []
        self.current_patrol_index = 0
        self.patrol_direction = 1
        
        # Ataque
        self.attack_cooldown = Cooldown(1.0)
        self.attack_timer = 0
        
        # Movimento
        self.move_direction = 1
        self.move_timer = 0
        self.move_duration = random.uniform(2, 5)
        
        # Sprite
        self.sprite_generator = sprite_generator
        self.update_sprite()
        
        # Efeitos
        self.is_confused = False
        self.confusion_timer = 0
    
    def update_sprite(self):
        """Atualiza o sprite"""
        direction = "right" if self.facing_right else "left"
        
        if self.state == "chase" or self.state == "attack":
            frame = int(self.animation_frame * 10) % 4
            self.sprite = self.sprite_generator.generate_enemy_sprite(
                self.type, self.get_size(), direction, "run", frame
            )
        else:
            frame = int(self.animation_frame * 10) % 2
            self.sprite = self.sprite_generator.generate_enemy_sprite(
                self.type, self.get_size(), direction, "idle", frame
            )
    
    def get_size(self):
        """Retorna o tamanho do inimigo"""
        return (self.width, self.height)
    
    def update(self, dt):
        """Atualiza o inimigo"""
        if not self.active:
            return
        
        # Atualiza cooldowns
        self.attack_cooldown.update(dt)
        
        # Atualiza estado
        self.update_state(dt)
        
        # Comportamento com base no estado
        if self.state == "chase":
            self.chase_target(dt)
        elif self.state == "attack":
            self.attack_target(dt)
        elif self.state == "patrol":
            self.patrol(dt)
        elif self.state == "idle":
            self.idle(dt)
        
        # Aplica gravidade
        if not self.on_ground:
            self.velocity[1] += GRAVITY * dt * 60
        
        # Limita velocidade
        self.velocity[1] = max(self.velocity[1], -MAX_FALL_SPEED)
        
        # Atualiza a entidade base
        super().update(dt)
        
        # Atualiza sprite
        self.update_sprite()
        
        # Atualiza confusão
        if self.is_confused:
            self.confusion_timer -= dt
            if self.confusion_timer <= 0:
                self.is_confused = False
    
    def update_state(self, dt):
        """Atualiza o estado do inimigo"""
        if self.health <= 0:
            self.state = "dead"
            self.active = False
            return
        
        if self.target and self.target.active:
            distance = self.distance_to(self.target)
            
            if distance <= self.attack_range:
                self.state = "attack"
            elif distance <= self.detect_range:
                self.state = "chase"
            else:
                self.state = "patrol"
        else:
            self.state = "patrol"
    
    def chase_target(self, dt):
        """Persegue o alvo"""
        if not self.target or not self.target.active:
            return
        
        # Calcula direção
        dx = self.target.x - self.x
        dy = self.target.y - self.y
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance > 0:
            # Normaliza
            dx /= distance
            dy /= distance
            
            # Aplica movimento
            self.velocity[0] = dx * self.speed
            
            # Pula se o alvo estiver acima
            if dy < -10 and self.on_ground:
                self.velocity[1] = JUMP_STRENGTH * 0.8
            
            # Atualiza direção
            if dx > 0:
                self.facing_right = True
            else:
                self.facing_right = False
    
    def attack_target(self, dt):
        """Ataca o alvo"""
        if not self.target or not self.target.active:
            return
        
        # Verifica se pode atacar
        if self.attack_cooldown.is_ready():
            distance = self.distance_to(self.target)
            
            if distance <= self.attack_range:
                # Causa dano
                self.target.take_damage(self.damage, self)
                self.attack_cooldown.start()
                
                # Efeito visual de ataque
                self.attack_timer = 0.2
    
    def patrol(self, dt):
        """Faz patrulha entre pontos"""
        if self.patrol_points:
            target = self.patrol_points[self.current_patrol_index]
            dx = target[0] - self.x
            dy = target[1] - self.y
            distance = math.sqrt(dx**2 + dy**2)
            
            if distance > 10:
                if dx > 0:
                    self.velocity[0] = self.speed * 0.5
                    self.facing_right = True
                else:
                    self.velocity[0] = -self.speed * 0.5
                    self.facing_right = False
            else:
                # Muda para o próximo ponto
                self.current_patrol_index = (self.current_patrol_index + self.patrol_direction) % len(self.patrol_points)
        else:
            # Movimento aleatório
            self.move_timer += dt
            if self.move_timer >= self.move_duration:
                self.move_direction *= -1
                self.move_timer = 0
                self.move_duration = random.uniform(2, 5)
            
            self.velocity[0] = self.move_direction * self.speed * 0.3
            if self.move_direction > 0:
                self.facing_right = True
            else:
                self.facing_right = False
    
    def idle(self, dt):
        """Fica idle"""
        self.velocity[0] = 0
    
    def take_damage(self, amount, source=None):
        """Recebe dano"""
        if self.invincible:
            return False
        
        # Aplica dano
        success = super().take_damage(amount, source)
        
        if success:
            # Reage ao dano
            self.state = "hurt"
            
            # Empurra para trás
            if source:
                direction = 1 if source.x < self.x else -1
                self.velocity[0] = direction * 3
            
            # Efeito visual
            self.attack_timer = 0.3
        
        return success
    
    def apply_effect(self, effect):
        """Aplica um efeito ao inimigo"""
        if isinstance(effect, ConfusionEffect):
            self.is_confused = True
            self.confusion_timer = effect.duration
        
        super().add_effect(effect)
    
    def set_target(self, target):
        """Define o alvo"""
        self.target = target
    
    def set_patrol_points(self, points):
        """Define pontos de patrulha"""
        self.patrol_points = points
    
    def add_patrol_point(self, point):
        """Adiciona um ponto de patrulha"""
        self.patrol_points.append(point)
    
    def draw(self, surface, camera):
        """Desenha o inimigo"""
        super().draw(surface, camera)
        
        # Desenha barra de vida
        if self.health < self.max_health:
            screen_pos = camera.world_to_screen((self.x, self.y - self.height // 2 - 10))
            
            bar_width = 30
            bar_height = 4
            health_percent = self.health / self.max_health
            
            # Fundo
            pygame.draw.rect(surface, (50, 50, 50), 
                           (int(screen_pos[0] - bar_width/2), int(screen_pos[1]), bar_width, bar_height), 0)
            # Vida
            pygame.draw.rect(surface, COLORS["RED"], 
                           (int(screen_pos[0] - bar_width/2 + 1), int(screen_pos[1] + 1), 
                            int((bar_width - 2) * health_percent), bar_height - 2), 0)
        
        # Desenha indicador de confusão
        if self.is_confused:
            screen_pos = camera.world_to_screen((self.x, self.y - self.height // 2 - 15))
            pygame.draw.circle(surface, COLORS["PINK"], (int(screen_pos[0]), int(screen_pos[1])), 5, 1)


class BasicEnemy(Enemy):
    """Inimigo básico"""
    
    def __init__(self, x, y):
        super().__init__(x, y, "basic")


class FastEnemy(Enemy):
    """Inimigo rápido"""
    
    def __init__(self, x, y):
        super().__init__(x, y, "fast")
        self.move_duration = random.uniform(1, 3)  # Muda de direção mais rápido


class TankEnemy(Enemy):
    """Inimigo tank"""
    
    def __init__(self, x, y):
        super().__init__(x, y, "tank")
        self.health = 100
        self.max_health = 100
        self.damage = 15
        self.speed = 1.5
