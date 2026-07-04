"""
Classe base para estados do jogo
"""

import pygame
from config import *

class BaseState:
    """Classe base para todos os estados do jogo"""
    
    def __init__(self, game):
        self.game = game
        self.active = False
    
    def enter(self):
        """Chamado quando o estado é ativado"""
        self.active = True
    
    def exit(self):
        """Chamado quando o estado é desativado"""
        self.active = False
    
    def update(self, dt):
        """Atualiza o estado"""
        pass
    
    def draw(self, surface):
        """Desenha o estado"""
        pass
    
    def handle_event(self, event):
        """Lida com eventos"""
        pass
    
    def change_state(self, state_name):
        """Muda para outro estado"""
        self.game.change_state(state_name)
