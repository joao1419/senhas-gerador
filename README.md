# Gerador de Senhas Python

Este é um simples gerador de senhas em Python. O programa gera senhas aleatórias com base em caracteres alfanuméricos (letras e números) e caracteres especiais (pontuação). Ele permite que você defina o tamanho da senha gerada.

## Como funciona

O gerador de senhas usa o módulo `random` para selecionar aleatoriamente caracteres de um conjunto que inclui:

- Letras maiúsculas e minúsculas (`a-z`, `A-Z`)
- Números (`0-9`)
- Caracteres de pontuação (como `!@#$%&*`)

A senha gerada pode ser personalizada em tamanho, e o padrão é 8 caracteres se nenhum valor for especificado.

## Como usar

### Pré-requisitos

Você precisa ter o Python 3.x instalado em sua máquina. Se ainda não tiver o Python, você pode baixá-lo [aqui](https://www.python.org/downloads/).

### Executando o script

1. Clone ou baixe o repositório.
2. Abra um terminal (ou prompt de comando) na pasta onde o script está localizado.
3. Execute o script com o comando:

   ```bash
   python gerador_senhas.py
