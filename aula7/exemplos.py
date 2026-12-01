# Uma variável por estado

estado1 = "Rio de Janeiro"
estado2 = "São Paulo"
estado3 = "Minas Gerais"

# print(estado1, estado2, estado3)


# Com uma lista: uma variável que guarda todos

brasil = ["Rio de Janeiro", "São Paulo", "Minas Gerais", "Espírito Santo"]
print(brasil)
print(f"Quantidade de estados na lista: {len(brasil)}")

#Percorrer a lista com o for

for estado in brasil: 
    print(f"- {estado}")