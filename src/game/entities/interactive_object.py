"""
Objetos interativos que podem ser manipulados com telecinesia
"""

import pygame
from config import OBJECT_CONFIGS
from game.entities.entity import Entity
from game.utils.sprite_generator import sprite_generator

class InteractiveObject(Entity):
    """Objeto interativo que pode ser puxado/empurrado com telecinesia"""
    
    def __init__(self, x, y, obj_type="box"):
        config = OBJECT_CONFIGS.get(obj_type, OBJECT_CONFIGS["box"])
        super().__init__(x, y, config["size"][0], config["size"][1], "interactive_object")
        
        self.type = obj_type
        self.weight = config.get("weight", 1.0)
        self.can_pull = config.get("can_pull", True)
        self.can_push = config.get("can_push", True)
        self.color = config.get("color", (200, 200, 200))
        
        # Física
        self.friction = 0.95
        self.max_speed = 15
        
        # Estado
        self.is_held = False
        self.held_by = None
        
        # Sprite
        self.sprite_generator = sprite_generator
        self.update_sprite()
    
    def update_sprite(self):
        """Atualiza o sprite"""
        self.sprite = self.sprite_generator.generate_object_sprite(self.type, self.get_size())
    
    def get_size(self):
        """Retorna o tamanho do objeto"""
        return (self.width, self.height)
    
    def update(self, dt):
        """Atualiza o objeto"""
        if not self.active:
            return
        
        # Aplica atrito
        self.velocity[0] *= self.friction
        self.velocity[1] *= self.friction
        
        # Limita velocidade
        speed = (self.velocity[0]**2 + self.velocity[1]**2)**0.5
        if speed > self.max_speed:
            factor = self.max_speed / speed
            self.velocity[0] *= factor
            self.velocity[1] *= factor
        
        # Atualiza a entidade base
        super().update(dt)
        
        # Atualiza sprite
        self.update_sprite()
    
    def draw(self, surface, camera):
        """Desenha o objeto"""
        super().draw(surface, camera)
        
        # Desenha indicador se estiver sendo segurado
        if self.is_held:
            screen_pos = camera.world_to_screen((self.x, self.y))
            pygame.draw.circle(surface, (0, 255, 0), (int(screen_pos[0]), int(screen_pos[1])), 
                             self.width // 2 + 5, 2)
    
    def apply_force(self, force_x, force_y):
        """Aplica uma força ao objeto"""
        # Leva em consideração o peso
        self.velocity[0] += force_x / self.weight
        self.velocity[1] += force_y / self.weight
    
    def set_held(self, held_by, is_held):
        """Define se o objeto está sendo segurado"""
        self.is_held = is_held
        self.held_by = held_by
        
        if is_held:
            # Para o objeto quando é pego
            self.velocity = [0, 0]
    
    def can_be_pulled(self):
        """Verifica se pode ser puxado"""
        return self.can_pull and self.active
    
    def can_be_pushed(self):
        """Verifica se pode ser empurrado"""
        return self.can_push and self.active


class Box(InteractiveObject):
    """Caixa de madeira"""
    
    def __init__(self, x, y):
        super().__init__(x, y, "box")


class Barrel(InteractiveObject):
    """Barril"""
    
    def __init__(self, x, y):
        super().__init__(x, y, "barrel")
        self.friction = 0.9  # Menos atrito para rolar
    
    def update(self, dt):
        """Atualiza o barril (rola)"""
        super().update(dt)
        
        # Se estiver se movendo rápido, gira
        if abs(self.velocity[0]) > 1:
            # Ajusta o sprite para simular rotação
            pass


class MetalBox(InteractiveObject):
    """Caixa metálica (mais pesada)"""
    
    def __init__(self, x, y):
        super().__init__(x, y, "metal_box")
        self.weight = 3.0
        self.friction = 0.98
