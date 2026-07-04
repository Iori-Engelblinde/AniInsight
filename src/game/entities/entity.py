"""
Classe base para todas as entidades do jogo
"""

import pygame
from config import *
from game.utils.helpers import *

class Entity:
    """Classe base para entidades"""
    
    def __init__(self, x, y, width, height, tag="entity"):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.tag = tag
        self.active = True
        self.visible = True
        
        # Física
        self.velocity = [0, 0]
        self.acceleration = [0, 0]
        self.on_ground = False
        self.facing_right = True
        
        # Colisão
        self.collidable = True
        self.collision_rect = pygame.Rect(0, 0, width, height)
        self.update_collision_rect()
        
        # Sprite
        self.sprite = None
        self.sprite_offset = (0, 0)
        self.animation_frame = 0
        self.animation_speed = 0.1
        self.current_animation = "idle"
        self.animations = {}
        
        # Estado
        self.health = 100
        self.max_health = 100
        self.invincible = False
        self.invincibility_timer = 0
        self.invincibility_duration = 0.5
        
        # Efeitos
        self.effects = []
    
    def update_collision_rect(self):
        """Atualiza o retângulo de colisão"""
        self.collision_rect.x = int(self.x - self.width // 2)
        self.collision_rect.y = int(self.y - self.height // 2)
        self.collision_rect.width = self.width
        self.collision_rect.height = self.height
    
    def update(self, dt):
        """Atualiza a entidade"""
        if not self.active:
            return
        
        # Atualiza posição
        self.x += self.velocity[0] * dt * 60
        self.y += self.velocity[1] * dt * 60
        
        # Aplica aceleração
        self.velocity[0] += self.acceleration[0] * dt * 60
        self.velocity[1] += self.acceleration[1] * dt * 60
        
        # Aplica gravidade
        if not self.on_ground:
            self.velocity[1] += GRAVITY * dt * 60
        
        # Limita velocidade de queda
        self.velocity[1] = max(self.velocity[1], -MAX_FALL_SPEED)
        
        # Aplica atrito
        if self.on_ground:
            self.velocity[0] *= FRICTION
        
        # Atualiza retângulo de colisão
        self.update_collision_rect()
        
        # Atualiza invencibilidade
        if self.invincible:
            self.invincibility_timer -= dt
            if self.invincibility_timer <= 0:
                self.invincible = False
        
        # Atualiza animações
        self.update_animation(dt)
        
        # Atualiza efeitos
        self.update_effects(dt)
    
    def update_animation(self, dt):
        """Atualiza a animação"""
        self.animation_frame += self.animation_speed * dt * 60
        
        # Verifica se precisa trocar de animação
        if self.current_animation in self.animations:
            anim = self.animations[self.current_animation]
            if self.animation_frame >= len(anim):
                if anim.loop:
                    self.animation_frame = 0
                else:
                    self.animation_frame = len(anim) - 1
    
    def update_effects(self, dt):
        """Atualiza os efeitos aplicados à entidade"""
        for effect in self.effects[:]:
            effect.update(dt)
            if effect.expired():
                self.effects.remove(effect)
    
    def draw(self, surface, camera):
        """Desenha a entidade"""
        if not self.visible or not self.active:
            return
        
        # Obtém a posição na tela
        screen_pos = camera.world_to_screen((self.x, self.y))
        
        # Desenha sprite
        if self.sprite:
            sprite = self.get_current_sprite()
            if sprite:
                # Aplica offset do sprite
                offset_x = self.sprite_offset[0]
                if not self.facing_right:
                    offset_x = -offset_x
                
                surface.blit(
                    sprite,
                    (int(screen_pos[0] + offset_x), int(screen_pos[1] + self.sprite_offset[1]))
                )
        
        # Desenha hitbox (debug)
        if SHOW_HITBOXES:
            rect = self.collision_rect.copy()
            rect.x -= camera.x
            rect.y -= camera.y
            pygame.draw.rect(surface, COLORS["RED"], rect, 1)
    
    def get_current_sprite(self):
        """Retorna o sprite atual"""
        return self.sprite
    
    def take_damage(self, amount, source=None):
        """Recebe dano"""
        if self.invincible or not self.active:
            return False
        
        self.health -= amount
        
        if self.health <= 0:
            self.health = 0
            self.die(source)
        else:
            # Ativa invencibilidade temporária
            self.invincible = True
            self.invincibility_timer = self.invincibility_duration
        
        return True
    
    def heal(self, amount):
        """Recupera vida"""
        self.health = min(self.health + amount, self.max_health)
    
    def die(self, source=None):
        """Morre"""
        self.active = False
        self.visible = False
    
    def add_effect(self, effect):
        """Adiciona um efeito à entidade"""
        # Verifica se já tem o mesmo efeito
        for e in self.effects:
            if e.__class__ == effect.__class__:
                e.reset()  # Reinicia o efeito
                return
        
        self.effects.append(effect)
    
    def has_effect(self, effect_type):
        """Verifica se tem um efeito do tipo especificado"""
        for effect in self.effects:
            if isinstance(effect, effect_type):
                return True
        return False
    
    def get_effect(self, effect_type):
        """Retorna o primeiro efeito do tipo especificado"""
        for effect in self.effects:
            if isinstance(effect, effect_type):
                return effect
        return None
    
    def collides_with(self, other):
        """Verifica colisão com outra entidade"""
        if not self.collidable or not other.collidable:
            return False
        return self.collision_rect.colliderect(other.collision_rect)
    
    def collides_with_rect(self, rect):
        """Verifica colisão com um retângulo"""
        if not self.collidable:
            return False
        return self.collision_rect.colliderect(rect)
    
    def set_position(self, x, y):
        """Define a posição"""
        self.x = x
        self.y = y
        self.update_collision_rect()
    
    def move(self, dx, dy):
        """Move a entidade"""
        self.x += dx
        self.y += dy
        self.update_collision_rect()
    
    def flip(self):
        """Inverte a direção"""
        self.facing_right = not self.facing_right
    
    def look_at(self, target_x, target_y):
        """Olha na direção de um alvo"""
        if target_x > self.x:
            self.facing_right = True
        else:
            self.facing_right = False
    
    def distance_to(self, other):
        """Calcula a distância até outra entidade"""
        return distance((self.x, self.y), (other.x, other.y))
    
    def distance_to_point(self, point):
        """Calcula a distância até um ponto"""
        return distance((self.x, self.y), point)

class Effect:
    """Classe base para efeitos que podem ser aplicados a entidades"""
    
    def __init__(self, duration, **kwargs):
        self.duration = duration
        self.remaining = duration
        self.active = True
        self.data = kwargs
    
    def update(self, dt):
        """Atualiza o efeito"""
        self.remaining -= dt
        if self.remaining <= 0:
            self.active = False
    
    def expired(self):
        """Verifica se o efeito expirou"""
        return not self.active
    
    def reset(self):
        """Reinicia o efeito"""
        self.remaining = self.duration
        self.active = True
    
    def apply(self, entity):
        """Aplica o efeito a uma entidade (chamado a cada frame)"""
        pass

class SlowEffect(Effect):
    """Efeito de lentidão"""
    
    def __init__(self, duration, factor=0.5):
        super().__init__(duration, factor=factor)
        self.factor = factor
    
    def apply(self, entity):
        """Aplica a lentidão"""
        entity.velocity[0] *= self.factor
        entity.velocity[1] *= self.factor

class PoisonEffect(Effect):
    """Efeito de veneno"""
    
    def __init__(self, duration, damage_per_second=5, source=None):
        super().__init__(duration, damage_per_second=damage_per_second, source=source)
        self.damage_per_second = damage_per_second
        self.source = source
        self.timer = 0
        self.tick_interval = 0.5
    
    def update(self, dt):
        """Atualiza o efeito"""
        super().update(dt)
        self.timer += dt
    
    def apply(self, entity):
        """Aplica o dano do veneno"""
        if self.timer >= self.tick_interval:
            entity.take_damage(self.damage_per_second * self.tick_interval, self.source)
            self.timer = 0

class ConfusionEffect(Effect):
    """Efeito de confusão"""
    
    def __init__(self, duration):
        super().__init__(duration)
    
    def apply(self, entity):
        """Inverte os controles do inimigo"""
        if hasattr(entity, 'velocity'):
            entity.velocity[0] *= -1
