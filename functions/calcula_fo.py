def calc_fo(sol, cap, delivery, pickup, matriz_dist):
    beta = 1000
    fo_total = 0.0

    for rota in sol:
        if not rota:
            continue

        # Carga inicial = soma dos deliveries da rota
        carga = sum(delivery[c] for c in rota)

        distancia = 0.0
        viol_cap = 0.0

        # Distância do depósito até o primeiro cliente
        distancia += matriz_dist[0][rota[0]]

        for i, cliente in enumerate(rota):

            # DELIVERY: descarrega
            carga -= delivery[cliente]

            # Violação de carga negativa
            if carga < 0:
                viol_cap += -carga   # excesso negativo

            # PICKUP: carrega
            carga += pickup[cliente]

            # Violação de capacidade
            if carga > cap:
                viol_cap += (carga - cap)

            # Distância entre clientes
            if i > 0:
                anterior = rota[i - 1]
                distancia += matriz_dist[anterior][cliente]

        # Retorno ao depósito
        distancia += matriz_dist[rota[-1]][0]

        # Custo desta rota
        fo_total += distancia + beta * viol_cap

    return fo_total

def avaliar_rota(rota, matriz_dist, cap, delivery, pickup):
    if not rota:
        return 0.0

    beta = 1000
    viol_cap = 0.0

    # Carga inicial = soma das entregas da rota
    carga = sum(delivery[c] for c in rota)

    # Distância do depósito ao primeiro cliente
    distancia = matriz_dist[0][rota[0]]

    for j, cliente in enumerate(rota):

        # DELIVERY
        carga -= delivery[cliente]

        # Violação de carga negativa
        if carga < 0:
            viol_cap += (-carga)

        # PICKUP
        carga += pickup[cliente]

        # Violação acima da capacidade
        if carga > cap:
            viol_cap += (carga - cap)

        # Distância entre clientes
        if j > 0:
            distancia += matriz_dist[rota[j - 1]][cliente]

    # Volta ao depósito
    distancia += matriz_dist[rota[-1]][0]

    return distancia + beta * viol_cap

