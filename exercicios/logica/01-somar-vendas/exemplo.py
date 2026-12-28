vendas = [250, 80, 100, 40, 320]
total = 0

for venda in vendas:
    if venda > 100:
        total = total + venda

print("Total das vendas acima de 100:", total)
