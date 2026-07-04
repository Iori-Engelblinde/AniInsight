"""
Configurações do jogo AniInsight
Jogo 2D de plataforma com poderes de telepatia e trocas de aliens
"""

import pygame
import os

# Configurações gerais do jogo
GAME_NAME = "AniInsight"
VERSION = "1.0.0"

# Configurações da tela
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

# Cores principais (vibrantes)
COLORS = {
    "WHITE": (255, 255, 255),
    "BLACK": (0, 0, 0),
    "RED": (255, 50, 50),
    "GREEN": (50, 255, 50),
    "BLUE": (50, 50, 255),
    "YELLOW": (255, 255, 50),
    "PURPLE": (180, 50, 255),
    "CYAN": (50, 255, 255),
    "ORANGE": (255, 150, 50),
    "PINK": (255, 50, 150),
    "NEON_GREEN": (57, 255, 20),
    "NEON_BLUE": (20, 155, 255),
    "NEON_PURPLE": (200, 50, 255),
    "GRAY": (150, 150, 150),
    "DARK_PURPLE": (100, 20, 150),
    "BACKGROUND": (15, 10, 30),
    "UI_BG": (30, 20, 50, 200),
    "HEALTH_BAR": (255, 50, 50),
    "MANA_BAR": (50, 100, 255),
    "EXP_BAR": (255, 215, 0),
}

# Configurações de física
GRAVITY = 0.8
MAX_FALL_SPEED = 15
JUMP_STRENGTH = -12
PLAYER_SPEED = 5
FRICTION = 0.85

# Configurações do jogador
PLAYER_HEALTH = 100
PLAYER_MANA = 100
PLAYER_MANA_REGEN = 0.5

# Configurações de telepatia
TELEKINESIS_RANGE = 200
TELEKINESIS_PULL_STRENGTH = 0.5
TELEKINESIS_PUSH_STRENGTH = 0.8
TELEKINESIS_MANA_COST = 5

# Configurações dos aliens
ALIEN_CONFIGS = {
    "Lunario": {
        "health": 80,
        "mana": 120,
        "speed": 4.5,
        "jump": -11,
        "color": (100, 180, 255),
        "abilities": {
            "ice_attack": {
                "cooldown": 2.0,
                "mana_cost": 15,
                "damage": 20,
                "slow_duration": 3.0,
                "slow_factor": 0.5
            },
            "dust_dash": {
                "cooldown": 5.0,
                "mana_cost": 25,
                "duration": 1.5,
                "speed_boost": 2.0
            }
        }
    },
    "Marciano": {
        "health": 90,
        "mana": 100,
        "speed": 4.0,
        "jump": -10,
        "color": (50, 200, 50),
        "abilities": {
            "poison_gas": {
                "cooldown": 3.0,
                "mana_cost": 20,
                "damage": 5,
                "duration": 5.0,
                "tick_rate": 0.5,
                "reflect_percent": 0.2
            }
        }
    },
    "Plutoniano": {
        "health": 70,
        "mana": 150,
        "speed": 5.0,
        "jump": -13,
        "color": (200, 50, 200),
        "abilities": {
            "energy_ray": {
                "cooldown": 1.5,
                "mana_cost": 25,
                "damage": 35,
                "knockback": 10.0
            }
        }
    },
    "Transnetuniano": {
        "health": 75,
        "mana": 110,
        "speed": 4.8,
        "jump": -12,
        "color": (255, 200, 50),
        "abilities": {
            "invisibility": {
                "activation_time": 2.5,
                "duration": 8.0
            },
            "confusion_attack": {
                "cooldown": 4.0,
                "mana_cost": 30,
                "confusion_duration": 5.0
            }
        }
    }
}

# Configurações de objetos interativos
OBJECT_CONFIGS = {
    "box": {
        "weight": 1.0,
        "size": (32, 32),
        "color": (150, 100, 50),
        "can_pull": True,
        "can_push": True
    },
    "barrel": {
        "weight": 1.5,
        "size": (40, 40),
        "color": (100, 80, 50),
        "can_pull": True,
        "can_push": True
    },
    "metal_box": {
        "weight": 2.5,
        "size": (32, 32),
        "color": (180, 180, 180),
        "can_pull": True,
        "can_push": True
    }
}

# Configurações de inimigos
ENEMY_CONFIGS = {
    "basic": {
        "health": 50,
        "damage": 10,
        "speed": 2.0,
        "size": (32, 48),
        "color": (200, 50, 50),
        "detect_range": 200,
        "attack_range": 40
    },
    "fast": {
        "health": 30,
        "damage": 8,
        "speed": 3.5,
        "size": (28, 44),
        "color": (200, 200, 50),
        "detect_range": 250,
        "attack_range": 35
    },
    "tank": {
        "health": 100,
        "damage": 15,
        "speed": 1.5,
        "size": (48, 64),
        "color": (150, 150, 150),
        "detect_range": 150,
        "attack_range": 50
    }
}

# Caminhos dos assets
ASSET_PATHS = {
    "sprites": os.path.join("assets", "sprites"),
    "tiles": os.path.join("assets", "tiles"),
    "ui": os.path.join("assets", "ui"),
    "sounds": os.path.join("assets", "sounds"),
    "fonts": os.path.join("assets", "fonts")
}

# Configurações de áudio
SOUND_VOLUME = 0.7
MUSIC_VOLUME = 0.5

# Configurações de UI
UI_SCALE = 2.0
HEALTH_BAR_WIDTH = 200
HEALTH_BAR_HEIGHT = 20
MANA_BAR_WIDTH = 180
MANA_BAR_HEIGHT = 15

# Configurações de camera
CAMERA_SMOOTHNESS = 0.1
CAMERA_OFFSET_X = SCREEN_WIDTH // 2
CAMERA_OFFSET_Y = SCREEN_HEIGHT // 2

# Configurações de levels
LEVEL_PATH = os.path.join("assets", "levels")
START_LEVEL = "level_1.tmx"

# Configurações de salvamento
SAVE_FILE = "save_data.json"

# Configurações de debug
DEBUG_MODE = False
SHOW_HITBOXES = False
SHOW_FPS = True

# Inicialização do Pygame
pygame.init()

# Tenta inicializar o mixer (pode falhar em alguns ambientes)
try:
    pygame.mixer.init()
except:
    pass  # Continua sem áudio se não conseguir inicializar

# Configurações de display
pygame.display.set_caption(GAME_NAME)

# Configurações de clock
clock = pygame.time.Clock()

def get_asset_path(*args):
    """Retorna o caminho completo para um asset"""
    return os.path.join(os.path.dirname(__file__), "..", *args)

def scale_value(value):
    """Escala um valor com base no UI_SCALE"""
    return int(value * UI_SCALE)
