# PARTE 1
# Tarefa: descubra em quantos meses a loja A passa a loja B
# e quantos clientes cada uma tem nesse mês.
# Meu plano (antes do código):

meses = 0
loja_a = 100
loja_b = 220

while loja_b >= loja_a:
    meses = meses + 1
    loja_a = loja_a + 30
    loja_b = loja_b + 10

print(f"Meses: {meses}\nLoja A: {loja_a}\nLoja B: {loja_b}")

# Por que funciona:
'''
1. O laço continua quando a loja empata por que o ele está condicionado a duas questões: ser maior ou ser igual. No mês 6, as lojas empatam, obrigando o laço iterar mais uma vez.

2. No mês 7, a A ultrapassa a B, dessa maneira o algoritmo "se livra" do laço.
'''


# PARTE 2 (dia seguinte)
# Tarefa: agora a loja B perde clientes. Descubra em quantos meses a loja A
# chega ao dobro de clientes da loja B, ou mais, e quantos cada uma tem.
# Meu plano (antes do código):
