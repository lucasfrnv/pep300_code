import numpy as np
import pandas as pd
import functions.gerais as GER
import functions.calcula_fo as CFO
import functions.vnd as VND
import functions.ils as ILS
import time

# Carrega o arquivo como vetor numérico
data = pd.read_csv("inputs/New_c0530.csv", header=None, sep=";", decimal=",")
data = data.iloc[:, 0].astype(float).values

# Capacidade do veículo
cap = data[0]

# Número de clientes
n_customers = int(data[1])
clientes = list(range(1, n_customers + 1))

# Matriz de distâncias
matrix_size = (n_customers + 1) ** 2
dist_values = data[2 : 2 + matrix_size]
matriz_dist = dist_values.reshape((n_customers + 1), (n_customers + 1))

# Demandas e pickups
remaining = data[2 + matrix_size:]

delivery = [0] + remaining[0::2].tolist()
pickup = [0] + remaining[1::2].tolist()

sol_ini = GER.solucao_inicial(cap, delivery, pickup, n_customers, matriz_dist)
print("Solução Inicial:", sol_ini)
fo_ini = CFO.calc_fo(sol_ini, cap, delivery, pickup, matriz_dist)
print("FO Inicial:", fo_ini)

# Busca local - VND
r = 4
inicio = time.time()
sol_bl, fo_bl, metricas = VND.met_vnd(sol_ini, fo_ini, cap, delivery, pickup, matriz_dist, r)
fim = time.time()

print("Solução BL:", sol_bl)
print("FO BL:", fo_bl)
print(f'Tempo BL: {fim - inicio: 5.3f} segundos')

# ILS
inicio = time.time()
sol_melhor, fo_melhor, metricas = ILS.ils(sol_bl, fo_bl, cap, delivery, pickup, matriz_dist)    
fim = time.time()

print("Melhor Solução:", sol_melhor)
print("FO Melhor:", fo_melhor)
print(f'Tempo ILS: {fim - inicio: 5.3f} segundos')




