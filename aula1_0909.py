import random

def descobrir(n, garrafa_envenenada):
  k = n.bit_length() #esse é basicamente o log, é a quantidade de bits necessários para representar o n
  testadores = [0] * k #0 indica que está vivo, por isso, incialmente, a lista tem apenas números 0
  for i in range(k):
    if garrafa_envenenada & (1 << i) != 0: #se i = 0, não desloca. se i = 1, desloca 1 pra esquerda etc
      testadores[i] = 1

  #converter
  resultado = 0
  for i in range(k):
    if testadores[i] == 1:
      resultado += 1 << i
  return resultado

#programa principal
n = 8
garrafa_envenenada = random.randint(0, n - 1)
resultado = descobrir(n, garrafa_envenenada)
print(f"garrafa envenenada = {garrafa_envenenada}")
print(f"garrafa envenenada descoberta = {resultado}")