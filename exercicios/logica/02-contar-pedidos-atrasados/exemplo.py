prazos = [12, 45, 30, 31, 7, 60]
atrasados = 0
no_prazo = 0

for dias in prazos:
    if dias > 30:
        atrasados = atrasados + 1
    else:
        no_prazo = no_prazo + 1

print("Atrasados:", atrasados)
print("No prazo:", no_prazo)
