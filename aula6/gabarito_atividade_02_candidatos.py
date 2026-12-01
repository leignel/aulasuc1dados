# GABARITO - Atividade 2: Candidatos, guardando os dados
from datetime import date

QTD_CANDIDATOS = 5
IDADE_MINIMA = 18

hoje = date.today()
candidatos = []          # LISTA de candidatos aceitos
recusados = 0

for i in range(1, QTD_CANDIDATOS + 1):
    print(f"\n--- Candidato {i} de {QTD_CANDIDATOS} ---")
    nome = input("Nome: ")
    print("Data de nascimento:")
    dia = int(input("  Dia: "))
    mes = int(input("  Mês: "))
    while mes < 1 or mes > 12:
        print("  Mês inválido!")
        mes = int(input("  Mês: "))
    ano = int(input("  Ano: "))
    nascimento = (dia, mes, ano)                 # TUPLA

    idade = hoje.year - ano
    if hoje.month < mes or (hoje.month == mes and hoje.day < dia):
        idade -= 1

    if idade < IDADE_MINIMA:
        print(f"{nome} tem {idade} anos: menores de {IDADE_MINIMA} não podem participar.")
        recusados += 1
        continue

    candidato = {                                # DICIONÁRIO
        "nome": nome,
        "nascimento": nascimento,
        "idade": idade,
        "telefone": input("Telefone: "),
        "email": input("E-mail: "),
        "formacao": input("Formação acadêmica: "),
    }
    candidatos.append(candidato)
    print("Candidatura registrada!")

# --- Relatório ------------------------------------------------
print("\n===== CANDIDATOS ACEITOS =====")
for numero, c in enumerate(candidatos, start=1):
    d, m, a = c["nascimento"]
    print(f"\n{numero}. {c['nome']} ({c['idade']} anos)")
    print(f"   Nascimento: {d:02d}/{m:02d}/{a}")
    print(f"   Telefone: {c['telefone']} | E-mail: {c['email']}")
    print(f"   Formação: {c['formacao']}")

print(f"\nAceitos: {len(candidatos)} | Recusados: {recusados}")

formacoes = set()                                # SET
for c in candidatos:
    formacoes.add(c["formacao"])
print(f"Formações diferentes: {', '.join(sorted(formacoes)) if formacoes else 'nenhuma'}")
