from random import randint
n = 3
total = 0
            
g = [[randint(0,1) for j in range(n)] for i in range(n)]
valores = []
        
for i in range(len(g)):
    for j in range(len(g)):
        print(g[i][j], end='\t')
    print()

for i in range(len(g)):
    valor = 0
    for j in range(len(g)-1, -1, -1):
        valor = valor | g[i][j] << (len(g) - 1 - j)
    valores.append(valor)
    
print()
            
print(valores)

print()
    

for i in range(len(valores)):
    for j in range(i+1, len(valores)):
        valor = bin(valores[i] & valores[j]).count("1")
        print(valor)
        total += valor*(valor-1)//2
print()
print(total)

        

'''lista = [0,1,0,1,1]
valor = 0
for j in range(len(lista)-1, -1, -1):
    valor = valor | lista[j] << (len(lista) - 1 - j)

            
print(valor)'''