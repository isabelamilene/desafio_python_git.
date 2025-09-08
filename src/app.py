nome=input('Qual é seu nome?' )
idade = int(input('Qual é sua idade?' ))
programacao = input ('Qual sua linguagem de programação favorita?' )
print (f"meu nome: {nome}\nminha idade: {idade}\nLinguagem favorita: {programacao}")
ano_atual = int(input('em que ano estamos?'))
ano_nascimento = (ano_atual-idade)
print (f"ano_atual: {ano_atual} - idade {idade} = ano nascimento {ano_nascimento}")
mensagem = f""" 
Olá {nome}!
Estamos em {ano_atual}.\n Você nasceu em {ano_nascimento} , e tem {idade} anos.
"""
print(mensagem)
