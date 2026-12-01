# GABARITO - Atividade 1: Média de 5 estudantes, guardando os dados

QTD_ESTUDANTES = 5
turma = []                                   # lista de dicionários

for i in range(1, QTD_ESTUDANTES + 1):
    print(f"\n--- Estudante {i} de {QTD_ESTUDANTES} ---")
    nome = input("Nome: ")
    notas = []                               # lista com as 4 notas
    for n in range(1, 5):
        notas.append(float(input(f"Nota {n}: ")))

    media = sum(notas) / len(notas)
    if media > 7:
        situacao = "Aprovado"
    elif media >= 5:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"

    turma.append({"nome": nome, "notas": notas,
                  "media": media, "situacao": situacao})

# --- Relatório (os dados estão guardados!) -------------------
print("\n===== RELATÓRIO DA TURMA =====")
soma_medias = 0
melhor = turma[0]
for estudante in turma:
    print(f"{estudante['nome']:<12} média {estudante['media']:.1f}  {estudante['situacao']}")
    soma_medias += estudante["media"]
    if estudante["media"] > melhor["media"]:
        melhor = estudante

print(f"\nMédia da turma: {soma_medias / len(turma):.1f}")
print(f"Maior média: {melhor['nome']} ({melhor['media']:.1f})")
