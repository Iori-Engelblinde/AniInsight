"""
Sistema de partículas para efeitos visuais
"""

import pygame
import random
import math
from config import COLORS

class Particle:
    """Classe base para partículas"""
    
    def __init__(self, x, y, particle_type="spark", color=None, size=2, 
                 velocity=(0, 0), lifetime=1.0, gravity=0.1, fade=True):
        self.x = x
        self.y = y
        self.type = particle_type
        self.color = color or self._get_default_color()
        self.original_color = self.color
        self.size = size
        self.velocity = list(velocity)
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.gravity = gravity
        self.fade = fade
        self.age = 0
        self.active = True
        self.rotation = 0
        self.rotation_speed = 0
        self.scale = 1.0
        self.scale_speed = 0
    
    def _get_default_color(self):
        """Retorna a cor padrão baseada no tipo"""
        colors = {
            "spark": COLORS["YELLOW"],
            "ice": COLORS["CYAN"],
            "fire": COLORS["ORANGE"],
            "poison": COLORS["GREEN"],
            "energy": COLORS["PURPLE"],
            "dust": COLORS["WHITE"],
            "blood": COLORS["RED"],
            "magic": COLORS["NEON_BLUE"],
            "confusion": COLORS["PINK"]
        }
        return colors.get(self.type, COLORS["WHITE"])
    
    def update(self, dt):
        """Atualiza a partícula"""
        if not self.active:
            return False
        
        self.age += dt
        
        if self.age >= self.lifetime:
            self.active = False
            return False
        
        # Atualiza posição
        self.x += self.velocity[0] * dt * 60
        self.y += self.velocity[1] * dt * 60
        
        # Aplica gravidade
        self.velocity[1] += self.gravity * dt * 60
        
        # Atualiza rotação
        self.rotation += self.rotation_speed * dt * 60
        
        # Atualiza escala
        self.scale += self.scale_speed * dt * 60
        
        # Atualiza cor (fade)
        if self.fade and len(self.color) == 4:
            alpha = int(self.color[3] * (1 - self.age / self.lifetime))
            self.color = (self.color[0], self.color[1], self.color[2], alpha)
        
        return True
    
    def draw(self, surface, camera_offset=(0, 0)):
        """Desenha a partícula"""
        if not self.active:
            return
        
        screen_x = self.x - camera_offset[0]
        screen_y = self.y - camera_offset[1]
        
        if self.type == "spark":
            # Faíscas (estrelas)
            points = []
            outer_radius = int(self.size * self.scale)
            inner_radius = int(outer_radius * 0.4)
            
            for i in range(4):
                angle = math.radians(self.rotation + i * 90)
                outer_x = math.cos(angle) * outer_radius
                outer_y = math.sin(angle) * outer_radius
                inner_x = math.cos(angle + math.radians(45)) * inner_radius
                inner_y = math.sin(angle + math.radians(45)) * inner_radius
                
                points.extend([
                    (screen_x + outer_x, screen_y + outer_y),
                    (screen_x + inner_x, screen_y + inner_y)
                ])
            
            if len(points) >= 4:
                pygame.draw.polygon(surface, self.color, points)
        
        elif self.type == "circle":
            # Partícula circular
            radius = int(self.size * self.scale)
            pygame.draw.circle(surface, self.color, (int(screen_x), int(screen_y)), radius)
        
        elif self.type == "square":
            # Partícula quadrada
            size = int(self.size * self.scale)
            rect = pygame.Rect(int(screen_x - size/2), int(screen_y - size/2), size, size)
            pygame.draw.rect(surface, self.color, rect)
        
        elif self.type == "line":
            # Partícula em forma de linha
            length = int(self.size * self.scale * 2)
            angle = math.radians(self.rotation)
            end_x = screen_x + math.cos(angle) * length
            end_y = screen_y + math.sin(angle) * length
            pygame.draw.line(surface, self.color, (int(screen_x), int(screen_y)), 
                           (int(end_x), int(end_y)), max(1, int(self.size * self.scale / 2)))
        
        else:
            # Default: círculo
            radius = int(self.size * self.scale)
            pygame.draw.circle(surface, self.color, (int(screen_x), int(screen_y)), radius)

class ParticleSystem:
    """Sistema de gerenciamento de partículas"""
    
    def __init__(self, max_particles=500):
        self.particles = []
        self.max_particles = max_particles
        self.particle_pool = []
    
    def add_particle(self, particle):
        """Adiciona uma partícula ao sistema"""
        if len(self.particles) >= self.max_particles:
            # Recicla uma partícula inativa
            for i, p in enumerate(self.particles):
                if not p.active:
                    self.particles[i] = particle
                    return
            # Se não encontrar nenhuma inativa, remove a mais antiga
            if self.particles:
                self.particles.pop(0)
        
        self.particles.append(particle)
    
    def emit_spark(self, x, y, count=10, color=None, spread=360, speed=2.0, lifetime=0.5):
        """Emite faíscas"""
        for i in range(count):
            angle = random.uniform(0, spread) + (360 - spread) / 2
            velocity = (
                math.cos(math.radians(angle)) * speed * random.uniform(0.5, 1.5),
                math.sin(math.radians(angle)) * speed * random.uniform(0.5, 1.5)
            )
            
            particle = Particle(
                x, y,
                particle_type="spark",
                color=color,
                size=random.randint(2, 4),
                velocity=velocity,
                lifetime=lifetime,
                gravity=0.2,
                fade=True
            )
            particle.rotation = random.uniform(0, 360)
            particle.rotation_speed = random.uniform(-10, 10)
            
            self.add_particle(particle)
    
    def emit_ice_particles(self, x, y, count=15, direction=(0, -1), speed=1.5, lifetime=1.0):
        """Emite partículas de gelo"""
        for i in range(count):
            angle = math.degrees(math.atan2(direction[1], direction[0])) + random.uniform(-30, 30)
            velocity = (
                math.cos(math.radians(angle)) * speed * random.uniform(0.7, 1.3),
                math.sin(math.radians(angle)) * speed * random.uniform(0.7, 1.3)
            )
            
            particle = Particle(
                x, y,
                particle_type="circle",
                color=(150, 200, 255, 200),
                size=random.randint(2, 5),
                velocity=velocity,
                lifetime=lifetime,
                gravity=0.1,
                fade=True
            )
            
            self.add_particle(particle)
    
    def emit_poison_gas(self, x, y, count=20, radius=30, lifetime=3.0):
        """Emite nuvem de gás venenoso"""
        for i in range(count):
            angle = random.uniform(0, 360)
            distance = random.uniform(0, radius)
            
            particle = Particle(
                x + math.cos(math.radians(angle)) * distance,
                y + math.sin(math.radians(angle)) * distance,
                particle_type="circle",
                color=(50, 200, 50, 150),
                size=random.randint(3, 8),
                velocity=(0, 0),
                lifetime=lifetime,
                gravity=0,
                fade=True
            )
            particle.rotation_speed = random.uniform(-5, 5)
            particle.scale_speed = random.uniform(-0.01, 0.01)
            
            self.add_particle(particle)
    
    def emit_energy_ray(self, start_pos, end_pos, count=20, color=None, lifetime=0.3):
        """Emite raio de energia"""
        dx = end_pos[0] - start_pos[0]
        dy = end_pos[1] - start_pos[1]
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance == 0:
            return
        
        for i in range(count):
            # Posiciona partículas ao longo do raio
            t = random.uniform(0, 1)
            x = start_pos[0] + dx * t
            y = start_pos[1] + dy * t
            
            # Velocidade na direção do raio
            speed = random.uniform(5, 10)
            velocity = (
                (dx / distance) * speed * random.uniform(0.8, 1.2),
                (dy / distance) * speed * random.uniform(0.8, 1.2)
            )
            
            particle = Particle(
                x, y,
                particle_type="line",
                color=color or COLORS["PURPLE"],
                size=random.randint(2, 4),
                velocity=velocity,
                lifetime=lifetime,
                gravity=0,
                fade=True
            )
            particle.rotation = math.degrees(math.atan2(dy, dx)) + random.uniform(-10, 10)
            
            self.add_particle(particle)
    
    def emit_confusion_effect(self, x, y, count=15, radius=40, lifetime=2.0):
        """Emite efeito de confusão"""
        for i in range(count):
            angle = random.uniform(0, 360)
            distance = random.uniform(0, radius)
            
            particle = Particle(
                x + math.cos(math.radians(angle)) * distance,
                y + math.sin(math.radians(angle)) * distance,
                particle_type="circle",
                color=(255, 200, 50, 180),
                size=random.randint(2, 6),
                velocity=(
                    math.cos(math.radians(angle)) * random.uniform(-1, 1),
                    math.sin(math.radians(angle)) * random.uniform(-1, 1)
                ),
                lifetime=lifetime,
                gravity=0,
                fade=True
            )
            particle.rotation_speed = random.uniform(-10, 10)
            
            self.add_particle(particle)
    
    def emit_telekinesis_effect(self, start_pos, end_pos, count=10, color=None, lifetime=0.5):
        """Emite efeito de telecinesia"""
        dx = end_pos[0] - start_pos[0]
        dy = end_pos[1] - start_pos[1]
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance == 0:
            return
        
        for i in range(count):
            t = random.uniform(0, 1)
            x = start_pos[0] + dx * t
            y = start_pos[1] + dy * t
            
            particle = Particle(
                x, y,
                particle_type="spark",
                color=color or COLORS["NEON_PURPLE"],
                size=random.randint(2, 4),
                velocity=(
                    (dx / distance) * random.uniform(-2, 2),
                    (dy / distance) * random.uniform(-2, 2)
                ),
                lifetime=lifetime,
                gravity=0,
                fade=True
            )
            
            self.add_particle(particle)
    
    def emit_damage_numbers(self, x, y, damage, color=COLORS["RED"], lifetime=1.0):
        """Emite números de dano"""
        # Converte dano para string
        damage_str = str(int(damage))
        
        # Cria uma partícula para cada dígito
        for i, char in enumerate(damage_str):
            particle = TextParticle(
                x + i * 8,
                y - i * 4,
                char,
                color=color,
                lifetime=lifetime
            )
            particle.velocity = (random.uniform(-1, 1), random.uniform(-3, -1))
            self.add_particle(particle)
    
    def update(self, dt):
        """Atualiza todas as partículas"""
        for particle in self.particles[:]:
            if not particle.update(dt):
                # Remove partículas inativas
                self.particles.remove(particle)
    
    def draw(self, surface, camera_offset=(0, 0)):
        """Desenha todas as partículas"""
        for particle in self.particles:
            particle.draw(surface, camera_offset)
    
    def clear(self):
        """Limpa todas as partículas"""
        self.particles.clear()

class TextParticle(Particle):
    """Partícula que exibe texto"""
    
    def __init__(self, x, y, text, color=COLORS["WHITE"], size=16, 
                 lifetime=1.0, velocity=(0, 0), gravity=0.1):
        super().__init__(x, y, "text", color, size, velocity, lifetime, gravity)
        self.text = text
        self.font = pygame.font.Font(None, size)
    
    def draw(self, surface, camera_offset=(0, 0)):
        """Desenha o texto"""
        if not self.active:
            return
        
        screen_x = self.x - camera_offset[0]
        screen_y = self.y - camera_offset[1]
        
        # Calcula alpha
        alpha = int(255 * (1 - self.age / self.lifetime))
        if alpha <= 0:
            return
        
        # Cria uma superfície com alpha
        text_surface = self.font.render(self.text, True, self.color)
        text_surface.set_alpha(alpha)
        
        text_rect = text_surface.get_rect(center=(int(screen_x), int(screen_y)))
        surface.blit(text_surface, text_rect)
