palavras = ['python', 'lista', 'programação', 'código', 'loop', 'função']
numeros = list(range(1, 21))

quadrados = [x**2 for x in range(1, 11)]
print('Quadrados:', quadrados)

pares = [x for x in numeros if x % 2 == 0]
print('Pares:', pares)

tamanhos = [len(p) for p in palavras]
print('Tamanhos:', tamanhos)

grandes = [p.upper() for p in palavras if len(p) > 5]
print('Grandes:', grandes)

tuplas = [(x, x**2) for x in range(1, 6)]
print('Tuplas:', tuplas)