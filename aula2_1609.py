#detecção de subgrades

from random import randint



'''q = int(input())
g = [[randint(0,1) for j in range(q)] for i in range(q)]
    
for i in range(len(g)):
    for j in range(len(g)):
        print(g[i][j], end='\t')
    print()

cont = 0

for j in range(len(g)):
    for i in range(len(g)):
        if g[i][j] == 1:
            for k in range(len(g)):
                if g[i][j] == 1:
                    cont += 1
            
print(cont)'''

def contar(g):
    total = 0
    n = len(g)
    for i in range(n):
        for j in range(i+1, n):
            cont = 0
            for k in range(n):
                if g[i][k] == 1 and g[j][k] == 1:
                    cont += 1
            
            total += cont*(cont-1)//2
    return total
                

#programa principal


n = 3
            
g = [[randint(0,1) for j in range(n)] for i in range(n)]
        
for i in range(len(g)):
    for j in range(len(g)):
        print(g[i][j], end='\t')
    print()
    
total = contar(g)
print(f"total de sub-grades = {total}")
    

