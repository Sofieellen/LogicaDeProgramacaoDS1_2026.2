## 🛠️ Prática do Aluno (Mão na Massa)
#Crie uma matriz 2x2 contendo números inteiros e calcule a soma de todos os 4 elementos utilizando dois laços `for` aninhados.
# TODO: Crie a matriz 2x2 e calcule a soma
matriz = [ [7, 9] ]
soma = 0 
for linha in matriz: 
    for elemento in linha:
        soma+= elemento
print(f"A soma de todos os elementos é: {soma}")