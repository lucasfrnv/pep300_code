from copy import deepcopy
import functions.descida as MD
import functions.vnd as VND
import functions.perturbacoes as PERT
import functions.calcula_fo as CFO
import time

def ils(sol, fo, cap, delivery, pickup,  matriz_dist):
    # Critérios de parada
    iter_max = 1000
    tempo_max = 1200
    iter_sem_melhora_max = 100

    # VND
    r = 4
    
    # Inicialização
    iter_corrente = 0
    iter_sem_melhora = 0
    n_trocas = 2

    # Dados BL
    sol_bl = deepcopy(sol)
    fo_bl = fo
    sol_melhor = deepcopy(sol)
    fo_melhor = fo

    tempo_inicio = time.time()

    while iter_corrente <= iter_max and iter_sem_melhora <= iter_sem_melhora_max and (time.time() - tempo_inicio <= tempo_max):

        if n_trocas <= 4:
            sol_pert, fo_pert = PERT.perturbacao_ils(
                sol, cap, delivery, pickup, matriz_dist, n_trocas
            )
        else:
            sol_pert, fo_pert = PERT.perturbacao_destroy_rota(
                sol, cap, delivery, pickup, matriz_dist
            )

            print("Rota destruída")

        #print("Solução Pert:", sol_pert)
        #print("Número de veículos totais:", len(sol_pert))
        #print("Número de veículos ativos:", sum(1 for rota in sol_pert if len(rota) > 0))

        sol_bl, fo_bl, metricas = VND.met_vnd(
            sol_pert, fo_pert, cap, delivery, pickup, matriz_dist, r
        )

        #print("Solução BL:", sol_bl)
        #print("Número de veículos totais:", len(sol_bl))
        #print("Número de veículos ativos:", sum(1 for rota in sol_bl if len(rota) > 0))

        if fo_bl < fo_melhor:
            fo_melhor = fo_bl
            sol_melhor = deepcopy(sol_bl)
            iter_sem_melhora = 0
        else:
            iter_sem_melhora += 1

        iter_corrente += 1
        print("FO Melhor:", fo_melhor)
        print("Iteração:", iter_corrente)

        if iter_sem_melhora > 2:
            n_trocas += 1
            if n_trocas > 5:
                n_trocas = 2

    return sol_melhor, fo_melhor, metricas

