# comando de repetir
# while == enquanto

idade = 17

while idade <18:
    print ("voce é menor de idade")
    # tatica do incremento
    
    idade = idade + 1

pergunta = input('digite Sim para sair')
# o simbolo != quer dizer diferente ou negar
while pergunta != "Sim":
    pergunta = input("voce digitou errado, digite mais uma vez")
    break
# comando break faz o sistema parar também 

# conerter tudo para minusculo 

palavra = input("digite uma palavra tudo em maisculo")

print(palavra.lower())
# o comando lowe () deixa todo o conteudo da variavel minusculo

palavra2 = input("Para finalizar o sistema digite sair ou finalizar")

while palavra2.lower() == "sair" or palavra2.lower() == "finalizar" :
    print ("sistema finalizado")

print ('voce digitou errado,mas acabou o exemplo')
  