"""
Funções utilitárias para o jogo
"""

import pygame
import math
import random
from config import *

def normalize_vector(x, y):
    """Normaliza um vetor"""
    length = math.sqrt(x**2 + y**2)
    if length == 0:
        return 0, 0
    return x / length, y / length

def distance(p1, p2):
    """Calcula a distância entre dois pontos"""
    return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

def distance_squared(p1, p2):
    """Calcula a distância quadrada entre dois pontos (mais rápido)"""
    return (p2[0] - p1[0])**2 + (p2[1] - p1[1])**2

def lerp(a, b, t):
    """Interpolação linear"""
    return a + (b - a) * t

def clamp(value, min_val, max_val):
    """Limita um valor entre min e max"""
    return max(min_val, min(max_val, value))

def sign(x):
    """Retorna o sinal de um número"""
    if x > 0:
        return 1
    elif x < 0:
        return -1
    return 0

def point_in_rect(point, rect):
    """Verifica se um ponto está dentro de um retângulo"""
    return (rect[0] <= point[0] <= rect[0] + rect[2] and
            rect[1] <= point[1] <= rect[1] + rect[3])

def rects_overlap(rect1, rect2):
    """Verifica se dois retângulos se sobrepõem"""
    return (rect1[0] < rect2[0] + rect2[2] and
            rect1[0] + rect1[2] > rect2[0] and
            rect1[1] < rect2[1] + rect2[3] and
            rect1[1] + rect1[3] > rect2[1])

def get_rect_center(rect):
    """Retorna o centro de um retângulo"""
    return (rect[0] + rect[2] // 2, rect[1] + rect[3] // 2)

def rotate_point(point, angle, origin=(0, 0)):
    """Rotaciona um ponto em torno de uma origem"""
    x, y = point
    ox, oy = origin
    
    # Translada para a origem
    x -= ox
    y -= oy
    
    # Aplica rotação
    cos_a = math.cos(math.radians(angle))
    sin_a = math.sin(math.radians(angle))
    new_x = x * cos_a - y * sin_a
    new_y = x * sin_a + y * cos_a
    
    # Translada de volta
    return (new_x + ox, new_y + oy)

def draw_text(surface, text, position, font_size=24, color=COLORS["WHITE"], 
               font_name=None, antialias=True):
    """Desenha texto na superfície"""
    if font_name:
        font = pygame.font.Font(font_name, font_size)
    else:
        font = pygame.font.Font(None, font_size)
    
    text_surface = font.render(text, antialias, color)
    text_rect = text_surface.get_rect()
    text_rect.topleft = position
    surface.blit(text_surface, text_rect)
    return text_rect

def draw_outline_text(surface, text, position, font_size=24, color=COLORS["WHITE"],
                      outline_color=COLORS["BLACK"], outline_width=2, font_name=None):
    """Desenha texto com contorno"""
    if font_name:
        font = pygame.font.Font(font_name, font_size)
    else:
        font = pygame.font.Font(None, font_size)
    
    # Desenha contorno
    for dx in range(-outline_width, outline_width + 1):
        for dy in range(-outline_width, outline_width + 1):
            if dx == 0 and dy == 0:
                continue
            offset_pos = (position[0] + dx, position[1] + dy)
            text_surface = font.render(text, True, outline_color)
            surface.blit(text_surface, offset_pos)
    
    # Desenha texto principal
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, position)
    return text_surface.get_rect(topleft=position)

def create_surface(size, color=(0, 0, 0, 0)):
    """Cria uma superfície com cor opcional"""
    surface = pygame.Surface(size, pygame.SRCALPHA if len(color) == 4 else 0)
    if len(color) >= 3:
        surface.fill(color[:3])
        if len(color) == 4:
            surface.set_alpha(color[3])
    return surface

def blend_colors(color1, color2, ratio=0.5):
    """Mistura duas cores"""
    r1, g1, b1 = color1[:3]
    r2, g2, b2 = color2[:3]
    
    r = int(r1 * (1 - ratio) + r2 * ratio)
    g = int(g1 * (1 - ratio) + g2 * ratio)
    b = int(b1 * (1 - ratio) + b2 * ratio)
    
    if len(color1) == 4 and len(color2) == 4:
        a = int(color1[3] * (1 - ratio) + color2[3] * ratio)
        return (r, g, b, a)
    return (r, g, b)

def add_color(color1, color2):
    """Adiciona duas cores (para efeitos de luz)"""
    r1, g1, b1 = color1[:3]
    r2, g2, b2 = color2[:3]
    
    r = min(255, r1 + r2)
    g = min(255, g1 + g2)
    b = min(255, b1 + b2)
    
    if len(color1) == 4 and len(color2) == 4:
        a = min(255, color1[3] + color2[3])
        return (r, g, b, a)
    return (r, g, b)

def random_color(variation=50):
    """Gera uma cor aleatória com variação"""
    base = random.randint(50, 200)
    r = clamp(base + random.randint(-variation, variation), 0, 255)
    g = clamp(base + random.randint(-variation, variation), 0, 255)
    b = clamp(base + random.randint(-variation, variation), 0, 255)
    return (r, g, b)

def ease_in_out_quad(t):
    """Função de easing quadrática"""
    t *= 2
    if t < 1:
        return 0.5 * t * t
    t -= 1
    return -0.5 * (t * (t - 2) - 1)

def ease_out_elastic(t):
    """Função de easing elástica"""
    if t == 0:
        return 0
    if t == 1:
        return 1
    p = 0.3
    s = p / 4
    return 1 - math.pow(2, -10 * t) * math.sin((t - s) * (2 * math.pi) / p)

def timer_format(seconds):
    """Formata segundos em MM:SS"""
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{minutes:02d}:{secs:02d}"

class Timer:
    """Classe para gerenciar timers"""
    
    def __init__(self, duration, on_complete=None, loop=False):
        self.duration = duration
        self.elapsed = 0
        self.active = False
        self.on_complete = on_complete
        self.loop = loop
    
    def start(self):
        self.elapsed = 0
        self.active = True
    
    def stop(self):
        self.active = False
    
    def reset(self):
        self.elapsed = 0
    
    def update(self, dt):
        if not self.active:
            return False
        
        self.elapsed += dt
        
        if self.elapsed >= self.duration:
            if self.on_complete:
                self.on_complete()
            if self.loop:
                self.reset()
            else:
                self.active = False
            return True
        return False
    
    def get_progress(self):
        if self.duration == 0:
            return 1.0
        return min(1.0, self.elapsed / self.duration)
    
    def get_remaining(self):
        return max(0, self.duration - self.elapsed)
    
    def is_active(self):
        return self.active

class Cooldown:
    """Classe para gerenciar cooldowns de habilidades"""
    
    def __init__(self, cooldown_time):
        self.cooldown_time = cooldown_time
        self.remaining = 0
    
    def start(self):
        self.remaining = self.cooldown_time
    
    def update(self, dt):
        if self.remaining > 0:
            self.remaining -= dt
    
    def is_ready(self):
        return self.remaining <= 0
    
    def get_progress(self):
        if self.cooldown_time == 0:
            return 1.0
        return min(1.0, 1 - (self.remaining / self.cooldown_time))
    
    def get_remaining(self):
        return self.remaining
