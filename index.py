#pogleda ali je stevilo pravilno postavljeno glede na pravila sodokuja
def cePrav(mat, st, pozicija):
    # gleda vrstico
    for i in range(len(mat[0])):
        if mat[pozicija[0]][i] == st and pozicija[1] != i:
            return False
    # gleda stolpec
    for i in range(len(mat)):
        if mat[i][pozicija[1]] == st and pozicija[0] != i:
            return False
    # gleda 3x3 kvadrat
    x = pozicija[0] // 3
    y = pozicija[1] // 3
    for i in range(x*3, x*3+3):
        for j in range(y*3, y*3+3):
            if mat[i][j] == st and (i, j) != pozicija:
                return False
    return True

#preveri če je matrika prazna, če je vrne njeno pozicijo, če ni vrne None
def cePrazno(mat):
    for i in range(len(mat)):
        for j in range(len(mat[0])):
            if mat[i][j] == 0:
                return (i, j)
    return None

#glavna funkcija, ki kliče ostale funkcije
def sodoku(mat):
    if not cePrazno(mat):
        return True
    else:
        x, y = cePrazno(mat)
    for i in range(1, 10):
        if cePrav(mat, i, (x, y)):
            mat[x][y] = i

            if sodoku(mat):
                return True
            mat[x][y] = 0
    return False