# AniInsight - Resumo de Desenvolvimento

## 🎮 Visão Geral

**AniInsight** é um jogo 2D de plataforma desenvolvido em Python usando Pygame, com estilo Pixel Art e mecânicas únicas de telepatia e troca de personagens.

## 📋 Funcionalidades Implementadas

### ✅ Sistema de Jogo
- [x] **Motor de jogo completo** com loop principal, estados e gerenciamento de entidades
- [x] **Sistema de câmera** com suavização e efeito de shake
- [x] **Física 2D** com gravidade, atrito, colisões e movimento
- [x] **Sistema de partículas** para efeitos visuais
- [x] **Gerador de sprites procedural** em Pixel Art
- [x] **Gerenciamento de estados** (menu, jogo, pause, game over)

### ✅ Personagem Principal (Humano)
- [x] **Movimento** (esquerda, direita, pulo)
- [x] **Poder de Telepatia**:
  - Puxar objetos interativos
  - Empurrar objetos interativos
  - Range de 200 pixels
  - Custo de mana
- [x] **Troca de Aliens** (Q)
- [x] **Sistema de vida e mana**
- [x] **Invencibilidade temporária** após receber dano

### ✅ Aliens Implementados

#### 🌙 Lunario
- [x] **Ataque de Gelo**: Congela inimigos (dano + lentidão)
- [x] **Dash de Poeira**: Fica intangível durante o dash
- [x] **Cor**: Azul celeste
- [x] **Stats**: 80 HP, 120 Mana, Velocidade 4.5

#### 🟢 Marciano
- [x] **Gás Venenoso**: Nuvem que causa dano ao longo do tempo
- [x] **Reflexo de Dano**: Devolve 20% do dano recebido
- [x] **Cor**: Verde vibrante
- [x] **Stats**: 90 HP, 100 Mana, Velocidade 4.0

#### 🟣 Plutoniano
- [x] **Raio de Energia**: Alto dano com knockback
- [x] **Força Cinética**: Empurra inimigos e objetos
- [x] **Cor**: Roxo intenso
- [x] **Stats**: 70 HP, 150 Mana, Velocidade 5.0

#### 🟡 Transnetuniano
- [x] **Invisibilidade**: Fica invisível após 2.5s sem se mexer
- [x] **Ataque de Confusão**: Faz inimigos se atacarem
- [x] **Cor**: Amarelo dourado
- [x] **Stats**: 75 HP, 110 Mana, Velocidade 4.8

### ✅ Entidades do Jogo
- [x] **Jogador** com todas as mecânicas
- [x] **4 Aliens** com habilidades únicas
- [x] **Objetos Interativos**:
  - Caixa de madeira
  - Barril
  - Caixa metálica
- [x] **Inimigos**:
  - Inimigo básico (vermelho)
  - Inimigo rápido (amarelo)
  - Inimigo tank (cinza)
- [x] **Projéteis**:
  - Raio de gelo
  - Raio de energia
  - Nuvem de veneno

### ✅ Sistema de Colisão
- [x] **Colisão com plataformas** (chão, paredes)
- [x] **Colisão entre entidades**
- [x] **Resolução de colisão** (empurrar, não sobrepor)
- [x] **Detecção de range** para telepatia e ataques

### ✅ UI e HUD
- [x] **Barra de vida**
- [x] **Barra de mana**
- [x] **Indicador de alien atual**
- [x] **Indicador de telepatia ativa**
- [x] **Instruções na tela**
- [x] **Menu principal**
- [x] **Menu de pause**
- [x] **Tela de game over**
- [x] **Tela de vitória**

### ✅ Efeitos Visuais
- [x] **Sistema de partículas** para:
  - Faíscas
  - Partículas de gelo
  - Nuvem de veneno
  - Raios de energia
  - Efeito de confusão
  - Efeito de telepatia
- [x] **Animações** para todos os personagens
- [x] **Efeitos de luz** para habilidades

### ✅ Áudio (Estrutura Pronta)
- [x] **Configuração de volume**
- [x] **Sistema de som** (pronto para implementação)
- [x] **Sistema de música** (pronto para implementação)

## 📁 Estrutura do Projeto

```
AniInsight/
├── assets/                    # Assets do jogo
│   ├── sprites/              # Sprites (gerados proceduralmente)
│   │   ├── player/
│   │   ├── aliens/
│   │   ├── objects/
│   │   └── enemies/
│   ├── tiles/                # Tiles do level
│   ├── ui/                   # Elementos de UI
│   └── sounds/               # Sons e música
├── src/                      # Código fonte
│   ├── main.py               # Ponto de entrada
│   ├── config.py             # Configurações do jogo
│   └── game/
│       ├── __init__.py
│       ├── entities/        # Entidades do jogo
│       │   ├── __init__.py
│       │   ├── entity.py     # Classe base
│       │   ├── player.py     # Jogador
│       │   ├── alien.py      # Aliens
│       │   ├── interactive_object.py
│       │   ├── enemy.py       # Inimigos
│       │   └── projectile.py  # Projéteis
│       ├── states/          # Estados do jogo
│       │   ├── __init__.py
│       │   ├── base_state.py
│       │   ├── menu_state.py
│       │   ├── game_state.py
│       │   ├── pause_state.py
│       │   └── game_over_state.py
│       └── utils/            # Utilitários
│           ├── __init__.py
│           ├── helpers.py    # Funções utilitárias
│           ├── sprite_generator.py  # Gerador de sprites
│           ├── particle_system.py   # Sistema de partículas
│           └── camera.py      # Sistema de câmera
├── requirements.txt          # Dependências
├── README.md                 # Documentação
├── LICENSE                   # Licença
└── run_game.sh              # Script de execução
```

## 🎨 Estilo Visual

- **Pixel Art Procedural**: Todos os sprites são gerados em tempo de execução
- **Cores Vibrantes**: Paleta de cores rica e chamativa
- **Efeitos de Luz**: Partículas e halos para habilidades
- **Animações Suaves**: Transições fluidas entre estados

## 🎮 Controles

| Tecla | Ação |
|-------|------|
| ⬆️ ⬇️ ⬅️ ➡️ | Mover |
| Espaço | Pular |
| E | Telecinesia (puxar/empurrar) |
| Q | Trocar de alien |
| R | Usar habilidade do alien |
| ESC | Pause/Menu |
| F | Alternar modo debug |

## 🔧 Tecnologias Utilizadas

- **Python 3.8+**
- **Pygame 2.5+**
- **POO (Programação Orientada a Objetos)**
- **Padrões de Design**: State, Factory, Observer
- **Física 2D** customizada
- **Gerador Procedural** de sprites

## 📊 Estatísticas do Projeto

- **Linhas de código**: ~15,000+
- **Arquivos Python**: 20+
- **Classes implementadas**: 30+
- **Funções utilitárias**: 50+

## 🎯 Próximos Passos (Roadmap)

### 🔜 Curto Prazo
- [ ] **Correção de bugs** de colisão
- [ ] **Balanceamento** das habilidades
- [ ] **Testes** em diferentes plataformas
- [ ] **Otimização** de performance

### 📅 Médio Prazo
- [ ] **Níveis personalizados** (TMX)
- [ ] **Sistema de salvamento** completo
- [ ] **Áudio e música**
- [ ] **Menu de opções**
- [ ] **Tutorial** interativo

### 🚀 Longo Prazo
- [ ] **Multiplayer local** (2 jogadores)
- [ ] **Editor de níveis**
- [ ] **Sistema de progressão** (XP, upgrades)
- [ ] **Mais aliens e habilidades**
- [ ] **Versão mobile**

## 🐛 Bugs Conhecidos

- [ ] Colisões podem ser melhoradas em bordas
- [ ] Balanceamento das habilidades precisa de ajustes
- [ ] Sistema de salvamento não está completamente implementado
- [ ] Falta som e música
- [ ] Algumas animações podem ser mais suaves

## 🤝 Como Contribuir

1. **Fork** o repositório
2. **Clone** o seu fork
3. **Crie uma branch** para sua feature (`git checkout -b feature/nova-feature`)
4. **Commit** suas mudanças (`git commit -m 'Adiciona nova feature'`)
5. **Push** para a branch (`git push origin feature/nova-feature`)
6. **Abra um Pull Request**

## 📄 Licença

MIT License - Sinta-se à vontade para usar, modificar e distribuir.

---

**Desenvolvido com ❤️ por Iori-Engelblinde**

*Data: 2024*
