turma = [
    ['Alice', 8.0, 7.5, 9.0],
    ['Bruno', 6.5, 7.0, 8.0],
    ['Carla', 9.5, 9.0, 9.5],
    ['Diego', 5.0, 6.0, 5.5],
    ['Elena', 7.0, 8.5, 7.5]
]

medias = []
for aluno in turma:
    nome = aluno[0]
    media = sum(aluno[1:]) / 3
    medias.append((nome, media))
    print(f"{nome}: {media:.2f}")

top = max(medias, key=lambda x: x[1])
print("\nTop:", top[0], f"{top[1]:.2f}")

aprovados = [n for n, m in medias if m >= 6.0]
reprovados = [n for n, m in medias if m < 6.0]
print("Aprovados:", aprovados)
print("Reprovados:", reprovados)

media_geral = sum(m for _, m in medias) / len(medias)
print("Media geral:", f"{media_geral:.2f}")

turma.append(['Felipe', 8.0, 7.5, 8.5])
ranking = sorted([(a[0], sum(a[1:]) / 3) for a in turma], key=lambda x: x[1], reverse=True)
print("\nRanking:")
for i, (n, m) in enumerate(ranking, 1):
    print(i, n, f"{m:.2f}")