vendas = [150, 100, 99, 500]
total = 0

for venda in vendas:
    if venda > 100:
        total = total + venda

print(f'Total das vendas acima de 100: {total}')
