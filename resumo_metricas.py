import os
import pandas as pd

input_folder = "results3"
output_file = "resumo_metricas3.xlsx"

arquivos = [f for f in os.listdir(input_folder) if f.endswith(".xlsx")]

resumo = []

for arquivo in arquivos:
    caminho = os.path.join(input_folder, arquivo)
    df = pd.read_excel(caminho)

    # Estatísticas das FOs
    fo_mean = df["fo_melhor"].mean()
    fo_median = df["fo_melhor"].median()
    fo_best = df["fo_melhor"].min()
    fo_worst = df["fo_melhor"].max()
    fo_amplitude = fo_worst - fo_best
    fo_var = df["fo_melhor"].var()
    fo_std = df["fo_melhor"].std()

    # Veículos
    veiculos_mean = df["veiculos"].mean()
    veiculos_median = df["veiculos"].median()

    # Tempo
    tempo_mean = df["tempo"].mean()
    tempo_median = df["tempo"].median()

    # Linha da melhor FO
    idx_best = df["fo_melhor"].idxmin()
    best_row = df.loc[idx_best]

    # Verifica se existe a coluna solucao
    best_solucao = best_row["solucao"] if "solucao" in df.columns else None

    resumo.append({
        "arquivo": arquivo,

        # Estatísticas FO
        "fo_best": fo_best,
        "fo_worst": fo_worst,
        "fo_amplitude": fo_amplitude,
        "fo_mean": fo_mean,
        "fo_median": fo_median,
        "fo_var": fo_var,
        "fo_std": fo_std,

        # Estatísticas veículos
        "veiculos_mean": veiculos_mean,
        "veiculos_median": veiculos_median,

        # Estatísticas tempo
        "tempo_mean": tempo_mean,
        "tempo_median": tempo_median,

        # Melhor execução
        "best_fo_exec": best_row["fo_melhor"],
        "best_veiculos_exec": best_row["veiculos"],
        "best_tempo_exec": best_row["tempo"],
        "best_solucao_exec": best_solucao
    })

df_resumo = pd.DataFrame(resumo)
df_resumo.to_excel(output_file, index=False)

print(f"Resumo salvo em: {output_file}")