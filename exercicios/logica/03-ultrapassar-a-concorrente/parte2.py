# PARTE 2 (dia seguinte)
# Tarefa: agora a loja B perde clientes. Descubra em quantos meses a loja A
# chega ao dobro de clientes da loja B, ou mais, e quantos cada uma tem.
# Meu plano (antes do código):

'''
1. a variável meses começará zerada, e as variáveis de cada loja começará com os números atuais, 100 e 220, respectivamente.

2. As iterações do laço agora continuarão sendo a soma para a loja A e a subtração para a loja B.
'''

meses = 0
loja_a = 100
loja_b = 220

while pow(2, loja_a) >= loja_b:
    meses = meses + 1
    loja_a = loja_a + 30
    loja_b = loja_b - 15
    
print(f"Meses: {meses}\nLoja A: {loja_a}\nLoja B: {loja_b}")
