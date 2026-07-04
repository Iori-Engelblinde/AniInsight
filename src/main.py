#!/usr/bin/env python3
"""
AniInsight - Jogo 2D de plataforma com poderes de telepatia

Desenvolvido por: Iori-Engelblinde
Versão: 1.0.0

Controles:
- Setas: Mover
- Espaço: Pular
- E: Telecinesia (puxar/empurrar objetos)
- Q: Trocar de alien
- R: Usar habilidade do alien
- ESC: Pause/Menu
- F: Alternar debug
"""

import pygame
import sys
import os
from config import *
from game.states import MenuState, GameState, PauseState, GameOverState

class Game:
    """Classe principal do jogo"""
    
    def __init__(self):
        """Inicializa o jogo"""
        # Inicializa Pygame
        pygame.init()
        
        # Tenta inicializar o mixer (pode falhar em alguns ambientes)
        try:
            pygame.mixer.init()
        except:
            pass  # Continua sem áudio se não conseguir inicializar
        
        # Configura a tela
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(GAME_NAME)
        
        # Clock
        self.clock = pygame.time.Clock()
        
        # Estados do jogo
        self.states = {}
        self.current_state = None
        self.previous_state = None
        
        # Inicializa estados
        self.initialize_states()
        
        # Estado inicial
        self.change_state("menu")
        
        # Variáveis de controle
        self.running = True
        self.dt = 0
    
    def initialize_states(self):
        """Inicializa todos os estados"""
        self.states["menu"] = MenuState(self)
        self.states["game"] = GameState(self)
        self.states["pause"] = PauseState(self)
        self.states["game_over"] = GameOverState(self)
    
    def change_state(self, state_name):
        """Muda para outro estado"""
        if self.current_state:
            self.current_state.exit()
            self.previous_state = self.current_state.__class__.__name__
        
        self.current_state = self.states[state_name]
        self.current_state.enter()
    
    def run(self):
        """Loop principal do jogo"""
        while self.running:
            # Calcula delta time
            self.dt = self.clock.tick(FPS) / 1000.0
            
            # Processa eventos
            self.process_events()
            
            # Atualiza o estado atual
            if self.current_state:
                self.current_state.update(self.dt)
            
            # Desenha o estado atual
            if self.current_state:
                self.current_state.draw(self.screen)
            
            # Atualiza a tela
            pygame.display.flip()
        
        # Finaliza o Pygame
        pygame.quit()
        sys.exit()
    
    def process_events(self):
        """Processa eventos do Pygame"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            # Passa o evento para o estado atual
            if self.current_state:
                self.current_state.handle_event(event)
    
    def get_state(self, state_name):
        """Retorna um estado pelo nome"""
        return self.states.get(state_name)


def main():
    """Função principal"""
    # Verifica se está executando a partir do diretório correto
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(os.path.dirname(script_dir))
    
    # Cria e executa o jogo
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
