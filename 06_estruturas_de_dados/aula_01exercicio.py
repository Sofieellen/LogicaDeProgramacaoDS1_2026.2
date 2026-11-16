## 🛠️ Prática do Aluno (Mão na Massa)
#Crie uma lista vazia chamada `carrinho_compras`. 
#Solicite ao usuário 3 produtos para adicionar ao carrinho usando `.append()`. 
#Ao final, imprima a lista ordenada em ordem alfabética com `.sort()`.

# TODO: Implemente o carrinho de compras


carrinho_compras = []
# Adicione 3 produtos e ordene a lista
for p in range(3):
    produto = input("digite o nome do produto: ")
    carrinho_compras.append(produto)
carrinho_compras.sort ()
print(carrinho_compras)