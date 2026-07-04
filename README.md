# AniInsight

![AniInsight Logo](https://img.shields.io/badge/AniInsight-v1.0.0-blueviolet)
![Python](https://img.shields.io/badge/Python-3.8%2B-yellow)
![Pygame](https://img.shields.io/badge/Pygame-2.5%2B-green)

**AniInsight** é um jogo 2D de plataforma em Python com estilo Pixel Art, onde você controla um humano com poderes de telepatia que pode trocar de lugar com 4 aliens diferentes, cada um com habilidades únicas.

## 🎮 História

Em um universo distante, você é um humano com poderes psíquicos que descobre uma nave alienígena abandonada. Ao explorar a nave, você encontra 4 aliens diferentes que podem ser controlados através de uma conexão mental. Cada alien possui habilidades únicas que o ajudarão a superar os desafios do ambiente hostil.

## 🎯 Características

### Personagem Principal (Humano)
- **Poder de Telepatia**: Puxar e repelir objetos interativos no caminho
- **Troca de Aliens**: Alternar entre 4 aliens diferentes
- **Controles intuitivos**: Movimento, pulo e interação

### Aliens Disponíveis

#### 🌙 Lunario
- **Ataque de Gelo**: Congela inimigos, causando dano e aplicando lentidão
- **Dash de Poeira**: Transforma em poeira para ficar intangível durante um dash
- **Cor**: Azul celeste

#### 🟢 Marciano
- **Gás Venenoso**: Infecta inimigos com veneno que causa dano ao longo do tempo
- **Reflexo de Dano**: Devolve uma pequena parte do dano quando é atingido
- **Cor**: Verde vibrante

#### 🟣 Plutoniano
- **Raio de Energia**: Dispara raios poderosos que causam muito dano
- **Força Cinética**: Empurra inimigos e objetos com força
- **Cor**: Roxo intenso

#### 🟡 Transnetuniano
- **Invisibilidade**: Fica invisível aos inimigos após 2.5 segundos sem se mexer
- **Ataque de Confusão**: Faz o inimigo ser atacado pelos outros inimigos
- **Cor**: Amarelo dourado

## 🎮 Controles

| Tecla | Ação |
|-------|------|
| ⬆️ ⬇️ ⬅️ ➡️ | Mover |
| Espaço | Pular |
| E | Telecinesia (puxar/empurrar objetos) |
| Q | Trocar de alien |
| R | Usar habilidade do alien |
| ESC | Pause/Menu |
| F | Alternar modo debug |

## 🚀 Instalação

### Pré-requisitos
- Python 3.8 ou superior
- Pygame 2.5 ou superior

### Instalação

1. Clone o repositório:
```bash
git clone https://github.com/Iori-Engelblinde/AniInsight.git
cd AniInsight
```

2. Crie um ambiente virtual (opcional):
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Execute o jogo:
```bash
python src/main.py
```

## 📁 Estrutura do Projeto

```
AniInsight/
├── assets/
│   ├── sprites/
│   │   ├── player/
│   │   ├── aliens/
│   │   ├── objects/
│   │   └── enemies/
│   ├── tiles/
│   ├── ui/
│   └── sounds/
├── src/
│   ├── main.py              # Ponto de entrada
│   ├── config.py            # Configurações do jogo
│   ├── game/
│   │   ├── __init__.py
│   │   ├── states/          # Estados do jogo
│   │   │   ├── __init__.py
│   │   │   ├── base_state.py
│   │   │   ├── menu_state.py
│   │   │   ├── game_state.py
│   │   │   ├── pause_state.py
│   │   │   └── game_over_state.py
│   │   ├── entities/        # Entidades do jogo
│   │   │   ├── __init__.py
│   │   │   ├── entity.py
│   │   │   ├── player.py
│   │   │   ├── alien.py
│   │   │   ├── interactive_object.py
│   │   │   ├── enemy.py
│   │   │   └── projectile.py
│   │   ├── systems/         # Sistemas do jogo
│   │   └── utils/           # Utilitários
│   │       ├── __init__.py
│   │       ├── helpers.py
│   │       ├── sprite_generator.py
│   │       ├── particle_system.py
│   │       └── camera.py
└── requirements.txt
```

## 🎨 Estilo Visual

- **Pixel Art**: Todos os sprites são gerados proceduralmente com estilo Pixel Art
- **Cores Vibrantes**: Paleta de cores rica e vibrante
- **Efeitos Visuais**: Sistema de partículas para habilidades e interações
- **Animações Suaves**: Transições e animações fluidas

## 🔧 Personalização

Você pode personalizar o jogo editando o arquivo `src/config.py`:

- **Resolução da tela**: `SCREEN_WIDTH`, `SCREEN_HEIGHT`
- **FPS**: `FPS`
- **Cores**: Dicionário `COLORS`
- **Física**: `GRAVITY`, `JUMP_STRENGTH`, `PLAYER_SPEED`, etc.
- **Habilidades**: Configurações em `ALIEN_CONFIGS`
- **Objetos**: Configurações em `OBJECT_CONFIGS`
- **Inimigos**: Configurações em `ENEMY_CONFIGS`

## 🐛 Bugs Conhecidos

- [ ] Colisões podem ser melhoradas
- [ ] Balanceamento das habilidades precisa de ajustes
- [ ] Sistema de salvamento não está completamente implementado
- [ ] Falta som e música

## 📝 Roadmap

- [x] Sistema de movimento básico
- [x] Telecinesia (puxar/empurrar objetos)
- [x] Troca de aliens
- [x] Habilidades únicas para cada alien
- [x] Sistema de partículas
- [x] Inimigos com IA básica
- [x] Colisões
- [ ] Níveis personalizados (TMX)
- [ ] Sistema de salvamento completo
- [ ] Áudio e música
- [ ] Menu de opções
- [ ] Tutorial
- [ ] Multiplayer local

## 🤝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 🙏 Agradecimentos

- A todos que apoiam o desenvolvimento de jogos indie
- À comunidade Python e Pygame
- Aos criadores de Pixel Art que inspiraram este projeto

---

**Desenvolvido com ❤️ por Iori-Engelblinde**
