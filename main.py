"""
Space Connect - Sistema de Roteamento Lunar
FIAP Global Solution | Dynamic Programming
"""

import heapq


BASE_LUNAR = {
    "Habitat_A":       {"Habitat_B": 2, "Laboratorio": 3,     "Garagem": 5},
    "Habitat_B":       {"Habitat_A": 2, "Enfermaria": 4,      "Deposito": 6},
    "Laboratorio":     {"Habitat_A": 3, "Central_Energia": 4, "Observatorio": 7},
    "Garagem":         {"Habitat_A": 5, "Deposito": 2,        "Pad_Pouso": 3},
    "Central_Energia": {"Laboratorio": 4, "Habitat_A": 6,     "Habitat_B": 5,
                        "Purificador": 3, "Antena": 4},
    "Enfermaria":      {"Habitat_B": 4, "Laboratorio": 5,     "Deposito": 3},
    "Deposito":        {"Garagem": 2,  "Habitat_B": 6,        "Enfermaria": 3,
                        "Pad_Pouso": 4, "Purificador": 5},
    "Pad_Pouso":       {"Garagem": 3,  "Deposito": 4,         "Antena": 6,
                        "Zona_ISRU": 5},
    "Purificador":     {"Central_Energia": 3, "Deposito": 5,  "Habitat_A": 7,
                        "Habitat_B": 6, "Zona_ISRU": 4},
    "Antena":          {"Central_Energia": 4, "Pad_Pouso": 6, "Observatorio": 3,
                        "Zona_ISRU": 5},
    "Observatorio":    {"Laboratorio": 7, "Antena": 3,        "Zona_ISRU": 6},
    "Zona_ISRU":       {"Pad_Pouso": 5,  "Purificador": 4,   "Antena": 5,
                        "Deposito": 7,   "Observatorio": 6},
}


historico = []


fila_missoes = []
heapq.heapify(fila_missoes)

LABELS = {1: "CRÍTICA", 2: "ALTA", 3: "MÉDIA", 4: "BAIXA"}




def dijkstra(grafo, origem, destino):
    """
    Calcula o menor caminho energético entre dois módulos.
    Retorna (custo_total, lista_de_modulos_no_caminho).
    """
    heap = [(0, origem, [origem])]
    visitados = set()

    while heap:
        custo, atual, caminho = heapq.heappop(heap)

        if atual in visitados:
            continue
        visitados.add(atual)

        if atual == destino:
            return custo, caminho

        for vizinho, peso in grafo.get(atual, {}).items():
            if vizinho not in visitados:
                heapq.heappush(heap, (custo + peso, vizinho, caminho + [vizinho]))

    return float("inf"), []


def adicionar_missao(prioridade, id_missao, origem, destino, descricao):
    """Insere uma missão na fila de prioridade."""
    heapq.heappush(fila_missoes, (prioridade, id_missao, origem, destino, descricao))
    print(f"  [+] #{id_missao} | {LABELS[prioridade]:7} | {descricao}")


def processar_missao():
    """Remove a missão de maior prioridade, calcula a rota e empilha no histórico."""
    if not fila_missoes:
        print("  Fila vazia.")
        return

    prioridade, id_missao, origem, destino, descricao = heapq.heappop(fila_missoes)
    custo, caminho = dijkstra(BASE_LUNAR, origem, destino)

    resultado = {
        "id": id_missao,
        "descricao": descricao,
        "prioridade": prioridade,
        "caminho": caminho,
        "custo": custo,
    }
    historico.append(resultado)
    print(f"\n  Missão #{id_missao} [{LABELS[prioridade]}] - {descricao}")
    print(f"  Rota  : {' → '.join(caminho)}")
    print(f"  Custo : {custo} unidades de energia")


def desfazer_ultima_missao():
    """Remove a última missão do histórico (desempilha)."""
    if not historico:
        print("  Histórico vazio.")
        return
    missao = historico.pop()
    print(f"  [UNDO] Missão #{missao['id']} removida: {missao['descricao']}")


def exibir_historico():
    """Exibe todas as missões já executadas."""
    print("\n  --- Histórico de Missões ---")
    if not historico:
        print("  Nenhuma missão executada.")
        return
    for m in reversed(historico):
        print(f"  #{m['id']} [{LABELS[m['prioridade']]}] {m['descricao']}")
        print(f"       {' → '.join(m['caminho'])} | Custo: {m['custo']}")


def exibir_mapa():
    """Exibe os módulos e conexões da base lunar."""
    total = sum(len(v) for v in BASE_LUNAR.values())
    print(f"\n  Módulos: {len(BASE_LUNAR)} | Conexões: {total}")
    for modulo, vizinhos in BASE_LUNAR.items():
        destinos = ", ".join(f"{d}({c})" for d, c in vizinhos.items())
        print(f"  {modulo:20} → {destinos}")



def main():
    print("\n SPACE CONNECT - Base Lunar | FIAP GS Dynamic Programming\n")

    exibir_mapa()

    print("\n  --- Adicionando Missões ---")
    adicionar_missao(1, 101, "Deposito",    "Enfermaria",      "Entrega urgente de kit médico")
    adicionar_missao(3, 102, "Pad_Pouso",   "Laboratorio",     "Transporte de amostras de regolito")
    adicionar_missao(2, 103, "Zona_ISRU",   "Central_Energia", "Reabastecimento de hélio-3")
    adicionar_missao(1, 104, "Habitat_A",   "Purificador",     "Falha no sistema de oxigênio")
    adicionar_missao(4, 105, "Observatorio","Deposito",        "Devolução de equipamentos")
    adicionar_missao(2, 106, "Garagem",     "Antena",          "Manutenção de comunicações")

    print("\n  --- Processando Missões ---")
    while fila_missoes:
        processar_missao()

    exibir_historico()

    print("\n  --- Desfazendo última missão ---")
    desfazer_ultima_missao()
    print(f"  Missões no histórico após UNDO: {len(historico)}")

    print("\n🌙 Sistema encerrado. Base Lunar operacional.\n")


if __name__ == "__main__":
    main()
