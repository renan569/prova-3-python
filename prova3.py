# Criando um dicionário vazio para armazenar produtos e preços
produtos = {}

print("🛒 Cadastro de Produtos")
print("----------------------")

# Loop para coletar 5 produtos e seus preços
for i in range(1, 6):
    nome = input(f"Digite o nome do produto {i}: ")
    preco = float(input(f"Digite o preço do produto {i} (use ponto para decimais): R$ "))
    produtos[nome] = preco  # adiciona o produto como chave e o preço como valor

# Calculando o valor total da compra
total = sum(produtos.values())

# Exibindo o resultado
print("\n🧾 Produtos cadastrados:")
for nome, preco in produtos.items():
    print(f"- {nome}: R${preco:.2f}")

print(f"\n💰 Valor total da compra: R${total:.2f}")
