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
