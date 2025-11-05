def comparar(linha, coluna):
    m = [[0 for j in range(len(coluna)+1)] for i in range(len(linha)+1)]
    for i in range(1, len(linha)+1):
        for j in range(1, len(coluna)+1):
            if linha[i-1] == coluna[j-1]:
                m[i][j] = m[i-1][j-1] + 1
            else:
                comp = [m[i-1][j], m[i][j-1]]
                m[i][j] = max(comp)
    
    return m
    
def substituir(matriz, linha, coluna):
        
    return m
    
def imprimir(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            print(matriz[i][j], end='\t')
        print()
        
linha = input()
coluna = input()

m = comparar(linha, coluna)
m = substituir(m, linha, coluna)
imprimir(m)


