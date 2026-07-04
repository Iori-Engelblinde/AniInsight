"""
Classe do jogador principal
"""

import pygame
import math
from config import *
from game.entities.entity import Entity, PoisonEffect
from game.utils.helpers import *
from game.utils.sprite_generator import sprite_generator

class Player(Entity):
    """Jogador principal com poderes de telepatia"""
    
    def __init__(self, x, y):
        super().__init__(x, y, 24, 48, "player")
        
        # Configurações do jogador
        self.speed = PLAYER_SPEED
        self.jump_strength = JUMP_STRENGTH
        self.max_health = PLAYER_HEALTH
        self.health = self.max_health
        self.max_mana = PLAYER_MANA
        self.mana = self.max_mana
        self.mana_regen = PLAYER_MANA_REGEN
        
        # Aliens disponíveis
        self.aliens = []
        self.current_alien_index = -1  # -1 = humano
        self.current_alien = None
        
        # Telecinesia
        self.telekinesis_active = False
        self.telekinesis_target = None
        self.telekinesis_range = TELEKINESIS_RANGE
        self.telekinesis_pull_strength = TELEKINESIS_PULL_STRENGTH
        self.telekinesis_push_strength = TELEKINESIS_PUSH_STRENGTH
        self.telekinesis_mana_cost = TELEKINESIS_MANA_COST
        
        # Controles
        self.move_left = False
        self.move_right = False
        self.jump_pressed = False
        self.jump_released = False
        self.telekinesis_pressed = False
        self.switch_alien_pressed = False
        self.ability_pressed = False
        
        # Estado
        self.on_ground = False
        self.can_jump = False
        self.jump_buffer = 0
        self.jump_buffer_time = 0.1
        
        # Animações
        self.animations = {
            "idle": {"frames": [], "speed": 0.05, "loop": True},
            "run": {"frames": [], "speed": 0.1, "loop": True},
            "jump": {"frames": [], "speed": 0.05, "loop": False},
            "fall": {"frames": [], "speed": 0.05, "loop": True},
            "telekinesis": {"frames": [], "speed": 0.1, "loop": False},
            "ability": {"frames": [], "speed": 0.1, "loop": False}
        }
        
        # Sprite
        self.sprite_generator = sprite_generator
        self.update_sprite()
        
        # Cooldowns
        self.telekinesis_cooldown = Cooldown(0.2)
        self.switch_cooldown = Cooldown(0.3)
        self.ability_cooldown = Cooldown(0.5)
        
        # Efeitos visuais
        self.show_telekinesis_indicator = False
        self.telekinesis_indicator_timer = 0
    
    def update_sprite(self):
        """Atualiza o sprite do jogador"""
        alien_type = None
        if self.current_alien:
            alien_type = self.current_alien.type
        
        direction = "right" if self.facing_right else "left"
        
        # Gera sprite com base no estado atual
        if self.current_animation == "run":
            frame = int(self.animation_frame * 10) % 4
            self.sprite = self.sprite_generator.generate_player_sprite(
                size=(32, 48), direction=direction, action="run", 
                alien_type=alien_type, frame=frame
            )
        elif self.current_animation == "jump":
            self.sprite = self.sprite_generator.generate_player_sprite(
                size=(32, 48), direction=direction, action="jump",
                alien_type=alien_type, frame=0
            )
        elif self.current_animation == "fall":
            self.sprite = self.sprite_generator.generate_player_sprite(
                size=(32, 48), direction=direction, action="jump",
                alien_type=alien_type, frame=1
            )
        elif self.current_animation == "ability":
            frame = int(self.animation_frame * 10) % 3
            self.sprite = self.sprite_generator.generate_player_sprite(
                size=(32, 48), direction=direction, action="ability",
                alien_type=alien_type, frame=frame
            )
        elif self.current_animation == "telekinesis":
            frame = int(self.animation_frame * 10) % 2
            self.sprite = self.sprite_generator.generate_player_sprite(
                size=(32, 48), direction=direction, action="ability",
                alien_type=alien_type, frame=frame
            )
        else:  # idle
            frame = int(self.animation_frame * 10) % 2
            self.sprite = self.sprite_generator.generate_player_sprite(
                size=(32, 48), direction=direction, action="idle",
                alien_type=alien_type, frame=frame
            )
    
    def update(self, dt):
        """Atualiza o jogador"""
        if not self.active:
            return
        
        # Atualiza cooldowns
        self.telekinesis_cooldown.update(dt)
        self.switch_cooldown.update(dt)
        self.ability_cooldown.update(dt)
        
        # Regenera mana
        self.mana = min(self.mana + self.mana_regen * dt * 60, self.max_mana)
        
        # Atualiza estado de animação
        self.update_animation_state()
        
        # Movimento horizontal
        self.handle_movement(dt)
        
        # Pulos
        self.handle_jump(dt)
        
        # Telecinesia
        self.handle_telekinesis(dt)
        
        # Habilidades dos aliens
        self.handle_abilities(dt)
        
        # Troca de alien
        self.handle_alien_switch()
        
        # Atualiza a entidade base
        super().update(dt)
        
        # Atualiza sprite
        self.update_sprite()
        
        # Atualiza indicador de telecinesia
        if self.show_telekinesis_indicator:
            self.telekinesis_indicator_timer -= dt
            if self.telekinesis_indicator_timer <= 0:
                self.show_telekinesis_indicator = False
    
    def update_animation_state(self):
        """Atualiza o estado da animação"""
        # Determina a animação com base no estado
        if not self.on_ground:
            if self.velocity[1] < 0:
                self.current_animation = "jump"
            else:
                self.current_animation = "fall"
        elif abs(self.velocity[0]) > 0.1:
            self.current_animation = "run"
        else:
            self.current_animation = "idle"
    
    def handle_movement(self, dt):
        """Lida com o movimento horizontal"""
        # Reseta aceleração
        self.acceleration[0] = 0
        
        # Movimento para a esquerda
        if self.move_left:
            self.acceleration[0] = -self.speed
            self.facing_right = False
        
        # Movimento para a direita
        if self.move_right:
            self.acceleration[0] = self.speed
            self.facing_right = True
        
        # Aplica atrito se não estiver se movendo
        if not self.move_left and not self.move_right and self.on_ground:
            self.velocity[0] *= FRICTION
    
    def handle_jump(self, dt):
        """Lida com pulos"""
        # Buffer de pulo
        if self.jump_pressed:
            self.jump_buffer = self.jump_buffer_time
        
        # Consome o buffer
        if self.jump_buffer > 0:
            self.jump_buffer -= dt
        
        # Pulando
        if (self.jump_pressed or self.jump_buffer > 0) and self.can_jump:
            self.velocity[1] = self.jump_strength
            self.on_ground = False
            self.can_jump = False
            self.jump_buffer = 0
            self.jump_pressed = False
        
        # Reseta can_jump quando toca o chão
        if self.on_ground:
            self.can_jump = True
        else:
            self.can_jump = False
    
    def handle_telekinesis(self, dt):
        """Lida com a telecinesia"""
        if self.telekinesis_pressed and self.telekinesis_cooldown.is_ready():
            if self.telekinesis_active:
                # Desativa telecinesia
                self.telekinesis_active = False
                self.telekinesis_target = None
                self.telekinesis_cooldown.start()
            else:
                # Ativa telecinesia
                if self.mana >= self.telekinesis_mana_cost:
                    self.telekinesis_active = True
                    self.mana -= self.telekinesis_mana_cost
                    self.telekinesis_cooldown.start()
                    self.show_telekinesis_indicator = True
                    self.telekinesis_indicator_timer = 0.5
        
        # Se telecinesia estiver ativa, tenta encontrar alvo
        if self.telekinesis_active and self.telekinesis_target is None:
            # Procura por objetos interativos no range
            pass  # Será implementado no game state
    
    def handle_abilities(self, dt):
        """Lida com habilidades dos aliens"""
        if self.ability_pressed and self.ability_cooldown.is_ready():
            if self.current_alien:
                success = self.current_alien.use_ability(self)
                if success:
                    self.ability_cooldown.start()
    
    def handle_alien_switch(self):
        """Lida com a troca de aliens"""
        if self.switch_alien_pressed and self.switch_cooldown.is_ready():
            self.switch_alien()
            self.switch_cooldown.start()
            self.switch_alien_pressed = False
    
    def switch_alien(self, direction=1):
        """Troca para o próximo alien"""
        if not self.aliens:
            return
        
        if self.current_alien_index == -1:
            # De humano para primeiro alien
            self.current_alien_index = 0
        else:
            # Troca entre aliens
            self.current_alien_index = (self.current_alien_index + direction) % len(self.aliens)
        
        # Define o alien atual
        if self.current_alien_index == -1:
            self.current_alien = None
        else:
            self.current_alien = self.aliens[self.current_alien_index]
        
        # Atualiza sprite
        self.update_sprite()
    
    def add_alien(self, alien):
        """Adiciona um alien à lista"""
        self.aliens.append(alien)
        if self.current_alien is None:
            self.current_alien = alien
            self.current_alien_index = 0
    
    def set_telekinesis_target(self, target):
        """Define o alvo da telecinesia"""
        if self.telekinesis_active:
            self.telekinesis_target = target
    
    def clear_telekinesis_target(self):
        """Limpa o alvo da telecinesia"""
        self.telekinesis_target = None
    
    def pull_object(self, obj, dt):
        """Puxa um objeto"""
        if not self.telekinesis_active or self.telekinesis_target != obj:
            return
        
        # Calcula direção
        dx = self.x - obj.x
        dy = self.y - obj.y
        dist = math.sqrt(dx**2 + dy**2)
        
        if dist > 0:
            # Normaliza e aplica força
            force = min(self.telekinesis_pull_strength * (1 + (self.telekinesis_range - dist) / self.telekinesis_range), 
                       self.telekinesis_pull_strength * 2)
            
            obj.velocity[0] += (dx / dist) * force * dt * 60
            obj.velocity[1] += (dy / dist) * force * dt * 60
        
        # Consome mana gradualmente
        self.mana -= self.telekinesis_mana_cost * 0.1 * dt * 60
        if self.mana <= 0:
            self.telekinesis_active = False
            self.telekinesis_target = None
    
    def push_object(self, obj, direction):
        """Empurra um objeto"""
        if not self.telekinesis_active:
            return
        
        # Aplica força na direção especificada
        force = self.telekinesis_push_strength
        obj.velocity[0] += direction[0] * force * 60
        obj.velocity[1] += direction[1] * force * 60
        
        # Desativa telecinesia após empurrar
        self.telekinesis_active = False
        self.telekinesis_target = None
        self.telekinesis_cooldown.start()
    
    def draw(self, surface, camera):
        """Desenha o jogador"""
        super().draw(surface, camera)
        
        # Desenha indicador de telecinesia
        if self.show_telekinesis_indicator:
            screen_pos = camera.world_to_screen((self.x, self.y))
            
            # Círculo de range
            alpha = int(255 * (self.telekinesis_indicator_timer / 0.5))
            color = (150, 100, 255, alpha)
            
            # Desenha círculo de range (simplificado)
            radius = self.telekinesis_range
            pygame.draw.circle(surface, color, (int(screen_pos[0]), int(screen_pos[1])), 
                             radius, 2)
    
    def draw_ui(self, surface):
        """Desenha a UI do jogador"""
        # Barra de vida
        bar_width = HEALTH_BAR_WIDTH
        bar_height = HEALTH_BAR_HEIGHT
        bar_x = 20
        bar_y = 20
        
        # Fundo
        pygame.draw.rect(surface, (50, 50, 50), (bar_x, bar_y, bar_width, bar_height), 0)
        # Vida
        health_percent = self.health / self.max_health
        pygame.draw.rect(surface, COLORS["HEALTH_BAR"], 
                        (bar_x + 2, bar_y + 2, int((bar_width - 4) * health_percent), bar_height - 4), 0)
        # Borda
        pygame.draw.rect(surface, COLORS["WHITE"], (bar_x, bar_y, bar_width, bar_height), 1)
        
        # Barra de mana
        bar_width = MANA_BAR_WIDTH
        bar_height = MANA_BAR_HEIGHT
        bar_x = 20
        bar_y = 50
        
        # Fundo
        pygame.draw.rect(surface, (50, 50, 50), (bar_x, bar_y, bar_width, bar_height), 0)
        # Mana
        mana_percent = self.mana / self.max_mana
        pygame.draw.rect(surface, COLORS["MANA_BAR"], 
                        (bar_x + 2, bar_y + 2, int((bar_width - 4) * mana_percent), bar_height - 4), 0)
        # Borda
        pygame.draw.rect(surface, COLORS["WHITE"], (bar_x, bar_y, bar_width, bar_height), 1)
        
        # Nome do alien atual
        alien_name = "Humano"
        if self.current_alien:
            alien_name = self.current_alien.type
        
        font = pygame.font.Font(None, 24)
        text = font.render(f"Atual: {alien_name}", True, COLORS["WHITE"])
        surface.blit(text, (20, 85))
        
        # Instruções
        instructions = [
            "Setas: Mover",
            "Espaço: Pular",
            "E: Telecinesia",
            "Q: Trocar Alien",
            "R: Habilidade"
        ]
        
        for i, text_str in enumerate(instructions):
            text = font.render(text_str, True, COLORS["WHITE"])
            surface.blit(text, (SCREEN_WIDTH - 200, 20 + i * 25))
    
    def reset(self):
        """Reseta o jogador"""
        self.health = self.max_health
        self.mana = self.max_mana
        self.velocity = [0, 0]
        self.on_ground = False
        self.can_jump = False
        self.telekinesis_active = False
        self.telekinesis_target = None
        self.current_animation = "idle"
        self.animation_frame = 0
