"""
DESAFIO 05: O INVENTÁRIO SUSPEITO DO LABORATÓRIO
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Elimine duplicatas usando conjuntos (set) e previna o erro KeyError em dicionários
usando o método .get().

SUA MISSÃO:
1. Obtenha a lista de itens únicos a partir de uma lista com duplicatas.
2. Consulte chaves no dicionário de forma segura sem quebrar o programa.
"""

# TODO: Desenvolva o algoritmo abaixo:
inventario_bruto = [
    "Microscópio", "Tubos de Ensaio", "Microscópio",
    "Bisturi", "Luvas", "Tubos de Ensaio", "Reagente X"
]

itens_unicos = list(set(inventario_bruto))
print("Itens únicos encontrados:", itens_unicos)

estoque_oficial = {
    "Microscópio": 4,
    "Tubos de Ensaio": 30,
    "Bisturi": 10,
    "Luvas": 50
}
print("\n--- Auditoria de Estoque ---")
for item in itens_unicos:
    quantidade = estoque_oficial.get(item, "ALERTA: Item não registrado no sistema!")
    print(f"Item: {item} | Status/Qtd: {quantidade}")