"""
Sistema de câmera para o jogo
"""

import pygame
from config import *

class Camera:
    """Câmera que segue o jogador"""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.x = 0
        self.y = 0
        self.target = None
        self.offset_x = 0
        self.offset_y = 0
        self.shake_intensity = 0
        self.shake_duration = 0
        self.shake_timer = 0
    
    def set_target(self, target):
        """Define o alvo para a câmera seguir"""
        self.target = target
    
    def set_offset(self, offset_x, offset_y):
        """Define um offset para a câmera"""
        self.offset_x = offset_x
        self.offset_y = offset_y
    
    def shake(self, intensity=10, duration=0.5):
        """Adiciona efeito de shake na câmera"""
        self.shake_intensity = intensity
        self.shake_duration = duration
        self.shake_timer = 0
    
    def update(self, dt):
        """Atualiza a posição da câmera"""
        if self.target:
            # Segue o alvo com suavização
            target_x = self.target.x - self.width // 2 + self.offset_x
            target_y = self.target.y - self.height // 2 + self.offset_y
            
            # Suavização
            self.x += (target_x - self.x) * CAMERA_SMOOTHNESS * dt * 60
            self.y += (target_y - self.y) * CAMERA_SMOOTHNESS * dt * 60
        
        # Atualiza shake
        if self.shake_timer < self.shake_duration:
            self.shake_timer += dt
            if self.shake_timer >= self.shake_duration:
                self.shake_intensity = 0
                self.shake_timer = 0
        
    def get_shake_offset(self):
        """Retorna o offset de shake"""
        if self.shake_intensity > 0:
            import random
            return (
                random.uniform(-self.shake_intensity, self.shake_intensity),
                random.uniform(-self.shake_intensity, self.shake_intensity)
            )
        return (0, 0)
    
    def get_rect(self):
        """Retorna o retângulo da câmera"""
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def world_to_screen(self, world_pos):
        """Converte coordenadas do mundo para a tela"""
        shake_x, shake_y = self.get_shake_offset()
        return (
            world_pos[0] - self.x + shake_x,
            world_pos[1] - self.y + shake_y
        )
    
    def screen_to_world(self, screen_pos):
        """Converte coordenadas da tela para o mundo"""
        shake_x, shake_y = self.get_shake_offset()
        return (
            screen_pos[0] + self.x - shake_x,
            screen_pos[1] + self.y - shake_y
        )
    
    def apply(self, entity):
        """Aplica a câmera a uma entidade (retorna posição na tela)"""
        return self.world_to_screen((entity.x, entity.y))
    
    def clamp_to_level(self, level_width, level_height):
        """Limita a câmera aos limites do level"""
        self.x = max(0, min(self.x, level_width - self.width))
        self.y = max(0, min(self.y, level_height - self.height))
