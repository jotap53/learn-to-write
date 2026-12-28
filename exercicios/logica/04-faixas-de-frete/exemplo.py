pesos = [0.5, 1, 3, 5, 12]

for peso in pesos:
    if peso <= 1:
        frete = 10
    elif peso <= 5:
        frete = 25
    else:
        frete = 40
    print(peso, "kg -> frete", frete)
