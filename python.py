notas = [7.5, 8.0, 6.0, 9.5, 5.5, 8.5, 7.0, 9.0, 6.5, 8.0]
nomes = ['Carlos', 'Ana', 'Bruno', 'Ana', 'Diego', 'Ana', 'Bruno']

media = sum(notas) / len(notas)
print(f"Media: {media:.2f}")

print('Maior:', max(notas), 'Menor:', min(notas))
print('Acima da média:', sum(1 for n in notas if n > media))

print("'Ana' aparece:", nomes.count('Ana'))
print("Primeiro 'Bruno' no índice:", nomes.index('Bruno'))

nomes_unicos = []
for n in nomes:
    if n not in nomes_unicos:
        nomes_unicos.append(n)
print('Nomes únicos:', nomes_unicos)