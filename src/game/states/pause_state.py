"""
Estado de pause
"""

import pygame
from config import *
from game.states.base_state import BaseState
from game.utils.helpers import *

class PauseState(BaseState):
    """Estado de pause"""
    
    def __init__(self, game):
        super().__init__(game)
        
        # Opções do menu de pause
        self.options = [
            {"text": "Continuar", "action": "resume"},
            {"text": "Reiniciar", "action": "restart"},
            {"text": "Salvar Jogo", "action": "save"},
            {"text": "Opções", "action": "options"},
            {"text": "Menu Principal", "action": "menu"},
            {"text": "Sair", "action": "quit"}
        ]
        
        self.selected_option = 0
        self.option_spacing = 40
        self.start_y = SCREEN_HEIGHT // 2 - len(self.options) * self.option_spacing // 2
        
        # Animação
        self.alpha = 0
        self.target_alpha = 255
        self.fade_speed = 10
    
    def enter(self):
        """Chamado quando o estado é ativado"""
        super().enter()
        self.alpha = 0
    
    def exit(self):
        """Chamado quando o estado é desativado"""
        super().exit()
    
    def update(self, dt):
        """Atualiza o pause"""
        # Animação de fade in
        if self.alpha < self.target_alpha:
            self.alpha = min(self.alpha + self.fade_speed, self.target_alpha)
    
    def draw(self, surface):
        """Desenha o pause"""
        # Desenha o estado anterior (jogo)
        self.game.states[self.game.previous_state].draw(surface)
        
        # Overlay escuro
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        surface.blit(overlay, (0, 0))
        
        # Desenha opções do menu
        font = pygame.font.Font(None, 36)
        
        # Título
        title = font.render("PAUSE", True, COLORS["WHITE"])
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        surface.blit(title, title_rect)
        
        for i, option in enumerate(self.options):
            # Calcula posição
            x = SCREEN_WIDTH // 2
            y = self.start_y + i * self.option_spacing
            
            # Cor com base na seleção
            if i == self.selected_option:
                color = COLORS["NEON_GREEN"]
                size = 40
            else:
                color = COLORS["WHITE"]
                size = 36
            
            # Animação de pulso para a opção selecionada
            if i == self.selected_option:
                pulse = math.sin(pygame.time.get_ticks() * 0.005) * 5
                current_size = size + int(pulse)
            else:
                current_size = size
            
            # Desenha texto
            text_surface = font.render(option["text"], True, color)
            if i == self.selected_option:
                # Efeito de brilho
                glow_surface = pygame.Surface(text_surface.get_size(), pygame.SRCALPHA)
                glow_surface.fill((255, 255, 255, 50))
                surface.blit(glow_surface, (x - text_surface.get_width() // 2 - 5, y - text_surface.get_height() // 2 - 5))
            
            text_rect = text_surface.get_rect(center=(x, y))
            surface.blit(text_surface, text_rect)
        
        # Desenha overlay de fade
        if self.alpha < self.target_alpha:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 255 - self.alpha))
            surface.blit(overlay, (0, 0))
    
    def handle_event(self, event):
        """Lida com eventos"""
        if event.type == pygame.QUIT:
            pygame.quit()
            import sys
            sys.exit()
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.change_state(self.game.previous_state)
            
            elif event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % len(self.options)
            
            elif event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(self.options)
            
            elif event.key == pygame.K_RETURN:
                self.select_option()
    
    def select_option(self):
        """Seleciona a opção atual"""
        option = self.options[self.selected_option]
        action = option["action"]
        
        if action == "resume":
            self.change_state(self.game.previous_state)
        elif action == "restart":
            self.game.states["game"].reset_game()
            self.change_state("game")
        elif action == "save":
            self.game.states["game"].save_game()
        elif action == "options":
            # Abriria o menu de opções
            pass
        elif action == "menu":
            self.change_state("menu")
        elif action == "quit":
            pygame.quit()
            import sys
            sys.exit()
