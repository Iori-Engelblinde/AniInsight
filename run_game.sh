#!/bin/bash

# Script para executar o jogo AniInsight

cd "$(dirname "$0")"

# Verifica se o Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "Python 3 não encontrado. Por favor, instale o Python 3."
    exit 1
fi

# Verifica se as dependências estão instaladas
if ! python3 -c "import pygame" 2> /dev/null; then
    echo "Pygame não encontrado. Instalando dependências..."
    pip3 install -r requirements.txt
fi

# Executa o jogo
python3 src/main.py
