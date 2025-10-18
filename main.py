def matrix_cria(a, b):
    n=[]
    for yindex in range(a):
        p=[float(q) for q in input().split(" ")]
        if len(p) < b:
            poi="0"*(b-len(p))
            k=[float(w) for o in poi]
            p.append(k.copy())
            n.append(p.copy())
        elif len(p) > b:
            for uy in rangei(len(p), b):
                del p[uy]
                n.append(p.copy())
        else:
            n.append(p.copy())
    return n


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


def matrix_soma(a, b):
    n=[]
    p=[]
    if matrix_comp(a, b):
        y_tam = len(a) + 1
        x_tam = len(a[0]) + 1
        for z in range(0, y_tam):
            for x in range(0, x_tam):
                p.append(a[z][x]+b[z][x])
            n.append(p.copy())
        return n
    else:
        return False


def matrix_subt():
    n=[]
    p=[]
    if matrix_comp(a, b):
        y_tam = len(s) + 1
        x_tam = len(a[0] + 1)
        for z in range(0, y_tam):
            for x in range(0, x_tam):
                p.append(a[z][x] - b[z][x])
            n.append(p.copy())
        return n
    elese:
        return


