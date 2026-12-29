# PARTE 1
# Tarefa: conte quantos pedidos estão atrasados (mais de 30 dias)
# e quantos estão no prazo.
# Meu plano (antes do código):

prazos = [31, 30, 90, 1]
atrasados = 0
no_prazo = 0

for dias in prazos:
    if dias > 30:
        atrasados = atrasados + 1
    else:
        no_prazo = no_prazo + 1

print(f'Atrasados: {atrasados}')
print(f'No prazo: {no_prazo}')

# PARTE 2 (dia seguinte)
# Tarefa: a lista agora traz saldos de clientes. Conte quantos são negativos,
# quantos estão zerados e quantos são positivos.
# Meu plano (antes do código):
