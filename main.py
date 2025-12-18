# Função que cria e define os valores dos elementos da matriz apos receber o numero de linhas e colunas:
# Patch futuro que permite definir o valor da matriz sem ter a necessidade de abrir o terminal para preencher os valores
import os, json

'''def salvar_arq():
    lista_de_variaveis_para_ignorar = ['globals()', 'amots_matriz']
    dicionario = {}
    for e, r in globals().items():
        if not e.startswith("__") and e not in lista_de_variaveis_para_ignorar:
            if isinstance(r, list):
                if any(isinstance(e, list) for e in r):
                    dicionario[e] = globals()[e]
    with open('fixo.json', 'w', encoding='utf-8') as f:
        json.dump(dicionario, f, indent=4, ensure_ascii=False)
def ler_arq():
    with open('fixo.json', 'r', encoding='utf-8') as f:
        Adicioanar_ao_globals = json.load(f)
    for i in Adicioanar_ao_globals.ite'''
def terminal_clear_limpar():
    os.system('cls' if os.name == "nt" else 'clear')
def matriz_cria():
    try:
        nome = str(input("Digite o nome que sera dado a essa nova matriz:    "))
        colunas = int(input("Digite a quantidade de colunas que sera dado a essa nova matriz:     "))
        linhas = int(input("Digite a quantidade de linhas que essa dado a essa nova matriz:     "))
        matriz_de_retorno = []  # Matriz de retorno do programa
        contador = 0  # Varivel simples para repetição
        while (contador < linhas):                                      # | Repetição while simples e eficiente, que retorna erro caso seja passado um valor negativo
            matriz_temporaria = [float(i) for i in input().split()]  # | Entretanto ao mudar o sistema para uma versão tolerante a erros  usar um loop for
            if len(matriz_temporaria) < colunas:                        # |
                string_dos_zeros_para_adicionar_na_linha = "0 " * (colunas - len(matriz_temporaria))
                zeros_em_lista_para_adicionar_na_linha = [float(i) for i in string_dos_zeros_para_adicionar_na_linha.split()]
                matriz_temporaria.extend(zeros_em_lista_para_adicionar_na_linha)
                matriz_de_retorno.append(matriz_temporaria.copy())
            elif len(matriz_temporaria) > colunas:
                del matriz_temporaria[colunas:]
                matriz_de_retorno.append(matriz_temporaria.copy())
            else:
                matriz_de_retorno.append(matriz_temporaria.copy())
            contador += 1
        globals()[nome] = matriz_de_retorno

        matriz_amost(nome)

        return nome
    except Exception as e:
        print(f"Houve algum erro, se atente aos textos e responda o programa de forma adequada:\nErro --> {e}")   
    


# Função que compara dus matrizes a partir do tamanho de cada uma e do primeiro elemento da mesma:
# Patch futuro para permitir uma analise mais segura e viavel para analisar multiplas matrizes feitas ou não nesse sistema.
def matriz_comp(a, b):
    colunas_em_a = len(a[0])
    colunas_em_b = len(b[0])
    if len(a) != len(b):  # Verifica se a quantidade de linhas em a e b são as mesmas
        return False
    else:
        if (colunas_em_a != colunas_em_b):  # Verica se a quantidade de colunas em a e b são as mesmas
            return False
        else:
            return True

 
# Função que soma duas matrizes, percorendo cada elemento da mesma e subtraindo um por um:
# Patch futuro para permitir a soma de multiplas matrizes de formas eficiente e toleravel a erros e matrizes não feitas nesse sistema
def matriz_soma():
    terminal_clear_limpar()
    amots_matriz()
    matriz1 = input("Digite o nome completo da matriz que voce quer somar:\t")
    matriz2 = input("Digite o nome completo da segunda matriz que voce quer somar:\t")
    nome = str(matriz1)+"+"+str(matriz2)
    a = globals()[matriz1]
    b = globals()[matriz2]
    matriz_de_retorno = []  # Matriz de retorno do programa
    matriz_temporaria = []  # Matriz temporaria que ira armazenar os valores de cada linha, antes de adicionarmos a matriz_de_retorno
    if matriz_comp(a, b):   # Condicinal para saber se as matrizes tem tamanho igual, para efetuar a soma das mesmas
        linhas_em_a_b = len(a)                  # |
        colunas_em_a_b = len(a[0])              # |Algoritmo simples para retornar cada localização possivel de cada item nas matrizes
        for y in range(0, linhas_em_a_b):       # |
            for x in range(0, colunas_em_a_b):  # |
                matriz_temporaria.append(a[y][x] + b[y][x])  # Soma cada elemento de cada uma das matrizes
            matriz_de_retorno.append(matriz_temporaria.copy())  # Adiciona a matriz_temporaria(que armazena por sua vez a linha y+1) na matriz_de_retorno
            matriz_temporaria.clear()  # Limpa a matriz_temporaria para uma nova repetição
        globals()[nome] = matriz_de_retorno
        terminal_clear_limpar()
        matriz_amost(nome)                                # Amostra o resultado da operação
    else:             # |
        print("Estas duas matrizes não podem ser somadas.\n")
        return False  # | Faz parte da condicinal, retornando False caso as duas matrizes se difiram em tamanho


# Função que subtrai duas matrizes, percorendo cada elemento da mesma e subtraindo um por um:
# Patch futuro para permitir a subtração de multiplas matrizes de forma eficiente e toleravel  a erros e matrizes nao feitas nesse sistema
def matriz_subt():
    terminal_clear_limpar()
    amots_matriz()
    matriz1 = input("Digite o nome completo da matriz que voce quer subtrair:\t")
    matriz2 = input("Digite o nome completo da segunda matriz que voce quer subtrair:\t")
    nome = str(matriz1)+"-"+str(matriz2)
    a = globals()[matriz1]
    b = globals()[matriz2]
    matriz_de_retorno = []  # Matriz de retorno do programa
    matriz_temporaria = []  # Matriz temporaria que ira armazenar os valores de cada linha, antes de adicionarmos a matriz_de_retorno
    if matriz_comp(a, b):   # Condicinal para saber se as matrizes tem tamanho igual, para efetuar a subtração das mesmas
        linhas_em_a_b = len(a)                  # |
        colunas_em_a_b = len(a[0])              # |Algoritmo simples para retornar cada localização possivel de cada item nas matrizes
        for y in range(0, linhas_em_a_b):       # |
            for x in range(0, colunas_em_a_b):  # |
                matriz_temporaria.append(a[y][x] - b[y][x])     # Subtrai cad elemento de cada uma das matrizes
            matriz_de_retorno.append(matriz_temporaria.copy())  # Adiciona a matriz_temporaria(que armazena por usa vez alinha y+1) na matriz_de_retorno
            matriz_temporaria.clear()                           # Limpa a matriz_temporaria para uma nova repetição
        globals()[nome] = matriz_de_retorno
        terminal_clear_limpar()
        matriz_amost(nome)                                # Amostra o resultado da operação
    else:             # |
        return False  # |Faz parte da condicinal, retornando False caso as duas matrizes se difiram em tamanho


# Função simples para amostrar/printar uma matriz de forma agradavel para leitura
def matriz_amost(nome):
    if nome == None or nome not in globals():
        print("Por alguma circunstancia uma matriz não requisitada não foi encontrada")
        return
    matriz = globals()[nome]
    print(f"\n\n{nome}\n---------", end="\n    ")
    for i in range(1, len(matriz)+1):
        if i != len(matriz):
                print(i, end="    ")
        elif i == len(matriz):
            print(i)
    for i in range(len(matriz)):
        print(i+1, end=" ")
        matriz_i = matriz[i]
        for z in range(len(matriz_i)):
            define_matrix = matriz[i][z]
            if z == len(matriz_i)-1:
                print(f"{define_matrix:.2f}" )
            else:
                print(f"{define_matrix:.2f}", end=" " )
# Função que amostra todas as matrizes criadas ate o momento
def amots_matriz():
    lista_de_variaveis_para_ignorar = ['globals()', 'amots_matriz']
    for e, r in globals().items():
        if not e.startswith("__") and e not in lista_de_variaveis_para_ignorar:
            if isinstance(r, list):
                if any(isinstance(e, list) for e in r):
                    matriz_amost(e)
# Função para adionar, remover e ou alterar uma linha, coluna de uma determinada matriz 2d
def matriz_altr():
    amots_matriz()
    a = int(input("Digite 1 pra adicionar, 2 para remover e 3 para alterar as coisas, coloque na frente do mesmo digito 1 para linha, 2 para colunas e 3 para items. \n Digite 111 para voltar para a interface de operaçoes, 000 para limpra a tela e 999 para fechar o programa:\n"))
    if a == 11:
        definir_matriz = input("Digite qual vai ser a matriz a ser alterada, digite cada caractere da mesma:\n")
        matriz = globals()[definir_matriz]
        matriz_amost(matriz)
        try:
            matriz_temporaria = [float(i) for i in input().split()]
            if len(matriz_temporaria) != len(matriz[0]):
                matriz_altr()
            globals()[definir_matriz] = matriz.append(matriz_temporaria.copy())
        except Exception as e:
            print(f"Houve algum erro, se atente aos textos e responda o programa de forma adequada:\nErro --> {e}")
    elif a == 12:
        try:
            definir_matriz = input("Digite qual vai ser a matriz a ser alterada, digite cada caractere da mesma:\n")
            matriz = globals()[definir_matriz]
            matriz_amost(matriz)
            matriz_temporaria = [float(i) for i in input().split()]
            if len(matriz_temporaria) != len(matriz):
                matriz_altr()
            for i, z in enumerate(matriz_temporaria):
                matriz[i].append(z)
            globals()[definir_matriz] = matriz_temporaria
        except Exception as e:
            print(f"Houve algum erro, se atente aos textos e responda o programa de forma adequada:\nErro --> {e}")
    elif a == 21:
        try:
            definir_matriz = input("Digite qual vai ser a matriz a ser alterada, digite cada caractere da mesma:\n")
            matriz_temporaria = globals()[definir_matriz]
            matriz_amost(matriz_temporaria)
            print("Qual sera a linha a ser retirada:\n")
            indice_y_remove = int(input("Digite o valor que esse item tera depois:\n"))
            matriz_temporaria.pop(indice_y_remove)
            globals()[definir_matriz] = matriz_temporaria
        except Exception as e:
            print(f"Houve algum erro, se atente aos textos e responda o programa de forma adequada:\nErro --> {e}")
    elif a == 22:
        try:
            definir_matriz = input("Digite qual vai ser a matriz a ser alterada, digite cada caractere da mesma:\n")
            matriz_temporaria = globals()[definir_matriz]
            matriz_amost(matriz_temporaria) 
            indice_x_remove = int(input("Digite a coluna que sera retirada:\n")) - 1
            for i in range(len(matriz_temporaria)):
                matriz_temporaria[i].pop(indice_x_remove)
            globals()[definir_matriz] = matriz_temporaria
        except Exception as e:
            print(f"Houve algum erro, se atente aos textos e responda o programa de forma adequada:\nErro --> {e}")
    elif a == 23:
        try:
            definir_matriz = input("Digite qual vai ser a matriz a ser alterada, digite cada caractere da mesma:\n")
            matriz_temporaria = globals()[definir_matriz]
            matriz_amost(matriz_temporaria)
            indice_y_remove = int(input("Qual sera a linha do item a ser retirado:\n"))
            indice_x_remove = int(input("Qual sera a coluna do item a ser retirado:\n"))
            matriz_temporaria[indice_y_remove].pop(indice_x_remove)
            matriz_temporaria[indice_y_remove].insert(indice_x_remove, 0.00)
            globals()[definir_matriz] = matriz_temporaria
        except Exception as e:
            print(f"Houve algum erro, se atente aos textos e responda o programa de forma adequada:\nErro --> {e}")
    elif a == 32:
        try:
            definir_matriz = input("Digite qual vai ser a matriz a ser alterada, digite cada caractere da mesma:\n")
            matriz_temporaria = globals()[definir_matriz]
            matriz_amost(matriz_temporaria)
            indice_x_alterar = int(input("Qual sera a coluna do item a ser alterada:\n")) - 1
            print(f"Digite os novos valores para esta coluna, respectivamente de cima para baixo:\nSão um total de {len(matriz_temporaria)} elementos na coluna:")
            elementos = [float(i) for i in input().split()]
            print("Para fins de manter as matrizes mais formalizadas, qualquer valor adicional passado sera adionado em novas linhas zeradas.")
            if len(elementos) > len(matriz_temporaria):
                string_de_zeros_para_adicionar_linhas = "0" * (len(matriz_temporaria[0]))
                diferença_de_elementos_no_eixo_y = len(elementos) - len(matriz_temporaria)
                for i in range(diferença_de_elementos_no_eixo_y):
                    lista_de_zeros_para_completar_as_linhas = [float(i) for i in string_de_zeros_para_adicionar_linhas.split()]
                    matriz_temporaria.extend(lista_de_zeros_para_completar_as_linhas.copy())
                for i in range(matriz_temporaria):
                    matriz_temporaria[i].pop(indice_x_alterar)
                    elemento_temporario = elementos
                    matriz_temporaria[i].insert(indice_x_alterar, elemento_temporario)
                globals()[definir_matriz] = matriz_temporaria
            if len(elementos) < len(matriz_temporaria):
                string_de_zeros_para_completar_as_linhas = "0" * (len(matriz_temporaria) - len(elementos))
                lista_de_zeros_para_completar_as_linhas = [float(i) for i in string_de_zeros_para_completar_as_linhas.split()]
                elementos.extend(lista_de_zeros_para_completar_as_linhas.copy())
                for i in range(matriz_temporaria):
                    matriz_temporaria[i].pop(indice_x_alterar)
                    elemento_temporario = elementos
                    matriz_temporaria[i].insert(indice_x_alterar, elemento_temporario)
            if len(elementos) == len(matriz_temporaria):
                for i in range(matriz_temporaria):
                    matriz_temporaria[i].pop(indice_x_alterar)
                    elemento_temporario = elementos
                    matriz_temporaria[i].insert(indice_x_alterar, elemento_temporario)
            globals()[definir_matriz] = matriz_temporaria
        except Exception as e:
            print(f"Houve algum erro, se atente aos textos e responda o programa de forma adequada:\nErro --> {e}")
    elif a == 31:
        try:
            definir_matriz = input("Digite qual vai ser a matriz a ser alterada, digite cada caractere da mesma:\n")
            matriz_temporaria = globals()[definir_matriz]
            matriz_amost(matriz_temporaria)
            indice_y_alterar = int(input("Qual sera a linha do item a ser alterada:\n")) - 1
            print(f"Digite os novos valores para esta linha, respectivamente da esquerda para a direita:\nSão um total de {len(matriz_temporaria[0])} elementos na linha:")
            elementos = [float(i) for i in input().split()]
            print("Para fins de manter as matrizes mais formalizadas, qualquer valor adicional passado sera adionado em novas colunas zeradas.")
            matriz_temporaria_tamanho_em_y = len(matriz_temporaria)
            elementos_tamanho = len(elementos)
            if len(elementos) < len(matriz_temporaria[0]):
                string_de_zeros_para_completar_elementos = "0" * (len(matriz_temporaria[0]) - elementos_tamanho)
                lista_de_zeros_para_completar_elementos = [float(i) for i in string_de_zeros_para_completar_elementos.split()]
                elementos.extend(lista_de_zeros_para_completar_elementos.copy())
                del matriz_temporaria[indice_y_alterar]
                matriz_temporaria.insert(indice_y_alterar, elementos)
            elif len(elementos) == len(matriz_temporaria[0]):
                del matriz_temporaria[indice_y_alterar]
                matriz_temporaria.insert(indice_y_alterar, elementos)
            elif len(elementos) > len(matriz_temporaria[0]):
                string_de_zeros_para_completar_as_linhas = "0" * (len(elementos) - matriz_temporaria_tamanho_em_y)
                lista_de_zeros_para_completar_as_linhas = [float(i) for i in string_de_zeros_para_completar_as_linhas.split()] 
                for i in range(matriz_temporaria_tamanho_em_y):
                    matriz_temporaria[i].extend(lista_de_zeros_para_completar_as_linhas)
                del matriz_temporaria[indice_y_alterar]
                matriz_temporaria.insert(indice_y_alterar, elementos)
            globals()[definir_matriz] = matriz_temporaria
        except Exception as e:
            print(f"Houve algum erro, se atente aos textos e responda o programa de forma adequada:\nErro --> {e}")
    elif a == 33:
        try:
            definir_matriz = input("Digite qual vai ser a matriz a ser alterada, digite cada caractere da mesma:\n")
            matriz_temporaria = globals()[definir_matriz]
            matriz_amost(matriz_temporaria)
            indice_y_alterar = int(input("Qual sera a linha do item a ser alterado:\n"))
            indice_x_alterar = int(input("Qual sera a coluna do item a ser alterada:\n"))
            elemento_valor_novo = float(input("Digite o novo v alor para este elemento"))
            matriz_temporaria[indice_y_alterar][indice_x_alterar] = elemento_valor_novo
            globals()[definir_matriz] = matriz_temporaria
        except Exception as e:
            print(f"Houve algum erro, se atente aos textos e responda o programa de forma adequada:\nErro --> {e}")
    elif a == 000:
        terminal_clear_limpar()
        print("Terminal limpo")
    elif a == 999:
        print("Fim do programa")
        exit()
    elif a == 111:
        terminal_clear_limpar()
        print("Voltando para a interface:")


    else:
        print("Voçe excutou o programa de forma inadequada.\n")
        interface()
        ''' 
        try:
            definir_matriz = input("Digite qual vai ser a matriz a ser alterada, digite cada caractere da mesma:")
            matriz_amost(definir_matriz)
            x = int(input("Digite a coluna do item:\n"))
            y = int(input("Digite a linha do item:\n"))
            valor_substituição = float(input("Digite o valor que esse item tera depois:\n"))
            matriz_temporaria = globals()[definir_matriz]
            matriz_temporaria[y][x] = valor_substituição
            globals()[definir_matriz] = matriz_temporaria
            matriz_amost(matriz_temporaria)
        except Exception as e:
            print(f"Houve algum erro, se atente aos textos e responda o programa de forma adequada:\nErro --> {e}")
        '''
def marca_interface():
    try:
        terminal_clear_limpar()
        print("Digite --> 000 nessa aba para limpar a tela")
        uy = int(input("Digite o numero corespondente a operação \n \t 1. Soma de duas matrizes \n \t 2. Subtração de duas matrizes \n \t 3. Comparaçõa de duas matrizes\n \t 4.Edição das matrizes existentes\n\n\t"))
        if uy == 1:
            matriz_soma()
            k = input("Deseja continuar a realizar as operações: Sim(y)/Não(n)\n")
            if k == "y":
                marca_interface()
        elif uy == 2:
            matriz_subt()
            k = input("Deseja continuar a realizar as operações: Sim(y)/Não(n)\n")
            if k == "y":
                marca_interface()
        elif uy == 3:
            matriz1 = input("Digite o nome completo da matriz que voce quer comparar")
            matriz2 = input("Digite o nome completo da segunda matriz que voce quer comparar")
            a = globals()[matriz1]
            b = globals()[matriz2]
            if matriz_comp(a, b) == True:
                print("As matrizes podem ser somadas e subtraidas")
                k = input("Deseja continuar a realizar as operações: Sim(y)/Não(n)\n")
                if k == "y":
                    marca_interface()
            else:
                print("As matrizes não podem ser somadas e nem subtraidas")
                k = input("Deseja continuar a realizar as operações: Sim(y)/Não(n)\n")
                if k == "y":
                    marca_interface()
        elif uy == 4:
            matriz_altr()
        elif uy == 000:
            terminal_clear_limpar()
            marca_interface()
        elif uy == 999:
            exit()
        else:
            print("Digite um numero/opção valida:\n")
            marca_interface()
    except Exception as e:
        print(f"Houve algum erro, se atente aos textos e responda o programa de forma adequada:\nErro --> {e}")
def interface():
    try:
        print("Crie as suas matrizes:\n")
        print("Escreva cada linha de cada matriz, separando-as por Enter as linhas e os elementos por espaço")  
        while True:
            r = input("Deseja sair desta parte de criar as matrizes: Sim(y)/Não(n):\n")
            if r == "y":
                marca_interface()
            else:
                matriz_cria()
    except Exception as e:
        print(f"Houve algum erro, se atente aos textos e responda o programa de forma adequada:\nErro --> {e}")

interface()
