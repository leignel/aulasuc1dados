# Lista: coleção ORDENADA e que PODE MUDAR (mutável).
# Cada item tem uma posição (índice) que começa em 0.

frutas = ["maça", "banana", "uva"]


#-----Acesso a lista: -------
# print(frutas[0]) #maça (ordem crescente)
# print(frutas[-1]) #uva (ordem decrescente)
# print(len(frutas)) #quantidade da lista

#-----Alteração da lista: -------
frutas[1] = "manga"
# print(frutas)

#-----INCLUSÃO -------
frutas.append("kiwi")
frutas.insert(0, "abacaxi")
# print(frutas)

#-----REMOÇÃO -------
frutas.remove("uva")
ultima = frutas.pop()
del frutas[0]
print(frutas, "| removida com pop: ", ultima)

#------- Procurar valor --------
if "kiwi" in frutas:
    print("Tem kiwi na lista!")
else:
    print("Fruta não encontrada!")


