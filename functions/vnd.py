from copy import deepcopy
import functions.descida as MD
import functions.calcula_fo as CFO
import time


def met_vnd(sol_corrente, fo_corrente, cap, delivery, pickup, matriz_dist, r):

    k = 1
    iteracao = 0
    iteracoes_melhora = []
    tipo_movimento_melhora = []
    intervalos_entre_melhoras = []
    tempos_iteracao = []
    iteracoes_desde_ultima_melhora = 0
    tempo_total = time.time()
    movimento = "Nenhum"

    while k <= r:
        iteracao += 1
        iteracoes_desde_ultima_melhora += 1
        start = time.time()

        # Estruturas de vizinhança
        if k == 1:
            sol_viz, fo_viz = MD.met_descida_shift(sol_corrente, fo_corrente, cap, delivery, pickup, matriz_dist)
            movimento = 'shift'
            #print(f"Iteração {iteracao}, k={k}, movimento={movimento}, FO={fo_corrente}")
            #print("Resultado do movimento: FO nova:", fo_viz)

        elif k == 2:
            sol_viz, fo_viz = MD.met_descida_exchange_inter(sol_corrente, fo_corrente, cap, delivery, pickup, matriz_dist)
            movimento = 'exchange'
            #print(f"Iteração {iteracao}, k={k}, movimento={movimento}, FO={fo_corrente}")
            #print("Resultado do movimento: FO nova:", fo_viz)

        elif k == 3:
            sol_viz, fo_viz = MD.met_descida_relocate_inter(sol_corrente, fo_corrente, cap, delivery, pickup, matriz_dist)
            movimento = 'relocate'
            #print(f"Iteração {iteracao}, k={k}, movimento={movimento}, FO={fo_corrente}")
            #print("Resultado do movimento: FO nova:", fo_viz)

        elif k == 4:
            sol_viz, fo_viz = MD.met_descida_2opt(sol_corrente, fo_corrente, cap, delivery, pickup, matriz_dist)
            movimento = '2opt'
            #print(f"Iteração {iteracao}, k={k}, movimento={movimento}, FO={fo_corrente}")
            #print("Resultado do movimento: FO nova:", fo_viz)

        end = time.time()
        tempos_iteracao.append(end - start)

        # Compara soluções
        if fo_viz < fo_corrente:
            sol_corrente = deepcopy(sol_viz)
            fo_corrente = fo_viz
            iteracoes_melhora.append(iteracao)
            tipo_movimento_melhora.append(movimento)
            intervalos_entre_melhoras.append(iteracoes_desde_ultima_melhora)
            iteracoes_desde_ultima_melhora = 0
            k = 1  # Reinicia estrutura de vizinhança
        else:
            k += 1

    tempo_total = time.time() - tempo_total

    metricas = {
        'iteracoes_totais': iteracao,
        'iteracoes_melhora': iteracoes_melhora,
        'tipo_movimento_melhora': tipo_movimento_melhora,
        'intervalos_entre_melhoras': intervalos_entre_melhoras,
        'tempos_iteracao': tempos_iteracao,
        'tempo_total': tempo_total
    }

    return sol_corrente, fo_corrente, metricas