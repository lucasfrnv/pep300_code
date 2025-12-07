def rota_viavel(rota, cap, delivery, pickup):
    if not rota:
        return True

    # Carga inicial = soma das entregas
    carga = sum(delivery[c] for c in rota)

    for c in rota:
        # Nova carga após delivery e pickup simultâneos
        nova_carga = carga - delivery[c] + pickup[c]

        # Verifica se está dentro do intervalo permitido
        if not (0 <= nova_carga <= cap):
            return False

        # Atualiza carga
        carga = nova_carga

    return True

    return True

def solucao_inicial(cap, delivery, pickup, n_customers, matriz_dist):
    clientes = list(range(1, n_customers + 1))
    sol = []

    while clientes:
        # Começa a rota pelo cliente mais próximo do depósito
        primeiro = min(clientes, key=lambda c: matriz_dist[0][c])
        rota = [primeiro]
        clientes.remove(primeiro)
        atual = primeiro

        while True:
            if not clientes:
                break

            # Ordena clientes pelo mais próximo do cliente atual
            candidatos = sorted(clientes, key=lambda c: matriz_dist[atual][c])

            inserido = False
            for c in candidatos:
                # Tenta colocar o cliente na rota
                nova_rota = rota + [c]

                # Testa viabilidade segundo Montané & Galvão
                if rota_viavel(nova_rota, cap, delivery, pickup):
                    rota.append(c)
                    clientes.remove(c)
                    atual = c
                    inserido = True
                    break

            if not inserido:
                break

        sol.append(rota)

    return sol
