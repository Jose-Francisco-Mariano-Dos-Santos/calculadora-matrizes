def matrix_c(a, b, c):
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
        else:
            n.append(p.copy())
