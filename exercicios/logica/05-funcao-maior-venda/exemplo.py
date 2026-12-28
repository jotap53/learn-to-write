def maior_venda(vendas):
    maior = vendas[0]
    for venda in vendas:
        if venda > maior:
            maior = venda
    return maior


resultado = maior_venda([250, 80, 100, 40, 320])
print("Maior venda:", resultado)
print("Maior de outra lista:", maior_venda([5, 3, 9, 1]))
