"""
Gerador de sprites procedural em Pixel Art
Cria sprites com estilo vibrante e colorido
"""

import pygame
import math
import random
from config import COLORS, scale_value

class SpriteGenerator:
    """Gera sprites proceduralmente com estilo Pixel Art"""
    
    def __init__(self):
        self.cache = {}
    
    def generate_player_sprite(self, size=(32, 48), direction="right", action="idle", 
                               alien_type=None, frame=0):
        """Gera sprite do jogador ou alien"""
        cache_key = f"player_{size}_{direction}_{action}_{alien_type}_{frame}"
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        width, height = size
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        # Cores baseadas no tipo de alien ou jogador
        if alien_type == "Lunario":
            primary = (100, 180, 255)
            secondary = (150, 200, 255)
            accent = (200, 220, 255)
            outline = (50, 100, 200)
        elif alien_type == "Marciano":
            primary = (50, 200, 50)
            secondary = (80, 220, 80)
            accent = (100, 255, 100)
            outline = (20, 100, 20)
        elif alien_type == "Plutoniano":
            primary = (200, 50, 200)
            secondary = (220, 80, 220)
            accent = (255, 100, 255)
            outline = (100, 20, 100)
        elif alien_type == "Transnetuniano":
            primary = (255, 200, 50)
            secondary = (255, 220, 80)
            accent = (255, 240, 100)
            outline = (150, 100, 20)
        else:  # Humano
            primary = (255, 100, 100)
            secondary = (255, 150, 150)
            accent = (255, 200, 200)
            outline = (150, 50, 50)
        
        # Desenha o corpo
        self._draw_body(surface, width, height, primary, secondary, accent, outline, action, frame)
        
        # Desenha a cabeça
        self._draw_head(surface, width, height, primary, secondary, accent, outline, action, frame, alien_type)
        
        # Desenha os braços
        self._draw_arms(surface, width, height, primary, secondary, accent, outline, action, frame, direction)
        
        # Desenha as pernas
        self._draw_legs(surface, width, height, primary, secondary, accent, outline, action, frame, direction)
        
        # Efeitos especiais baseados no alien
        if alien_type == "Lunario" and action == "ability":
            self._draw_ice_effect(surface, width, height, frame)
        elif alien_type == "Marciano" and action == "ability":
            self._draw_poison_effect(surface, width, height, frame)
        elif alien_type == "Plutoniano" and action == "ability":
            self._draw_energy_effect(surface, width, height, frame)
        elif alien_type == "Transnetuniano" and action == "ability":
            self._draw_confusion_effect(surface, width, height, frame)
        
        # Aplica flip horizontal se necessário
        if direction == "left":
            surface = pygame.transform.flip(surface, True, False)
        
        self.cache[cache_key] = surface
        return surface
    
    def _draw_body(self, surface, width, height, primary, secondary, accent, outline, action, frame):
        """Desenha o corpo do personagem"""
        # Torso
        torso_width = width // 2
        torso_height = height // 3
        torso_x = (width - torso_width) // 2
        torso_y = height // 4
        
        # Animação de pulo
        if action == "jump":
            torso_y -= 2
        
        # Desenha outline
        pygame.draw.rect(surface, outline, (torso_x - 1, torso_y - 1, torso_width + 2, torso_height + 2), 0)
        
        # Desenha torso principal
        pygame.draw.rect(surface, primary, (torso_x, torso_y, torso_width, torso_height), 0)
        
        # Sombras e highlights
        pygame.draw.rect(surface, secondary, (torso_x + 1, torso_y + 1, torso_width // 2, torso_height // 2), 0)
        pygame.draw.rect(surface, accent, (torso_x + 1, torso_y + torso_height // 2, torso_width - 2, torso_height // 2), 0)
        
        # Cinto/acessório
        belt_y = torso_y + torso_height - 4
        pygame.draw.rect(surface, outline, (torso_x + 2, belt_y, torso_width - 4, 2), 0)
    
    def _draw_head(self, surface, width, height, primary, secondary, accent, outline, action, frame, alien_type):
        """Desenha a cabeça do personagem"""
        head_size = width // 3
        head_x = (width - head_size) // 2
        head_y = 2
        
        # Animação de pulo
        if action == "jump":
            head_y -= 1
        
        # Desenha outline
        pygame.draw.circle(surface, outline, (head_x + head_size // 2, head_y + head_size // 2), head_size // 2 + 1)
        
        # Desenha cabeça
        pygame.draw.circle(surface, primary, (head_x + head_size // 2, head_y + head_size // 2), head_size // 2)
        
        # Olhos
        eye_size = 3
        eye_offset = head_size // 4
        left_eye_x = head_x + head_size // 3
        right_eye_x = head_x + head_size * 2 // 3
        eye_y = head_y + head_size // 3
        
        # Pisca os olhos em frames específicos
        if frame % 10 < 5:  # Pisca a cada 10 frames
            pygame.draw.circle(surface, COLORS["WHITE"], (left_eye_x, eye_y), eye_size)
            pygame.draw.circle(surface, COLORS["WHITE"], (right_eye_x, eye_y), eye_size)
            
            # Pupilas
            pygame.draw.circle(surface, COLORS["BLACK"], (left_eye_x, eye_y), eye_size // 2)
            pygame.draw.circle(surface, COLORS["BLACK"], (right_eye_x, eye_y), eye_size // 2)
        else:
            # Olhos fechados
            pygame.draw.line(surface, COLORS["BLACK"], (left_eye_x - 2, eye_y), (left_eye_x + 2, eye_y), 1)
            pygame.draw.line(surface, COLORS["BLACK"], (right_eye_x - 2, eye_y), (right_eye_x + 2, eye_y), 1)
        
        # Boca
        if action == "ability":
            # Boca aberta para ataque
            mouth_y = head_y + head_size * 2 // 3
            pygame.draw.line(surface, COLORS["BLACK"], 
                           (head_x + head_size // 3, mouth_y), 
                           (head_x + head_size * 2 // 3, mouth_y), 1)
        
        # Chifres para Plutoniano
        if alien_type == "Plutoniano":
            horn_size = 4
            pygame.draw.polygon(surface, accent, [
                (head_x, head_y - 2),
                (head_x + 2, head_y - 6),
                (head_x + 4, head_y - 2)
            ])
            pygame.draw.polygon(surface, accent, [
                (head_x + head_size - 4, head_y - 2),
                (head_x + head_size - 2, head_y - 6),
                (head_x + head_size, head_y - 2)
            ])
        
        # Antenas para Transnetuniano
        if alien_type == "Transnetuniano":
            antenna_height = 6
            pygame.draw.line(surface, accent, 
                           (head_x + head_size // 4, head_y - 2), 
                           (head_x + head_size // 4, head_y - antenna_height), 2)
            pygame.draw.circle(surface, accent, 
                             (head_x + head_size // 4, head_y - antenna_height), 2)
            pygame.draw.line(surface, accent, 
                           (head_x + head_size * 3 // 4, head_y - 2), 
                           (head_x + head_size * 3 // 4, head_y - antenna_height), 2)
            pygame.draw.circle(surface, accent, 
                             (head_x + head_size * 3 // 4, head_y - antenna_height), 2)
    
    def _draw_arms(self, surface, width, height, primary, secondary, accent, outline, action, frame, direction):
        """Desenha os braços do personagem"""
        shoulder_y = height // 4 + 4
        arm_length = height // 4
        
        # Braço esquerdo
        if direction == "right":
            left_arm_x = (width // 2) - 6
            right_arm_x = (width // 2) + 6
        else:
            left_arm_x = (width // 2) + 6
            right_arm_x = (width // 2) - 6
        
        # Animação de movimento
        arm_offset = 0
        if action == "run":
            arm_offset = math.sin(frame * 0.3) * 3
        elif action == "ability":
            arm_offset = -5  # Braços levantados para ataque
        
        # Braço esquerdo
        self._draw_arm(surface, left_arm_x, shoulder_y, arm_length, 
                      primary, secondary, outline, arm_offset, direction == "left")
        
        # Braço direito
        self._draw_arm(surface, right_arm_x, shoulder_y, arm_length,
                      primary, secondary, outline, -arm_offset, direction == "left")
    
    def _draw_arm(self, surface, x, y, length, primary, secondary, outline, offset, flipped):
        """Desenha um braço"""
        # Braço superior
        upper_arm_width = 4
        upper_arm_height = length // 2
        
        if flipped:
            points = [
                (x, y + offset),
                (x - upper_arm_width, y + upper_arm_height + offset)
            ]
        else:
            points = [
                (x, y + offset),
                (x + upper_arm_width, y + upper_arm_height + offset)
            ]
        
        pygame.draw.line(surface, outline, points[0], points[1], 2)
        
        # Preenche
        if flipped:
            fill_points = [
                (x - 1, y + offset + 1),
                (x - upper_arm_width + 1, y + upper_arm_height + offset - 1)
            ]
        else:
            fill_points = [
                (x + 1, y + offset + 1),
                (x + upper_arm_width - 1, y + upper_arm_height + offset - 1)
            ]
        pygame.draw.line(surface, primary, fill_points[0], fill_points[1], 1)
        
        # Antebraço
        forearm_length = length // 2
        if flipped:
            forearm_x = x - upper_arm_width
        else:
            forearm_x = x + upper_arm_width
        forearm_y = y + upper_arm_height + offset
        
        pygame.draw.line(surface, outline, (forearm_x, forearm_y), 
                        (forearm_x, forearm_y + forearm_length), 2)
        pygame.draw.line(surface, primary, (forearm_x, forearm_y + 1), 
                        (forearm_x, forearm_y + forearm_length - 1), 1)
        
        # Mão
        hand_size = 3
        pygame.draw.circle(surface, outline, (forearm_x, forearm_y + forearm_length), hand_size + 1)
        pygame.draw.circle(surface, secondary, (forearm_x, forearm_y + forearm_length), hand_size)
    
    def _draw_legs(self, surface, width, height, primary, secondary, accent, outline, action, frame, direction):
        """Desenha as pernas do personagem"""
        hip_y = height // 4 + height // 3
        leg_length = height // 3
        
        # Perna esquerda
        if direction == "right":
            left_leg_x = width // 3
            right_leg_x = width * 2 // 3
        else:
            left_leg_x = width * 2 // 3
            right_leg_x = width // 3
        
        # Animação de corrida
        leg_offset = 0
        if action == "run":
            leg_offset = math.sin(frame * 0.5) * 4
        elif action == "jump":
            leg_offset = -3
        
        # Perna esquerda
        self._draw_leg(surface, left_leg_x, hip_y, leg_length, 
                      primary, secondary, outline, leg_offset)
        
        # Perna direita
        self._draw_leg(surface, right_leg_x, hip_y, leg_length,
                      primary, secondary, outline, -leg_offset)
    
    def _draw_leg(self, surface, x, y, length, primary, secondary, outline, offset):
        """Desenha uma perna"""
        # Coxa
        thigh_width = 5
        thigh_height = length // 2
        
        pygame.draw.rect(surface, outline, (x - 1, y + offset - 1, thigh_width + 2, thigh_height + 2), 0)
        pygame.draw.rect(surface, primary, (x, y + offset, thigh_width, thigh_height), 0)
        
        # Canela
        shin_x = x + thigh_width // 2 - 1
        shin_y = y + offset + thigh_height
        shin_height = length // 2
        
        pygame.draw.line(surface, outline, (shin_x, shin_y), (shin_x, shin_y + shin_height), 2)
        pygame.draw.line(surface, secondary, (shin_x, shin_y + 1), (shin_x, shin_y + shin_height - 1), 1)
        
        # Pé
        foot_size = 4
        pygame.draw.rect(surface, outline, (shin_x - foot_size // 2, shin_y + shin_height, 
                                          foot_size, foot_size // 2), 0)
        pygame.draw.rect(surface, primary, (shin_x - foot_size // 2 + 1, shin_y + shin_height + 1,
                                          foot_size - 2, foot_size // 2 - 1), 0)
    
    def _draw_ice_effect(self, surface, width, height, frame):
        """Efeito de gelo para Lunario"""
        # Partículas de gelo
        for i in range(3):
            angle = frame * 0.2 + i * 120
            distance = 10 + math.sin(frame * 0.5 + i) * 3
            x = width // 2 + math.cos(math.radians(angle)) * distance
            y = height // 4 + math.sin(math.radians(angle)) * distance
            
            ice_color = (150, 200, 255, 200 - frame * 5)
            if ice_color[3] > 0:
                pygame.draw.circle(surface, ice_color, (int(x), int(y)), 2)
    
    def _draw_poison_effect(self, surface, width, height, frame):
        """Efeito de veneno para Marciano"""
        # Nuvem de gás
        gas_color = (50, 200, 50, 150 + math.sin(frame * 0.3) * 50)
        for i in range(5):
            x = width // 2 + random.randint(-8, 8)
            y = height // 4 + random.randint(-8, 8)
            size = random.randint(2, 4)
            pygame.draw.circle(surface, gas_color, (x, y), size)
    
    def _draw_energy_effect(self, surface, width, height, frame):
        """Efeito de energia para Plutoniano"""
        # Raios de energia
        energy_color = (255, 100, 255, 200 - frame * 3)
        if energy_color[3] > 0:
            for i in range(3):
                angle = frame * 0.3 + i * 120
                start_x = width // 2
                start_y = height // 4
                end_x = start_x + math.cos(math.radians(angle)) * 15
                end_y = start_y + math.sin(math.radians(angle)) * 15
                pygame.draw.line(surface, energy_color, (start_x, start_y), (end_x, end_y), 2)
    
    def _draw_confusion_effect(self, surface, width, height, frame):
        """Efeito de confusão para Transnetuniano"""
        # Efeito de distorção
        if frame % 2 == 0:
            for i in range(4):
                x = width // 2 + random.randint(-10, 10)
                y = height // 4 + random.randint(-10, 10)
                color = (255, 200, 50, 100)
                pygame.draw.circle(surface, color, (x, y), 2)
    
    def generate_object_sprite(self, obj_type, size=(32, 32)):
        """Gera sprite de objeto interativo"""
        cache_key = f"object_{obj_type}_{size}"
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        width, height = size
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        if obj_type == "box":
            # Caixa de madeira
            wood_color = (150, 100, 50)
            wood_highlight = (180, 130, 80)
            wood_shadow = (100, 70, 30)
            
            # Desenha a caixa
            pygame.draw.rect(surface, wood_shadow, (0, 0, width, height), 0)
            pygame.draw.rect(surface, wood_color, (1, 1, width - 2, height - 2), 0)
            
            # Detalhes de madeira
            pygame.draw.line(surface, wood_highlight, (2, 2), (width - 2, 2), 1)
            pygame.draw.line(surface, wood_highlight, (2, 4), (width - 2, 4), 1)
            pygame.draw.line(surface, wood_shadow, (2, height - 4), (width - 2, height - 4), 1)
            pygame.draw.line(surface, wood_shadow, (2, height - 2), (width - 2, height - 2), 1)
            
            # Pregos
            pygame.draw.circle(surface, (80, 80, 80), (4, 4), 1)
            pygame.draw.circle(surface, (80, 80, 80), (width - 4, 4), 1)
            pygame.draw.circle(surface, (80, 80, 80), (4, height - 4), 1)
            pygame.draw.circle(surface, (80, 80, 80), (width - 4, height - 4), 1)
            
        elif obj_type == "barrel":
            # Barril
            barrel_color = (100, 80, 50)
            barrel_highlight = (130, 110, 80)
            barrel_shadow = (70, 50, 20)
            
            # Corpo do barril
            pygame.draw.rect(surface, barrel_shadow, (2, 0, width - 4, height), 0)
            pygame.draw.rect(surface, barrel_color, (4, 2, width - 8, height - 4), 0)
            
            # Faixas do barril
            for i in range(3):
                y = 4 + i * (height // 4)
                pygame.draw.rect(surface, barrel_highlight, (4, y, width - 8, 2), 0)
            
            # Tampa
            pygame.draw.ellipse(surface, barrel_highlight, (2, 0, width - 4, 6), 0)
            
        elif obj_type == "metal_box":
            # Caixa metálica
            metal_color = (180, 180, 180)
            metal_highlight = (220, 220, 220)
            metal_shadow = (100, 100, 100)
            
            # Corpo
            pygame.draw.rect(surface, metal_shadow, (0, 0, width, height), 0)
            pygame.draw.rect(surface, metal_color, (1, 1, width - 2, height - 2), 0)
            
            # Brilho metálico
            pygame.draw.rect(surface, metal_highlight, (2, 2, width // 3, height // 4), 0)
            pygame.draw.rect(surface, metal_highlight, (2, height - height // 4, width // 4, height // 4), 0)
            
            # Rebitas
            for i in range(4):
                for j in range(4):
                    if (i + j) % 2 == 0:
                        x = 4 + i * (width // 5)
                        y = 4 + j * (height // 5)
                        pygame.draw.circle(surface, metal_shadow, (x, y), 1)
        
        self.cache[cache_key] = surface
        return surface
    
    def generate_enemy_sprite(self, enemy_type, size=(32, 48), direction="right", action="idle", frame=0):
        """Gera sprite de inimigo"""
        cache_key = f"enemy_{enemy_type}_{size}_{direction}_{action}_{frame}"
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        width, height = size
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        if enemy_type == "basic":
            # Inimigo básico (vermelho)
            primary = (200, 50, 50)
            secondary = (220, 80, 80)
            outline = (100, 20, 20)
        elif enemy_type == "fast":
            # Inimigo rápido (amarelo)
            primary = (200, 200, 50)
            secondary = (220, 220, 80)
            outline = (100, 100, 20)
        elif enemy_type == "tank":
            # Inimigo tank (cinza)
            primary = (150, 150, 150)
            secondary = (180, 180, 180)
            outline = (80, 80, 80)
        else:
            primary = (200, 50, 50)
            secondary = (220, 80, 80)
            outline = (100, 20, 20)
        
        # Corpo
        body_width = width // 2
        body_height = height // 2
        body_x = (width - body_width) // 2
        body_y = height // 4
        
        pygame.draw.rect(surface, outline, (body_x - 1, body_y - 1, body_width + 2, body_height + 2), 0)
        pygame.draw.rect(surface, primary, (body_x, body_y, body_width, body_height), 0)
        
        # Cabeça
        head_size = width // 3
        head_x = (width - head_size) // 2
        head_y = 2
        
        pygame.draw.circle(surface, outline, (head_x + head_size // 2, head_y + head_size // 2), head_size // 2 + 1)
        pygame.draw.circle(surface, primary, (head_x + head_size // 2, head_y + head_size // 2), head_size // 2)
        
        # Olhos vermelhos (para mostrar que são inimigos)
        eye_size = 2
        eye_offset = head_size // 4
        left_eye_x = head_x + head_size // 3
        right_eye_x = head_x + head_size * 2 // 3
        eye_y = head_y + head_size // 3
        
        pygame.draw.circle(surface, COLORS["RED"], (left_eye_x, eye_y), eye_size)
        pygame.draw.circle(surface, COLORS["RED"], (right_eye_x, eye_y), eye_size)
        
        # Pernas
        leg_width = body_width // 3
        leg_height = height // 3
        
        if direction == "right":
            left_leg_x = body_x
            right_leg_x = body_x + body_width - leg_width
        else:
            left_leg_x = body_x + body_width - leg_width
            right_leg_x = body_x
        
        # Animação de movimento
        leg_offset = 0
        if action == "run":
            leg_offset = math.sin(frame * 0.5) * 3
        
        pygame.draw.rect(surface, outline, (left_leg_x - 1, body_y + body_height - 1, leg_width + 2, leg_height + 2), 0)
        pygame.draw.rect(surface, secondary, (left_leg_x, body_y + body_height, leg_width, leg_height), 0)
        
        pygame.draw.rect(surface, outline, (right_leg_x - 1, body_y + body_height - 1, leg_width + 2, leg_height + 2), 0)
        pygame.draw.rect(surface, secondary, (right_leg_x, body_y + body_height, leg_width, leg_height), 0)
        
        # Braços
        arm_width = 3
        arm_height = height // 4
        
        if direction == "right":
            left_arm_x = body_x - arm_width
            right_arm_x = body_x + body_width
        else:
            left_arm_x = body_x + body_width
            right_arm_x = body_x - arm_width
        
        arm_y = body_y + body_height // 3
        
        pygame.draw.rect(surface, outline, (left_arm_x - 1, arm_y - 1, arm_width + 2, arm_height + 2), 0)
        pygame.draw.rect(surface, secondary, (left_arm_x, arm_y, arm_width, arm_height), 0)
        
        pygame.draw.rect(surface, outline, (right_arm_x - 1, arm_y - 1, arm_width + 2, arm_height + 2), 0)
        pygame.draw.rect(surface, secondary, (right_arm_x, arm_y, arm_width, arm_height), 0)
        
        # Aplica flip horizontal se necessário
        if direction == "left":
            surface = pygame.transform.flip(surface, True, False)
        
        self.cache[cache_key] = surface
        return surface
    
    def generate_tile_sprite(self, tile_type, size=(32, 32)):
        """Gera sprite de tile"""
        cache_key = f"tile_{tile_type}_{size}"
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        width, height = size
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        if tile_type == "ground":
            # Chão (marrom escuro)
            color1 = (80, 60, 40)
            color2 = (100, 80, 50)
            
            # Desenha em camadas
            pygame.draw.rect(surface, color1, (0, 0, width, height), 0)
            pygame.draw.rect(surface, color2, (0, 0, width, height // 2), 0)
            
            # Detalhes
            for i in range(0, width, 4):
                pygame.draw.line(surface, color2, (i, 0), (i + 2, height // 2), 1)
            
        elif tile_type == "platform":
            # Plataforma (marrom claro)
            color1 = (120, 90, 60)
            color2 = (140, 110, 80)
            
            pygame.draw.rect(surface, color1, (0, 0, width, height), 0)
            pygame.draw.rect(surface, color2, (1, 1, width - 2, height - 2), 0)
            
            # Borda
            pygame.draw.rect(surface, (80, 60, 40), (0, 0, width, 2), 0)
            pygame.draw.rect(surface, (80, 60, 40), (0, height - 2, width, 2), 0)
            
        elif tile_type == "wall":
            # Parede (cinza)
            color1 = (100, 100, 100)
            color2 = (120, 120, 120)
            
            pygame.draw.rect(surface, color1, (0, 0, width, height), 0)
            
            # Detalhes de pedra
            for i in range(5):
                x = random.randint(0, width - 4)
                y = random.randint(0, height - 4)
                size = random.randint(2, 4)
                pygame.draw.rect(surface, color2, (x, y, size, size), 0)
            
        elif tile_type == "spike":
            # Espinhos (perigosos)
            spike_color = (150, 50, 50)
            base_color = (80, 80, 80)
            
            # Base
            pygame.draw.rect(surface, base_color, (0, height - 4, width, 4), 0)
            
            # Espinhos
            for i in range(0, width, 8):
                points = [
                    (i + 4, height - 4),
                    (i, 0),
                    (i + 8, 0)
                ]
                pygame.draw.polygon(surface, spike_color, points)
                pygame.draw.polygon(surface, (100, 20, 20), points, 1)
        
        self.cache[cache_key] = surface
        return surface
    
    def generate_ui_element(self, element_type, size, text=None, color=None):
        """Gera elemento de UI"""
        cache_key = f"ui_{element_type}_{size}_{text}_{color}"
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        width, height = size
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        if element_type == "button":
            # Botão
            bg_color = color or COLORS["NEON_BLUE"]
            hover_color = self._lighten_color(bg_color, 30)
            outline_color = self._darken_color(bg_color, 50)
            
            # Fundo
            pygame.draw.rect(surface, outline_color, (0, 0, width, height), 0, 4)
            pygame.draw.rect(surface, bg_color, (2, 2, width - 4, height - 4), 0, 2)
            
            # Texto
            if text:
                font = pygame.font.Font(None, height // 2)
                text_surface = font.render(text, True, COLORS["WHITE"])
                text_rect = text_surface.get_rect(center=(width // 2, height // 2))
                surface.blit(text_surface, text_rect)
        
        elif element_type == "health_bar":
            # Barra de vida
            bg_color = (50, 50, 50, 200)
            fill_color = color or COLORS["HEALTH_BAR"]
            
            pygame.draw.rect(surface, bg_color, (0, 0, width, height), 0)
            pygame.draw.rect(surface, fill_color, (2, 2, width - 4, height - 4), 0)
        
        elif element_type == "mana_bar":
            # Barra de mana
            bg_color = (50, 50, 50, 200)
            fill_color = color or COLORS["MANA_BAR"]
            
            pygame.draw.rect(surface, bg_color, (0, 0, width, height), 0)
            pygame.draw.rect(surface, fill_color, (2, 2, width - 4, height - 4), 0)
        
        elif element_type == "portrait":
            # Retrato do personagem
            if color:
                pygame.draw.rect(surface, color, (0, 0, width, height), 0)
                pygame.draw.rect(surface, self._darken_color(color, 30), (0, 0, width, height), 2)
        
        self.cache[cache_key] = surface
        return surface
    
    def _lighten_color(self, color, amount):
        """Clareia uma cor"""
        r, g, b = color[:3]
        a = color[3] if len(color) == 4 else 255
        r = min(255, r + amount)
        g = min(255, g + amount)
        b = min(255, b + amount)
        return (r, g, b, a) if len(color) == 4 else (r, g, b)
    
    def _darken_color(self, color, amount):
        """Escurece uma cor"""
        r, g, b = color[:3]
        a = color[3] if len(color) == 4 else 255
        r = max(0, r - amount)
        g = max(0, g - amount)
        b = max(0, b - amount)
        return (r, g, b, a) if len(color) == 4 else (r, g, b)
    
    def clear_cache(self):
        """Limpa o cache de sprites"""
        self.cache.clear()

# Instância global do gerador de sprites
sprite_generator = SpriteGenerator()
