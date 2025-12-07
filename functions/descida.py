import functions.calcula_fo as CFO
from copy import deepcopy
import random
import time

time.process_time

# Estruturas de vizinhança - VND
def met_descida_shift(sol, fo, cap, delivery, pickup, matriz_dist):

    fo_melhor = fo
    sol_melhor = [r[:] for r in sol]

    for r_idx in range(len(sol)):   # <-- não usa veic
        rota = sol[r_idx]
        if not rota:
            continue

        fo_rota_antiga = CFO.avaliar_rota(
            rota, matriz_dist, cap, delivery, pickup
        )

        for idx in range(len(rota)):
            cliente = rota[idx]
            rota_base = rota[:idx] + rota[idx+1:]
            n = len(rota_base)

            for pos in range(n + 1):
                if pos == idx:
                    continue

                nova_rota = rota_base[:pos] + [cliente] + rota_base[pos:]

                fo_rota_nova = CFO.avaliar_rota(
                    nova_rota, matriz_dist, cap, delivery, pickup
                )

                fo_viz = fo - fo_rota_antiga + fo_rota_nova

                if fo_viz < fo_melhor:
                    fo_melhor = fo_viz
                    sol_melhor = [r[:] for r in sol]
                    sol_melhor[r_idx] = nova_rota
                    return sol_melhor, round(fo_viz, 6)

    return sol_melhor, round(fo_melhor, 6)


def met_descida_exchange_inter(sol, fo, cap, delivery, pickup, matriz_dist):

    fo_melhor = fo
    sol_melhor = [r[:] for r in sol]

    for i in range(len(sol)):        # <- não usa mais `veic`
        rota_i = sol[i]
        if not rota_i:
            continue

        fo_i_antiga = CFO.avaliar_rota(
            rota_i, matriz_dist, cap, delivery, pickup
        )

        for j in range(i + 1, len(sol)):   # <- também aqui
            rota_j = sol[j]
            if not rota_j:
                continue

            fo_j_antiga = CFO.avaliar_rota(
                rota_j, matriz_dist, cap, delivery, pickup
            )

            for idx_i, cliente_i in enumerate(rota_i):
                for idx_j, cliente_j in enumerate(rota_j):

                    nova_rota_i = rota_i[:]
                    nova_rota_j = rota_j[:]

                    nova_rota_i[idx_i], nova_rota_j[idx_j] = cliente_j, cliente_i

                    fo_i_nova = CFO.avaliar_rota(
                        nova_rota_i, matriz_dist, cap, delivery, pickup
                    )
                    fo_j_nova = CFO.avaliar_rota(
                        nova_rota_j, matriz_dist, cap, delivery, pickup
                    )

                    fo_viz = fo - fo_i_antiga - fo_j_antiga + fo_i_nova + fo_j_nova

                    if fo_viz < fo_melhor:
                        fo_melhor = fo_viz
                        sol_melhor = [r[:] for r in sol]
                        sol_melhor[i] = nova_rota_i
                        sol_melhor[j] = nova_rota_j
                        return sol_melhor, round(fo_melhor, 6)

    return sol_melhor, round(fo_melhor, 6)

def met_descida_relocate_inter(sol, fo, cap, delivery, pickup, matriz_dist):
    fo_melhor = fo
    sol_melhor = [r[:] for r in sol]
    encontrou_melhora = False

    for i in range(len(sol)):
        rota_i = sol[i]
        if not rota_i:
            continue

        for idx, cliente in enumerate(rota_i):
            rota_i_reduzida = rota_i[:idx] + rota_i[idx+1:]

            for j in range(len(sol)):
                if j == i:
                    continue

                rota_j = sol[j]
                for pos in range(len(rota_j) + 1):
                    rota_j_nova = rota_j[:pos] + [cliente] + rota_j[pos:]

                    fo_i_old = CFO.avaliar_rota(rota_i, matriz_dist, cap, delivery, pickup)
                    fo_j_old = CFO.avaliar_rota(rota_j, matriz_dist, cap, delivery, pickup)

                    fo_i_new = CFO.avaliar_rota(rota_i_reduzida, matriz_dist, cap, delivery, pickup)
                    fo_j_new = CFO.avaliar_rota(rota_j_nova, matriz_dist, cap, delivery, pickup)

                    fo_viz = fo - fo_i_old - fo_j_old + fo_i_new + fo_j_new

                    if fo_viz < fo_melhor:
                        sol_melhor = [r[:] for r in sol]
                        sol_melhor[i] = rota_i_reduzida
                        sol_melhor[j] = rota_j_nova
                        sol_melhor = [r for r in sol_melhor if len(r) > 0]
                        return sol_melhor, round(fo_viz, 6)

    for i in range(len(sol)):
        rota_i = sol[i]
        if not rota_i:
            continue

        for idx, cliente in enumerate(rota_i):
            rota_i_reduzida = rota_i[:idx] + rota_i[idx+1:]
            nova_rota = [cliente]

            fo_i_old = CFO.avaliar_rota(rota_i, matriz_dist, cap, delivery, pickup)
            fo_new_route = CFO.avaliar_rota(nova_rota, matriz_dist, cap, delivery, pickup)
            fo_i_new = CFO.avaliar_rota(rota_i_reduzida, matriz_dist, cap, delivery, pickup)

            fo_viz = fo - fo_i_old + fo_i_new + fo_new_route

            if fo_viz < fo_melhor:
                sol_melhor = [r[:] for r in sol]
                sol_melhor[i] = rota_i_reduzida
                sol_melhor.append(nova_rota)
                sol_melhor = [r for r in sol_melhor if len(r) > 0]
                return sol_melhor, round(fo_viz, 6)

    return sol_melhor, round(fo_melhor, 6)


def met_descida_2opt(sol, fo, cap, delivery, pickup, matriz_dist):
    sol_melhor = [r[:] for r in sol]
    fo_melhor = fo

    for r_idx in range(len(sol)):
        rota = sol[r_idx]
        n = len(rota)

        if n < 4:
            continue

        fo_rota = CFO.avaliar_rota(rota, matriz_dist, cap, delivery, pickup)

        for i in range(n - 3):
            for j in range(i + 2, n - 1):
                nova_rota = rota[:i+1] + rota[i+1:j+1][::-1] + rota[j+1:]
                fo_nova = CFO.avaliar_rota(nova_rota, matriz_dist, cap, delivery, pickup)
                fo_total = fo - fo_rota + fo_nova

                if fo_total < fo_melhor:
                    nova_sol = [r[:] for r in sol]
                    nova_sol[r_idx] = nova_rota
                    return nova_sol, round(fo_total, 6)

    return sol_melhor, round(fo_melhor, 6)

