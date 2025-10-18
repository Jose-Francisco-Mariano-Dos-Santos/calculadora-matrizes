# Função que cria e define os valores dos elementos da matriz apos receber o numero de linhas e colunas:
# Patch futuro que permite definir o valor da matriz sem ter a necessidade de abrir o terminal para preencher os valores
def matrix_cria(a, b):
    n=[]
    for i in range(a):
        p=[float(q) for q in input().split(" ")]
        if len(p) < b:
            poi="0"*(b-len(p))
            k=[float(o) for o in poi]
            p.extend(k.copy())
            n.append(p.copy())
        elif len(p) > b:
            for i in range(len(p), b):
                del p[i]
                n.append(p.copy())
        else:
            n.append(p.copy())
    return n

# Função que compara dus matrizes a partir do tamanho de cada uma e do primeiro elemento da mesma:
# Patch futuro para permitir uma analise mais segura e viavel para analisar multiplas matrizes feitas ou não nesse sistema.
def matrix_comp(a, b):
    poa=len(a[0])
    pob=len(b[0])
    if len(a) != len(b):
        return False
    else:
        if poa != pob:
            return False
        else:
            return True

# Função que soma duas matrizes, percorendo cada elemento da mesma e subtraindo um por um:
# Patch futuro para permitir a soma de multiplas matrizes de formas eficiente e toleravel a erros e matrizes não feitas nesse sistema
def matrix_soma(a, b):
    matriz_de_retorno=[] # Matriz de matriz-de-retorno do programa
    matriz_temporaria=[] # Matriz temporaria que ira armazenar os valores de cada linha, antes de adicionarmos a matriz-de-retorno
    if matrix_comp(a, b):             # Condicinal para saber se as matrizes tem tamanho igual, para efetuar a soma das mesmas
        linhas_em_a_b  = len(a)                #|
        colunas_em_a_b = len(a[0])             #|Algoritmo simples para retornar a localização possivel de cada item nas matrizes
        for y in range(0, linhas_em_a_b):      #|
            for x in range(0, colunas_em_a_b): #|
                matriz_temporaria.append(a[y][x]+b[y][x])      # Soma cada elemento de cada uma das matrizes
            matriz_de_retorno.append(matriz_temporaria.copy()) # Adiciona a matriz_temporaria(que armazena por sua vez a linha y+1) na matriz-de-retorno
            matriz_temporaria.clear()                          # Limpa a matriz_temporaria para uma nova repetição
        return matriz_de_retorno                               # Retornar a matriz-de-retorno
    else:               #|
        return False    #| Fazem parte da condicinal, retornando False caso as duas se difiram

def matrix_subt(a, b):
    n=[]
    p=[]
    if matrix_comp(a, b):
        y_tam = len(a)
        x_tam = len(a[0])
        for z in range(0, y_tam):
            for x in range(0, x_tam):
                p.append(a[z][x]-b[z][x])
            n.append(p.copy())
            p.clear()
        return n
    else:
        return False

