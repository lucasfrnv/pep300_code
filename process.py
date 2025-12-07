import os
import time
import pandas as pd
import numpy as np

import functions.gerais as GER
import functions.calcula_fo as CFO
import functions.vnd as VND
import functions.ils as ILS

input_folder = "inputs"
output_folder = "results3"
os.makedirs(output_folder, exist_ok=True)

arquivos = [f for f in os.listdir(input_folder) if f.endswith(".csv")]

n_runs = 10

for arquivo in arquivos:
    print(f"\nProcessando arquivo: {arquivo}")

    caminho = os.path.join(input_folder, arquivo)

    resultados = []

    for run in range(1, n_runs + 1):
        print(f"Run {run}/{n_runs} para {arquivo}")

        inicio = time.time()

        data = pd.read_csv(caminho, header=None, sep=";", decimal=",")
        data = data.iloc[:, 0].astype(float).values

        cap = data[0]
        n_customers = int(data[1])

        matrix_size = (n_customers + 1) ** 2
        dist_values = data[2 : 2 + matrix_size]
        matriz_dist = dist_values.reshape((n_customers + 1), (n_customers + 1))

        remaining = data[2 + matrix_size:]
        delivery = [0] + remaining[0::2].tolist()
        pickup = [0] + remaining[1::2].tolist()

        sol_ini = GER.solucao_inicial(cap, delivery, pickup, n_customers, matriz_dist)
        fo_ini = CFO.calc_fo(sol_ini, cap, delivery, pickup, matriz_dist)

        sol_bl, fo_bl, _ = VND.met_vnd(
            sol_ini, fo_ini, cap, delivery, pickup, matriz_dist, r=4
        )

        sol_melhor, fo_melhor, _ = ILS.ils(
            sol_bl, fo_bl, cap, delivery, pickup, matriz_dist
        )

        fim = time.time()
        tempo = fim - inicio

        n_veiculos = sum(1 for r in sol_melhor if len(r) > 0)

        resultados.append({
            "arquivo": arquivo,
            "run": run,
            "veiculos": n_veiculos,
            "fo_melhor": fo_melhor,
            "solucao": sol_melhor,
            "tempo": tempo
        })

    df = pd.DataFrame(resultados)

    excel_name = arquivo.replace(".csv", ".xlsx")
    caminho_saida = os.path.join(output_folder, excel_name)

    df.to_excel(caminho_saida, index=False)

    print(f"Arquivo salvo em: {caminho_saida}")
