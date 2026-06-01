frutas = ['maçã', 'banana', 'laranja', 'uva', 'melancia']
numeros = [10, 25, 3, 47, 8, 15, 30]

print('Primeiro:', frutas[0], 'Último:', frutas[-1])

frutas.append('morango')
frutas.insert(2, 'kiwi')
print('Frutas:', frutas)

frutas.remove('banana')
print('Sem banana:', frutas)

print('>15:')
for n in numeros:
    if n > 15:
        print(n)

print('Crescente:', sorted(numeros))
print('Decrescente:', sorted(numeros, reverse=True))
print('Original:', numeros)