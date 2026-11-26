

# TODO: Implemente a escrita dos 3 softwares no arquivo
# Escreva a lógica com with open(...)

nome_arquivo = "meus_softwares.txt"
softwares = []
for i in range(1, 4):
    nome = input(f"Digite o nome do {i}º software: ").strip()
    softwares.append(nome)

with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
    for software in softwares:
        arquivo.write(f"{software}\n")

print(f"Softwares salvos em {nome_arquivo}.")
