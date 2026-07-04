"""
Estado principal do jogo
"""

import pygame
import sys
import json
import os
from config import *
from game.states.base_state import BaseState
from game.entities.player import Player
from game.entities.alien import create_aliens
from game.entities.interactive_object import Box, Barrel, MetalBox
from game.entities.enemy import BasicEnemy, FastEnemy, TankEnemy
from game.entities.projectile import IceProjectile, EnergyRay, PoisonCloud
from game.utils.camera import Camera
from game.utils.particle_system import ParticleSystem
from game.utils.helpers import *

class GameState(BaseState):
    """Estado principal do jogo"""
    
    def __init__(self, game):
        super().__init__(game)
        
        # Jogador
        self.player = None
        
        # Aliens
        self.aliens = []
        
        # Entidades
        self.entities = []
        self.interactive_objects = []
        self.enemies = []
        self.projectiles = []
        
        # Câmera
        self.camera = Camera(SCREEN_WIDTH, SCREEN_HEIGHT)
        
        # Sistema de partículas global
        self.particle_system = ParticleSystem(max_particles=1000)
        
        # Level
        self.level_width = 2000
        self.level_height = 1000
        self.ground_level = 600
        
        # Plataformas
        self.platforms = []
        
        # Estado do jogo
        self.paused = False
        self.game_over = False
        self.victory = False
        
        # UI
        self.show_debug = DEBUG_MODE
        
        # Inicialização
        self.initialize_game()
    
    def initialize_game(self):
        """Inicializa o jogo"""
        # Cria jogador
        self.player = Player(100, 500)
        self.player.tag = "player"
        
        # Adiciona aliens
        self.aliens = create_aliens()
        for alien in self.aliens:
            self.player.add_alien(alien)
        
        # Define o primeiro alien
        self.player.switch_alien()
        
        # Configura câmera
        self.camera.set_target(self.player)
        self.camera.set_offset(0, -50)
        
        # Cria level
        self.create_level()
        
        # Adiciona entidades
        self.entities = [self.player] + self.interactive_objects + self.enemies
    
    def create_level(self):
        """Cria o level"""
        # Chão principal
        ground = pygame.Rect(0, self.ground_level, self.level_width, 50)
        self.platforms.append(ground)
        
        # Plataformas
        platform_positions = [
            (200, 450, 100, 20),
            (400, 400, 100, 20),
            (600, 350, 100, 20),
            (800, 400, 100, 20),
            (1000, 450, 100, 20),
            (1200, 400, 100, 20),
            (1400, 350, 100, 20),
            (1600, 400, 100, 20),
        ]
        
        for x, y, w, h in platform_positions:
            platform = pygame.Rect(x, y, w, h)
            self.platforms.append(platform)
        
        # Objetos interativos
        object_positions = [
            (250, 420, "box"),
            (450, 370, "barrel"),
            (650, 320, "metal_box"),
            (850, 370, "box"),
            (1050, 420, "barrel"),
            (1250, 370, "metal_box"),
            (1450, 320, "box"),
        ]
        
        for x, y, obj_type in object_positions:
            if obj_type == "box":
                obj = Box(x, y)
            elif obj_type == "barrel":
                obj = Barrel(x, y)
            elif obj_type == "metal_box":
                obj = MetalBox(x, y)
            
            self.interactive_objects.append(obj)
            self.entities.append(obj)
        
        # Inimigos
        enemy_positions = [
            (300, self.ground_level - 50, "basic"),
            (500, self.ground_level - 50, "fast"),
            (700, self.ground_level - 50, "basic"),
            (900, self.ground_level - 50, "tank"),
            (1100, self.ground_level - 50, "fast"),
            (1300, self.ground_level - 50, "basic"),
            (1500, self.ground_level - 50, "tank"),
        ]
        
        for x, y, enemy_type in enemy_positions:
            if enemy_type == "basic":
                enemy = BasicEnemy(x, y)
            elif enemy_type == "fast":
                enemy = FastEnemy(x, y)
            elif enemy_type == "tank":
                enemy = TankEnemy(x, y)
            
            enemy.set_target(self.player)
            self.enemies.append(enemy)
            self.entities.append(enemy)
    
    def enter(self):
        """Chamado quando o estado é ativado"""
        super().enter()
        self.paused = False
        self.game_over = False
        self.victory = False
    
    def exit(self):
        """Chamado quando o estado é desativado"""
        super().exit()
    
    def update(self, dt):
        """Atualiza o jogo"""
        if self.paused or self.game_over or self.victory:
            return
        
        # Atualiza câmera
        self.camera.update(dt)
        self.camera.clamp_to_level(self.level_width, self.level_height)
        
        # Atualiza jogador
        self.player.update(dt)
        
        # Atualiza aliens
        for alien in self.aliens:
            alien.update(dt, self.player)
        
        # Atualiza entidades
        for entity in self.entities[:]:
            if entity != self.player:  # Player já foi atualizado
                entity.update(dt)
        
        # Atualiza projéteis
        for projectile in self.projectiles[:]:
            projectile.update(dt)
            
            # Verifica colisões
            self.check_projectile_collisions(projectile)
            
            # Remove projéteis inativos
            if not projectile.active:
                self.projectiles.remove(projectile)
        
        # Atualiza sistema de partículas
        self.particle_system.update(dt)
        
        # Telecinesia
        self.handle_telekinesis()
        
        # Colisões
        self.handle_collisions()
        
        # Verifica game over
        if self.player.health <= 0:
            self.game_over = True
        
        # Verifica vitória (todos os inimigos mortos)
        if all(not enemy.active for enemy in self.enemies):
            self.victory = True
    
    def handle_telekinesis(self):
        """Lida com a telecinesia"""
        if not self.player.telekinesis_active:
            return
        
        # Procura por objetos no range
        closest_obj = None
        closest_dist = float('inf')
        
        for obj in self.interactive_objects:
            if not obj.active or not obj.can_be_pulled():
                continue
            
            dist = self.player.distance_to(obj)
            if dist <= self.player.telekinesis_range and dist < closest_dist:
                closest_obj = obj
                closest_dist = dist
        
        # Define alvo
        if closest_obj:
            self.player.set_telekinesis_target(closest_obj)
            closest_obj.set_held(self.player, True)
            
            # Puxa o objeto
            self.player.pull_object(closest_obj, 1/60)
        else:
            self.player.clear_telekinesis_target()
    
    def handle_collisions(self):
        """Lida com colisões"""
        # Colisão do jogador com plataformas
        self.handle_platform_collisions(self.player)
        
        # Colisão de objetos com plataformas
        for obj in self.interactive_objects:
            self.handle_platform_collisions(obj)
        
        # Colisão de inimigos com plataformas
        for enemy in self.enemies:
            self.handle_platform_collisions(enemy)
        
        # Colisão do jogador com objetos
        for obj in self.interactive_objects:
            if self.player.collides_with(obj) and obj.active:
                # Empurra o jogador
                self.resolve_entity_collision(self.player, obj)
        
        # Colisão do jogador com inimigos
        for enemy in self.enemies:
            if enemy.active and self.player.collides_with(enemy):
                # Jogador recebe dano
                if not self.player.invincible:
                    self.player.take_damage(enemy.damage, enemy)
                    
                    # Empurra o jogador para trás
                    direction = 1 if self.player.x < enemy.x else -1
                    self.player.velocity[0] = direction * 5
                    self.player.velocity[1] = -3
        
        # Colisão de objetos com inimigos
        for obj in self.interactive_objects:
            for enemy in self.enemies:
                if obj.active and enemy.active and obj.collides_with(enemy):
                    # Causa dano ao inimigo
                    enemy.take_damage(20, obj)
                    
                    # Empurra o inimigo
                    direction = 1 if obj.x < enemy.x else -1
                    enemy.velocity[0] += direction * 5
                    enemy.velocity[1] = -3
    
    def handle_platform_collisions(self, entity):
        """Lida com colisões com plataformas"""
        entity.on_ground = False
        
        for platform in self.platforms:
            # Verifica colisão
            if entity.collision_rect.colliderect(platform):
                # Colisão vertical
                if entity.velocity[1] > 0:  # Caindo
                    # Aterra na plataforma
                    entity.y = platform.y - entity.height // 2
                    entity.velocity[1] = 0
                    entity.on_ground = True
                elif entity.velocity[1] < 0:  # Subindo
                    # Bate na parte de baixo da plataforma
                    entity.y = platform.y + platform.height + entity.height // 2
                    entity.velocity[1] = 0
                
                # Colisão horizontal
                if entity.velocity[0] > 0:  # Movendo para a direita
                    entity.x = platform.x - entity.width // 2
                    entity.velocity[0] = 0
                elif entity.velocity[0] < 0:  # Movendo para a esquerda
                    entity.x = platform.x + platform.width + entity.width // 2
                    entity.velocity[0] = 0
    
    def resolve_entity_collision(self, entity1, entity2):
        """Resolve colisão entre duas entidades"""
        # Calcula sobreposição
        overlap_x = min(entity1.collision_rect.right, entity2.collision_rect.right) - \
                    max(entity1.collision_rect.left, entity2.collision_rect.left)
        overlap_y = min(entity1.collision_rect.bottom, entity2.collision_rect.bottom) - \
                    max(entity1.collision_rect.top, entity2.collision_rect.top)
        
        # Resolve na direção com menor sobreposição
        if overlap_x < overlap_y:
            # Resolve horizontalmente
            if entity1.x < entity2.x:
                entity1.x -= overlap_x / 2
                entity2.x += overlap_x / 2
            else:
                entity1.x += overlap_x / 2
                entity2.x -= overlap_x / 2
        else:
            # Resolve verticalmente
            if entity1.y < entity2.y:
                entity1.y -= overlap_y / 2
                entity2.y += overlap_y / 2
            else:
                entity1.y += overlap_y / 2
                entity2.y -= overlap_y / 2
    
    def check_projectile_collisions(self, projectile):
        """Verifica colisões do projétil"""
        if not projectile.active:
            return
        
        # Colisão com plataformas
        for platform in self.platforms:
            if projectile.collision_rect.colliderect(platform):
                projectile.on_collision(None)
                return
        
        # Colisão com entidades
        for entity in self.entities:
            if entity != projectile.owner and entity.active and projectile.collides_with(entity):
                projectile.on_collision(entity)
                return
    
    def draw(self, surface):
        """Desenha o jogo"""
        # Limpa a tela
        surface.fill(COLORS["BACKGROUND"])
        
        # Desenha level
        self.draw_level(surface)
        
        # Desenha entidades
        for entity in self.entities:
            if entity.active and entity.visible:
                entity.draw(surface, self.camera)
        
        # Desenha projéteis
        for projectile in self.projectiles:
            if projectile.active:
                projectile.draw(surface, self.camera)
        
        # Desenha partículas dos aliens
        for alien in self.aliens:
            alien.draw_particles(surface, self.camera)
        
        # Desenha sistema de partículas global
        self.particle_system.draw(surface, (self.camera.x, self.camera.y))
        
        # Desenha UI do jogador
        self.player.draw_ui(surface)
        
        # Desenha mensagens
        self.draw_messages(surface)
        
        # Debug
        if self.show_debug:
            self.draw_debug(surface)
        
        # Pause
        if self.paused:
            self.draw_pause_menu(surface)
        
        # Game Over
        if self.game_over:
            self.draw_game_over(surface)
        
        # Vitória
        if self.victory:
            self.draw_victory(surface)
    
    def draw_level(self, surface):
        """Desenha o level"""
        # Desenha plataformas
        for platform in self.platforms:
            screen_rect = platform.copy()
            screen_rect.x -= self.camera.x
            screen_rect.y -= self.camera.y
            
            # Cor da plataforma
            color = (100, 80, 50)
            pygame.draw.rect(surface, color, screen_rect, 0)
            pygame.draw.rect(surface, (80, 60, 40), screen_rect, 1)
    
    def draw_messages(self, surface):
        """Desenha mensagens na tela"""
        # Mensagem de telecinesia
        if self.player.telekinesis_active:
            font = pygame.font.Font(None, 24)
            text = font.render("Telecinesia ATIVA - Aponte para um objeto", True, COLORS["NEON_PURPLE"])
            surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, 120))
    
    def draw_pause_menu(self, surface):
        """Desenha o menu de pause"""
        # Overlay escuro
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        surface.blit(overlay, (0, 0))
        
        # Texto de pause
        font = pygame.font.Font(None, 72)
        text = font.render("PAUSE", True, COLORS["WHITE"])
        surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 - 50))
        
        # Instruções
        font = pygame.font.Font(None, 36)
        text = font.render("Pressione ESC para continuar", True, COLORS["WHITE"])
        surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 + 20))
        
        text = font.render("Pressione Q para desistir", True, COLORS["WHITE"])
        surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 + 60))
    
    def draw_game_over(self, surface):
        """Desenha a tela de game over"""
        # Overlay escuro
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        surface.blit(overlay, (0, 0))
        
        # Texto de game over
        font = pygame.font.Font(None, 72)
        text = font.render("GAME OVER", True, COLORS["RED"])
        surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 - 50))
        
        # Instruções
        font = pygame.font.Font(None, 36)
        text = font.render("Pressione R para reiniciar", True, COLORS["WHITE"])
        surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 + 20))
        
        text = font.render("Pressione ESC para o menu", True, COLORS["WHITE"])
        surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 + 60))
    
    def draw_victory(self, surface):
        """Desenha a tela de vitória"""
        # Overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        surface.blit(overlay, (0, 0))
        
        # Texto de vitória
        font = pygame.font.Font(None, 72)
        text = font.render("VITÓRIA!", True, COLORS["NEON_GREEN"])
        surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 - 50))
        
        # Instruções
        font = pygame.font.Font(None, 36)
        text = font.render("Pressione R para reiniciar", True, COLORS["WHITE"])
        surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 + 20))
        
        text = font.render("Pressione ESC para o menu", True, COLORS["WHITE"])
        surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 + 60))
    
    def draw_debug(self, surface):
        """Desenha informações de debug"""
        font = pygame.font.Font(None, 16)
        
        # FPS
        fps = self.game.clock.get_fps()
        text = font.render(f"FPS: {fps:.1f}", True, COLORS["WHITE"])
        surface.blit(text, (10, 10))
        
        # Posição do jogador
        text = font.render(f"Pos: ({self.player.x:.1f}, {self.player.y:.1f})", True, COLORS["WHITE"])
        surface.blit(text, (10, 30))
        
        # Velocidade do jogador
        text = font.render(f"Vel: ({self.player.velocity[0]:.1f}, {self.player.velocity[1]:.1f})", True, COLORS["WHITE"])
        surface.blit(text, (10, 50))
        
        # Estado
        text = font.render(f"State: {self.player.current_animation}", True, COLORS["WHITE"])
        surface.blit(text, (10, 70))
        
        # Alien atual
        alien_name = "Humano"
        if self.player.current_alien:
            alien_name = self.player.current_alien.type
        text = font.render(f"Alien: {alien_name}", True, COLORS["WHITE"])
        surface.blit(text, (10, 90))
        
        # Contagem de entidades
        text = font.render(f"Entidades: {len(self.entities)}", True, COLORS["WHITE"])
        surface.blit(text, (10, 110))
    
    def handle_event(self, event):
        """Lida com eventos"""
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.game_over or self.victory:
                    self.change_state("menu")
                else:
                    self.paused = not self.paused
            
            elif event.key == pygame.K_r and (self.game_over or self.victory):
                # Reinicia o jogo
                self.reset_game()
            
            elif not self.paused and not self.game_over and not self.victory:
                self.handle_game_input(event.key, True)
        
        elif event.type == pygame.KEYUP:
            if not self.paused and not self.game_over and not self.victory:
                self.handle_game_input(event.key, False)
    
    def handle_game_input(self, key, pressed):
        """Lida com input do jogo"""
        if key == pygame.K_LEFT:
            self.player.move_left = pressed
        elif key == pygame.K_RIGHT:
            self.player.move_right = pressed
        elif key == pygame.K_SPACE:
            if pressed:
                self.player.jump_pressed = True
            else:
                self.player.jump_released = True
        elif key == pygame.K_e:
            self.player.telekinesis_pressed = pressed
        elif key == pygame.K_q:
            self.player.switch_alien_pressed = pressed
        elif key == pygame.K_r:
            if pressed:
                self.player.ability_pressed = True
        elif key == pygame.K_f:
            if pressed:
                self.show_debug = not self.show_debug
        elif key == pygame.K_t:
            if pressed:
                # Teste: cria um projétil
                direction = 1 if self.player.facing_right else -1
                projectile = EnergyRay(
                    self.player.x + (30 if self.player.facing_right else -30),
                    self.player.y - 10,
                    (direction, 0),
                    self.player
                )
                self.projectiles.append(projectile)
    
    def reset_game(self):
        """Reseta o jogo"""
        # Limpa entidades
        self.entities.clear()
        self.interactive_objects.clear()
        self.enemies.clear()
        self.projectiles.clear()
        self.particle_system.clear()
        
        # Reinicializa
        self.initialize_game()
        self.game_over = False
        self.victory = False
        self.paused = False
    
    def save_game(self):
        """Salva o jogo"""
        data = {
            "player": {
                "x": self.player.x,
                "y": self.player.y,
                "health": self.player.health,
                "mana": self.player.mana,
                "current_alien_index": self.player.current_alien_index
            },
            "enemies": [
                {"x": e.x, "y": e.y, "health": e.health, "active": e.active}
                for e in self.enemies
            ],
            "objects": [
                {"x": o.x, "y": o.y, "active": o.active}
                for o in self.interactive_objects
            ]
        }
        
        with open(SAVE_FILE, 'w') as f:
            json.dump(data, f)
    
    def load_game(self):
        """Carrega o jogo"""
        if not os.path.exists(SAVE_FILE):
            return False
        
        with open(SAVE_FILE, 'r') as f:
            data = json.load(f)
        
        # Carrega jogador
        self.player.x = data["player"]["x"]
        self.player.y = data["player"]["y"]
        self.player.health = data["player"]["health"]
        self.player.mana = data["player"]["mana"]
        self.player.current_alien_index = data["player"]["current_alien_index"]
        
        # Carrega inimigos
        for i, enemy_data in enumerate(data["enemies"]):
            if i < len(self.enemies):
                self.enemies[i].x = enemy_data["x"]
                self.enemies[i].y = enemy_data["y"]
                self.enemies[i].health = enemy_data["health"]
                self.enemies[i].active = enemy_data["active"]
        
        # Carrega objetos
        for i, obj_data in enumerate(data["objects"]):
            if i < len(self.interactive_objects):
                self.interactive_objects[i].x = obj_data["x"]
                self.interactive_objects[i].y = obj_data["y"]
                self.interactive_objects[i].active = obj_data["active"]
        
        return True
