import csv
from datetime import datetime

# Estoque inicial (código, nome, preço, quantidade)
estoque = {
    "001": {"nome": "Coca-Cola", "preco": 5.00, "quantidade": 10},
    "002": {"nome": "Salgadinho", "preco": 4.50, "quantidade": 15},
    "003": {"nome": "Chocolate", "preco": 3.75, "quantidade": 20}
}

# Lista para registrar vendas
vendas = []

print("=== PDV Simples ===")
print("Digite o código do produto ou 'sair' para finalizar.")
print("\nProdutos disponíveis:")
for cod, item in estoque.items():
    print(f"{cod} - {item['nome']} | R${item['preco']:.2f} | Estoque: {item['quantidade']}")

total_compra = 0

while True:
    codigo = input("\nCódigo do produto: ").strip()

    if codigo.lower() == "sair":
        break

    if codigo in estoque:
        produto = estoque[codigo]

        if produto["quantidade"] <= 0:
            print("⚠ Produto esgotado!")
            continue

        try:
            qtd = int(input("Quantidade: "))
        except ValueError:
            print("⚠ Quantidade inválida.")
            continue

        if qtd <= 0:
            print("⚠ Quantidade precisa ser maior que zero.")
            continue

        if qtd > produto["quantidade"]:
            print(f"⚠ Estoque insuficiente! Temos apenas {produto['quantidade']} unidades.")
            continue

        subtotal = produto["preco"] * qtd
        total_compra += subtotal
        produto["quantidade"] -= qtd

        vendas.append([datetime.now().strftime("%d/%m/%Y %H:%M:%S"), produto["nome"], qtd, produto["preco"], subtotal])

        print(f"✅ Adicionado: {produto['nome']} x{qtd} - R${subtotal:.2f}")
    else:
        print("⚠ Código inválido.")

# Finalização da compra
print("\n=== RESUMO DA COMPRA ===")
for venda in vendas:
    print(f"{venda[1]} x{venda[2]} - R${venda[4]:.2f}")
print(f"Total: R${total_compra:.2f}")
print("Obrigado pela compra!")

# Salva as vendas no CSV
with open("relatorio_vendas.csv", mode="a", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    for venda in vendas:
        escritor.writerow(venda)

print("\n💾 Relatório salvo em 'relatorio_vendas.csv'")
