# 🚀 Quick Start - AniInsight

## Instalação Rápida

### 1. Clone o repositório
```bash
git clone https://github.com/Iori-Engelblinde/AniInsight.git
cd AniInsight
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Execute o jogo
```bash
python src/main.py
```

Ou use o script de execução:
```bash
./run_game.sh
```

## 🎮 Controles Básicos

| Tecla | Ação |
|-------|------|
| ⬆️ ⬇️ ⬅️ ➡️ | Mover o personagem |
| **Espaço** | Pular |
| **E** | Ativar/Desativar Telecinesia |
| **Q** | Trocar de alien |
| **R** | Usar habilidade do alien atual |
| **ESC** | Pause/Menu |
| **F** | Alternar modo debug |

## 👾 Aliens e Habilidades

### 🌙 Lunario (Azul)
- **Habilidade 1**: Ataque de Gelo (congela inimigos)
- **Habilidade 2**: Dash de Poeira (intangível durante o dash)

### 🟢 Marciano (Verde)
- **Habilidade 1**: Gás Venenoso (dano ao longo do tempo)
- **Habilidade 2**: Reflexo de Dano (devolve parte do dano)

### 🟣 Plutoniano (Roxo)
- **Habilidade 1**: Raio de Energia (alto dano + knockback)
- **Habilidade 2**: Força Cinética (empurra objetos/inimigos)

### 🟡 Transnetuniano (Amarelo)
- **Habilidade 1**: Invisibilidade (após 2.5s sem se mexer)
- **Habilidade 2**: Ataque de Confusão (inimigos se atacam)

## 🎯 Objetivo do Jogo

1. **Explore** o level usando seus poderes
2. **Use a telecinesia** (E) para puxar/empurrar objetos
3. **Troque de aliens** (Q) para usar habilidades diferentes
4. **Derrote todos os inimigos** para vencer
5. **Sobreviva** e complete o desafio!

## 💡 Dicas

- **Telecinesia**: Segure E para ativar, aponte para um objeto e solte para puxar/empurrar
- **Combinações**: Use objetos para esmagar inimigos
- **Estratégia**: Cada alien tem pontos fortes e fracos, escolha sabiamente
- **Mana**: Gerenci sua mana, ela regenera lentamente

## 🐛 Solução de Problemas

### "ModuleNotFoundError: No module named 'pygame'"
```bash
pip install pygame
```

### "libgthread-2.0.so.0: cannot open shared object file"
```bash
# No Ubuntu/Debian
sudo apt-get install libgl1-mesa-glx libgthread-2.0-0

# No Fedora
sudo dnf install mesa-libGL libgthread
```

### Jogo não abre em tela cheia
- O jogo abre em 1280x720 por padrão
- Para alterar, edite `SCREEN_WIDTH` e `SCREEN_HEIGHT` em `src/config.py`

## 📚 Documentação Completa

Consulte o [README.md](README.md) para mais informações sobre:
- Estrutura do projeto
- Personalização
- Roadmap
- Contribuição

## 🎨 Personalização

Edite `src/config.py` para personalizar:
- Resolução da tela
- FPS
- Cores
- Física (gravidade, velocidade, etc.)
- Stats dos personagens
- Habilidades

## 🙏 Agradecimentos

Obrigado por jogar AniInsight! 
Se encontrar bugs ou tiver sugestões, abra uma issue no GitHub.

---

**Divirta-se! 🎮**
