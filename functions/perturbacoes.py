import time
from copy import deepcopy
import functions.calcula_fo as CFO
import functions.descida as MD
import random
import numpy as np


def perturbacao_ils(sol, cap, delivery, pickup, matriz_dist, n_trocas):
    sol_pert = deepcopy(sol)

    for _ in range(n_trocas):

        rotas_validas = [i for i in range(len(sol_pert)) if len(sol_pert[i]) > 1]
        if len(rotas_validas) <= 1:
            break

        # origem (não pode ter só 1 cliente)
        veic_i = random.choice(rotas_validas)
        rota_i = sol_pert[veic_i]

        cliente = random.choice(rota_i)
        rota_i.remove(cliente)

        # destino (não pode ser vazia)
        rotas_destino = [i for i in range(len(sol_pert)) if i != veic_i and len(sol_pert[i]) > 0]

        if not rotas_destino:
            rota_i.append(cliente)
            continue

        veic_j = random.choice(rotas_destino)
        rota_j = sol_pert[veic_j]

        pos = random.randint(0, len(rota_j))
        rota_j.insert(pos, cliente)

    fo_pert = CFO.calc_fo(sol_pert, cap, delivery, pickup, matriz_dist)
    return sol_pert, fo_pert


def perturbacao_destroy_rota(sol, cap, delivery, pickup, matriz_dist):
    sol_pert = deepcopy(sol)

    rotas_ativas = [i for i in range(len(sol_pert)) if len(sol_pert[i]) > 1]
    if len(rotas_ativas) <= 1:
        fo_pert = CFO.calc_fo(sol_pert, cap, delivery, pickup, matriz_dist)
        return sol_pert, fo_pert

    dist_rotas = {}
    for v in rotas_ativas:
        rota = sol_pert[v]
        dist_total = 0
        for i in range(len(rota) - 1):
            dist_total += matriz_dist[rota[i]][rota[i+1]]
        dist_rotas[v] = dist_total

    veic_removido = max(dist_rotas, key=dist_rotas.get)
    rota_removida = sol_pert[veic_removido]
    sol_pert[veic_removido] = []

    rotas_destino = [i for i in range(len(sol_pert)) if i != veic_removido and len(sol_pert[i]) > 0]
    if not rotas_destino:
        sol_pert[veic_removido] = rota_removida
        fo_pert = CFO.calc_fo(sol_pert, cap, delivery, pickup, matriz_dist)
        return sol_pert, fo_pert

    for cliente in rota_removida:
        melhor_veic = None
        melhor_pos = None
        melhor_delta = float('inf')

        for v in rotas_destino:
            rota = sol_pert[v]
            carga = sum(delivery[c] + pickup[c] for c in rota)
            if carga + delivery[cliente] + pickup[cliente] > cap:
                continue

            for pos in range(len(rota) + 1):
                nova = rota[:pos] + [cliente] + rota[pos:]
                delta = CFO.calc_fo([nova], cap, delivery, pickup, matriz_dist)
                if delta < melhor_delta:
                    melhor_delta = delta
                    melhor_veic = v
                    melhor_pos = pos

        if melhor_veic is not None:
            rota_j = sol_pert[melhor_veic]
            sol_pert[melhor_veic] = rota_j[:melhor_pos] + [cliente] + rota_j[melhor_pos:]
        else:
            v = random.choice(rotas_destino)
            pos = random.randint(0, len(sol_pert[v]))
            sol_pert[v].insert(pos, cliente)

    sol_pert = [r for r in sol_pert if len(r) > 0]

    fo_pert = CFO.calc_fo(sol_pert, cap, delivery, pickup, matriz_dist)
    return sol_pert, fo_pert