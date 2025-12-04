l_aluno = []
l_responsavel = []
l_idade = []
l_CPF = []
l_telefone = []
registros = 0


"""Comandos descartados:"""

"""nasc = str(input("Digite a data de nascimento do aluno sem caractere especial (Exemplo: 0510): "))
    while len(nasc) != 4: #Data de nascimento contém 4 caracteres, sem contar os especiais e o ano
        print("Data de nascimento inválida, tente novamente:")
        nasc = str(input("Digite a data de nascimento do aluno sem caractere especial (Exemplo: 0510): "))
        Esse comando era do cadastro_alunos"""
"""l_data.append(nasc)"""
"""l_data = []"""
#esse 2 também


def menu():
    print("------------------------- Sistema Acadêmico -------------------------")
    print("")
    print("Olá, bem vindo!")
    print("")
    print("Caso queira sair, digite 0")
    print("")
    print("Caso queira cadastrar alguma coisa, digite 1")
    print("")
    print("Caso queira ver a situação da diciplina, digite 2")
    print("")
    print("Caso queira ver a situação do estudante, digite 3")
    print("")
    print("Caso queira verificar as informações, digite 4")
    print("")
    opção = int(input("Digite aqui: "))
    while opção != 1 and opção != 2 and opção != 3 and opção != 4:
        opção = int(input("Erro, tente novamente: "))
    if opção == 0:
        print("tchau, até a próxima!")
    elif opção == 1:
        cadastro()



def cadastro_aluno():
    print("------------------------- CADASTRO DO ALUNO -------------------------")
    print("")

    nome = str(input("Digite o nome do aluno (três caracteres no mínimo): "))
    while len(nome) < 3: #O menor nome brasileiro tem 3 caracteres
        print("Número de caracteres inválido, tente novamente:")
        nome = str(input("Digite o nome do aluno: "))
    print ("")

    responsavel = str(input("Digite o nome de um responsável do aluno: "))
    while len(responsavel) < 3: #mesmo caso do nome
        print("Número de caracteres inválido, tente novamente:")
        responsavel = str(input("Digite o nome de um responsável do aluno: "))
    print("")

    idade = int(input("Digite a idade do aluno : "))
    while idade < 13 or idade > 75: #Idade máxima e mínima que pode ter um aluno do IFES
        print("Idade inválida, tente novamente:")
        idade = int(input("Digite a idade do aluno: "))
    print("")


    CPF = str(input("Digite o CPF sem caractere especial (Exemplo: 12345678901): "))
    while len(CPF) != 11: #O CPF contém 11 digitos, sem contar os caracteres especiais
        print("CPF inválido, tente novamente:")
        CPF = str(input("Digite o CPF sem caractere especial (Exemplo: 12345678901): "))
    print("")

    telefone = str(input("Digite o número de telefone do aluno sem algum caractere especial (Exemplo: 27988992784): "))
    while len(telefone) != 11: #O número de telefone contém 9 digitos, sem contar o DDD do estado
        print("Número de telefone errado, tente novamente:")
        telefone = str(input("Digite o número de telefone do aluno sem algum caractere especial (Exemplo: 27988992784): "))

    l_aluno.append(nome)
    l_responsavel.append(responsavel)
    l_idade.append(idade)
    l_CPF.append(CPF)
    l_telefone.append(telefone)
    registros = registros + 1
    #cadastro()
    registro_alunos()
    """O sistema vai registrar o nome do aluno, nome do responsavel, idade, CPF e o n° de telefone"""


def cadastro_diciplina():
    print("------------------------- CADASTRO DE DICIPLINAS -------------------------")
    

def registro_alunos():
    print("------------------------- REGISTROS DE ALUNOS -------------------------")
    for i in range (registros):
        nome_aluno = l_aluno[i]
        print("Digite %d para saber a situação de %s"%(i+1),nome_aluno)


def cadastro_notas():
    print("------------------------- CADASTRO DE NOTAS -------------------------")
    print("")
    print("Bem vindo à aba de cadastro de notas")



def cadastro():
    print("------------------------- CADASTRO -------------------------")
    print("")
    print("Bem vindo à aba de cadastros!")
    print("")
    print("Observe as opções a seguir:")
    print("")
    print("Digite 0 para voltar para o menu")
    print("")
    print("Digite 1 para cadastrar um aluno")
    print("")
    print("Digite 2 para cadastrar uma diciplina")
    print("")
    print("Digite 3 para cadastrar as notas")
    print("")
    opção_cadastro = int(input("Digite a opção que queira: "))
    while opção_cadastro != 0 and opção_cadastro != 1 and opção_cadastro != 2 and opção_cadastro != 3 and opção_cadastro != 4:
        opção_cadastro = int(input("Erro, tente novamente: "))
    if opção_cadastro == 0:
        menu()
    elif opção_cadastro == 1:
        cadastro_aluno()
    elif opção_cadastro == 2:
        cadastro_diciplina()

    
    

menu()