"""
Classes dos aliens que o jogador pode controlar
"""

import pygame
import math
import random
from config import ALIEN_CONFIGS
from game.entities.entity import Entity, Effect, SlowEffect, PoisonEffect, ConfusionEffect
from game.utils.helpers import *
from game.utils.particle_system import ParticleSystem

class Alien:
    """Classe base para aliens"""
    
    def __init__(self, alien_type):
        self.type = alien_type
        self.config = ALIEN_CONFIGS.get(alien_type, {})
        self.health = self.config.get("health", 100)
        self.max_health = self.health
        self.mana = self.config.get("mana", 100)
        self.max_mana = self.mana
        self.speed = self.config.get("speed", 5)
        self.jump_strength = self.config.get("jump", -12)
        self.color = self.config.get("color", (255, 255, 255))
        self.abilities = self.config.get("abilities", {})
        
        # Cooldowns
        self.ability_cooldowns = {}
        for name, ability in self.abilities.items():
            self.ability_cooldowns[name] = Cooldown(ability.get("cooldown", 1.0))
        
        # Partículas
        self.particle_system = ParticleSystem(max_particles=100)
    
    def update(self, dt, player):
        """Atualiza o alien"""
        # Atualiza cooldowns
        for cooldown in self.ability_cooldowns.values():
            cooldown.update(dt)
        
        # Atualiza partículas
        self.particle_system.update(dt)
    
    def use_ability(self, player):
        """Usa a habilidade do alien"""
        # Verifica se tem alguma habilidade
        if not self.abilities:
            return False
        
        # Pega a primeira habilidade (pode ser expandido para múltiplas)
        ability_name = list(self.abilities.keys())[0]
        ability = self.abilities[ability_name]
        
        # Verifica cooldown e mana
        cooldown = self.ability_cooldowns.get(ability_name)
        if cooldown and not cooldown.is_ready():
            return False
        
        if player.mana < ability.get("mana_cost", 0):
            return False
        
        # Usa a habilidade
        if ability_name == "ice_attack":
            return self._use_ice_attack(player)
        elif ability_name == "dust_dash":
            return self._use_dust_dash(player)
        elif ability_name == "poison_gas":
            return self._use_poison_gas(player)
        elif ability_name == "energy_ray":
            return self._use_energy_ray(player)
        elif ability_name == "invisibility":
            return self._use_invisibility(player)
        elif ability_name == "confusion_attack":
            return self._use_confusion_attack(player)
        
        return False
    
    def _use_ice_attack(self, player):
        """Usa ataque de gelo (Lunario)"""
        ability = self.abilities["ice_attack"]
        
        # Consome mana
        player.mana -= ability["mana_cost"]
        
        # Cria partícula de gelo
        direction = 1 if player.facing_right else -1
        start_x = player.x + (20 if player.facing_right else -20)
        start_y = player.y - 10
        
        # Emite partículas de gelo
        self.particle_system.emit_ice_particles(
            start_x, start_y,
            count=20,
            direction=(direction, 0),
            speed=5.0,
            lifetime=1.0
        )
        
        # Inicia cooldown
        self.ability_cooldowns["ice_attack"].start()
        
        return True
    
    def _use_dust_dash(self, player):
        """Usa dash de poeira (Lunario)"""
        ability = self.abilities["dust_dash"]
        
        # Consome mana
        player.mana -= ability["mana_cost"]
        
        # Aplica dash
        direction = 1 if player.facing_right else -1
        player.velocity[0] = direction * player.speed * ability["speed_boost"]
        player.on_ground = False
        
        # Emite partículas de poeira
        for i in range(10):
            self.particle_system.emit_spark(
                player.x, player.y + 20,
                count=5,
                color=(200, 200, 255),
                spread=180,
                speed=2.0,
                lifetime=0.5
            )
        
        # Inicia cooldown
        self.ability_cooldowns["dust_dash"].start()
        
        return True
    
    def _use_poison_gas(self, player):
        """Usa gás venenoso (Marciano)"""
        ability = self.abilities["poison_gas"]
        
        # Consome mana
        player.mana -= ability["mana_cost"]
        
        # Emite nuvem de gás
        self.particle_system.emit_poison_gas(
            player.x, player.y,
            count=30,
            radius=50,
            lifetime=ability["duration"]
        )
        
        # Inicia cooldown
        self.ability_cooldowns["poison_gas"].start()
        
        return True
    
    def _use_energy_ray(self, player):
        """Usa raio de energia (Plutoniano)"""
        ability = self.abilities["energy_ray"]
        
        # Consome mana
        player.mana -= ability["mana_cost"]
        
        # Calcula direção
        direction = 1 if player.facing_right else -1
        start_x = player.x + (20 if player.facing_right else -20)
        start_y = player.y - 10
        end_x = start_x + direction * 200
        end_y = start_y
        
        # Emite raio de energia
        self.particle_system.emit_energy_ray(
            (start_x, start_y), (end_x, end_y),
            count=25,
            color=(200, 50, 255),
            lifetime=0.3
        )
        
        # Inicia cooldown
        self.ability_cooldowns["energy_ray"].start()
        
        return True
    
    def _use_invisibility(self, player):
        """Usa invisibilidade (Transnetuniano)"""
        ability = self.abilities["invisibility"]
        
        # Consome mana
        player.mana -= ability.get("mana_cost", 0)
        
        # Aplica invisibilidade (será tratada no game state)
        # Aqui apenas emitimos partículas
        self.particle_system.emit_spark(
            player.x, player.y,
            count=20,
            color=(255, 200, 50),
            spread=360,
            speed=1.0,
            lifetime=0.5
        )
        
        # Inicia cooldown (se houver)
        if "invisibility" in self.ability_cooldowns:
            self.ability_cooldowns["invisibility"].start()
        
        return True
    
    def _use_confusion_attack(self, player):
        """Usa ataque de confusão (Transnetuniano)"""
        ability = self.abilities["confusion_attack"]
        
        # Consome mana
        player.mana -= ability["mana_cost"]
        
        # Emite efeito de confusão
        self.particle_system.emit_confusion_effect(
            player.x + (30 if player.facing_right else -30), player.y,
            count=20,
            radius=60,
            lifetime=ability["confusion_duration"]
        )
        
        # Inicia cooldown
        self.ability_cooldowns["confusion_attack"].start()
        
        return True
    
    def draw_particles(self, surface, camera):
        """Desenha as partículas do alien"""
        self.particle_system.draw(surface, (camera.x, camera.y))
    
    def get_ability_progress(self, ability_name):
        """Retorna o progresso do cooldown de uma habilidade"""
        cooldown = self.ability_cooldowns.get(ability_name)
        if cooldown:
            return cooldown.get_progress()
        return 1.0


class Lunario(Alien):
    """Alien Lunario - Ataques de gelo e dash de poeira"""
    
    def __init__(self):
        super().__init__("Lunario")
        
        # Habilidade especial: intangibilidade durante dash
        self.is_intangible = False
        self.intangibility_timer = 0
    
    def update(self, dt, player):
        super().update(dt, player)
        
        # Atualiza intangibilidade
        if self.is_intangible:
            self.intangibility_timer -= dt
            if self.intangibility_timer <= 0:
                self.is_intangible = False
    
    def _use_dust_dash(self, player):
        """Sobrescreve para adicionar intangibilidade"""
        ability = self.abilities["dust_dash"]
        
        # Consome mana
        player.mana -= ability["mana_cost"]
        
        # Aplica dash
        direction = 1 if player.facing_right else -1
        player.velocity[0] = direction * player.speed * ability["speed_boost"]
        player.on_ground = False
        
        # Ativa intangibilidade
        self.is_intangible = True
        self.intangibility_timer = ability["duration"]
        
        # Emite partículas de poeira
        for i in range(10):
            self.particle_system.emit_spark(
                player.x, player.y + 20,
                count=5,
                color=(200, 200, 255),
                spread=180,
                speed=2.0,
                lifetime=0.5
            )
        
        # Inicia cooldown
        self.ability_cooldowns["dust_dash"].start()
        
        return True


class Marciano(Alien):
    """Alien Marciano - Gás venenoso e reflexo de dano"""
    
    def __init__(self):
        super().__init__("Marciano")
        
        # Habilidade passiva: reflexo de dano
        self.reflect_percent = 0.2
    
    def apply_reflect_damage(self, damage):
        """Aplica reflexo de dano"""
        return damage * self.reflect_percent


class Plutoniano(Alien):
    """Alien Plutoniano - Raios de energia com knockback"""
    
    def __init__(self):
        super().__init__("Plutoniano")
        
        # Knockback adicional
        self.knockback_force = 10.0


class Transnetuniano(Alien):
    """Alien Transnetuniano - Invisibilidade e confusão"""
    
    def __init__(self):
        super().__init__("Transnetuniano")
        
        # Invisibilidade
        self.is_invisible = False
        self.invisibility_timer = 0
        self.invisibility_activation_time = 2.5
        self.invisibility_duration = 8.0
        self.time_without_moving = 0
    
    def update(self, dt, player):
        super().update(dt, player)
        
        # Verifica movimento
        if abs(player.velocity[0]) < 0.1 and abs(player.velocity[1]) < 0.1:
            self.time_without_moving += dt
        else:
            self.time_without_moving = 0
        
        # Ativa invisibilidade após 2.5 segundos sem se mexer
        if self.time_without_moving >= self.invisibility_activation_time and not self.is_invisible:
            self.is_invisible = True
            self.invisibility_timer = self.invisibility_duration
        
        # Atualiza invisibilidade
        if self.is_invisible:
            self.invisibility_timer -= dt
            if self.invisibility_timer <= 0:
                self.is_invisible = False
    
    def _use_confusion_attack(self, player):
        """Sobrescreve para aplicar efeito de confusão"""
        ability = self.abilities["confusion_attack"]
        
        # Consome mana
        player.mana -= ability["mana_cost"]
        
        # Emite efeito de confusão
        self.particle_system.emit_confusion_effect(
            player.x + (30 if player.facing_right else -30), player.y,
            count=20,
            radius=60,
            lifetime=ability["confusion_duration"]
        )
        
        # Inicia cooldown
        self.ability_cooldowns["confusion_attack"].start()
        
        return True


# Função para criar todos os aliens
def create_aliens():
    """Cria todos os aliens disponíveis"""
    return [
        Lunario(),
        Marciano(),
        Plutoniano(),
        Transnetuniano()
    ]
