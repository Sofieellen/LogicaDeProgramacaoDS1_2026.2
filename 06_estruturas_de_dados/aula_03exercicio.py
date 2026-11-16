#Crie um dicionário representando um veículo com as chaves `"marca"`, `"modelo"` e `"ano"`. 
# Imprima cada chave e seu respectivo valor usando o método `.items()` em um laço `for`.
# TODO: Crie o dicionário do veículo e percorra com for

veiculo = {
    "marca": "Toyota",
    "modelo": "Corolla",
    "ano": 2024
}

for chave, valor in veiculo.items():
    print(f"{chave.capitalize()}: {valor}")