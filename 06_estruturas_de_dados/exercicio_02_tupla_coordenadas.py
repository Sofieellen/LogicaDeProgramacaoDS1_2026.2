"""
EXERCÍCIO 02: Tupla de Coordenadas e Imutabilidade
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie uma tupla com as cidades ("Tianguá", "São Benedito").
Tente alterar a posição 1 e use try-except para capturar o TypeError,
exibindo uma mensagem explicativa sobre imutabilidade.
"""

# TODO: Desenvolva o algoritmo abaixo:

# Criando a tupla com as cidades
cidades = ("Tianguá", "São Benedito")
print("Tupla original:", cidades)

# Tentando alterar o elemento da posição 1 (índice 1)
try:
    cidades[1] = "Ubajara"
except TypeError as erro:
    print("\nErro capturado (TypeError):", erro)
    print("Explicação: Tuplas são estruturas de dados IMUTÁVEIS em Python. Uma vez criadas, seus elementos não podem ser alterados, adicionados ou removidos.")