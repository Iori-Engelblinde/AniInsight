"""
Estado do menu principal
"""

import pygame
import sys
from config import *
from game.states.base_state import BaseState
from game.utils.helpers import *

class MenuState(BaseState):
    """Estado do menu principal"""
    
    def __init__(self, game):
        super().__init__(game)
        
        # Opções do menu
        self.options = [
            {"text": "Novo Jogo", "action": "start_game"},
            {"text": "Continuar", "action": "continue_game"},
            {"text": "Opções", "action": "options"},
            {"text": "Sair", "action": "quit"}
        ]
        
        self.selected_option = 0
        self.option_spacing = 50
        self.start_y = SCREEN_HEIGHT // 2 - len(self.options) * self.option_spacing // 2
        
        # Animação
        self.alpha = 0
        self.target_alpha = 255
        self.fade_speed = 5
        
        # Fundo
        self.background = None
        self.create_background()
        
        # Som
        self.menu_music = None
        self.select_sound = None
    
    def create_background(self):
        """Cria o fundo do menu"""
        self.background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        
        # Gradiente de fundo
        for y in range(SCREEN_HEIGHT):
            ratio = y / SCREEN_HEIGHT
            color = blend_colors(COLORS["BACKGROUND"], (50, 30, 80), ratio)
            pygame.draw.line(self.background, color, (0, y), (SCREEN_WIDTH, y))
        
        # Estrelas de fundo
        for i in range(100):
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            size = random.randint(1, 3)
            brightness = random.randint(100, 255)
            color = (brightness, brightness, brightness)
            pygame.draw.circle(self.background, color, (x, y), size)
        
        # Título
        font = pygame.font.Font(None, 72)
        title = font.render(GAME_NAME, True, COLORS["NEON_PURPLE"])
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
        self.background.blit(title, title_rect)
        
        # Subtítulo
        font = pygame.font.Font(None, 24)
        subtitle = font.render("Um jogo de plataforma com poderes de telepatia", True, COLORS["WHITE"])
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4 + 50))
        self.background.blit(subtitle, subtitle_rect)
    
    def enter(self):
        """Chamado quando o estado é ativado"""
        super().enter()
        self.alpha = 0
        
        # Inicia música do menu
        if self.menu_music is None:
            # Criaria a música aqui se tivéssemos arquivos de áudio
            pass
    
    def exit(self):
        """Chamado quando o estado é desativado"""
        super().exit()
    
    def update(self, dt):
        """Atualiza o menu"""
        # Animação de fade in
        if self.alpha < self.target_alpha:
            self.alpha = min(self.alpha + self.fade_speed, self.target_alpha)
    
    def draw(self, surface):
        """Desenha o menu"""
        # Desenha fundo
        surface.blit(self.background, (0, 0))
        
        # Desenha opções do menu
        font = pygame.font.Font(None, 36)
        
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
        
        # Desenha instruções
        font = pygame.font.Font(None, 24)
        instructions = font.render("Use as setas para selecionar e Enter para confirmar", True, COLORS["GRAY"])
        surface.blit(instructions, (SCREEN_WIDTH // 2 - instructions.get_width() // 2, SCREEN_HEIGHT - 50))
        
        # Desenha overlay de fade
        if self.alpha < self.target_alpha:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 255 - self.alpha))
            surface.blit(overlay, (0, 0))
    
    def handle_event(self, event):
        """Lida com eventos"""
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % len(self.options)
                if self.select_sound:
                    self.select_sound.play()
            
            elif event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(self.options)
                if self.select_sound:
                    self.select_sound.play()
            
            elif event.key == pygame.K_RETURN:
                self.select_option()
            
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
    
    def select_option(self):
        """Seleciona a opção atual"""
        option = self.options[self.selected_option]
        action = option["action"]
        
        if action == "start_game":
            self.change_state("game")
        elif action == "continue_game":
            # Carregaria o jogo salvo
            self.change_state("game")
        elif action == "options":
            # Abriria o menu de opções
            pass
        elif action == "quit":
            pygame.quit()
            sys.exit()
