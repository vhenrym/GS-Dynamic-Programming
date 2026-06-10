Space Connect — Sistema de Roteamento Lunar

FIAP Global Solution | Dynamic Programming

Victor Henry Melchior Camara – RM: 564222
Erick Gabriel Ferreira dos Santos – RM: 565144


---

1. Definição do Problema

Robôs autônomos na base lunar da NASA precisam entregar suprimentos entre módulos (habitat, laboratório, enfermaria etc.). Cada corredor consome energia, que é escassa na Lua. O sistema deve:

- Encontrar a rota de menor custo energético entre dois módulos
- Processar missões pela ordem de prioridade (emergências antes de tarefas rotineiras)
- Manter um histórico de rotas com possibilidade de desfazer

---

2. Estruturas de Dados

| Estrutura | Uso no projeto |
|---|---|
| Grafo (dicionário de adjacência) | 12 módulos com 32 conexões bidirecionais — representa o mapa da base |
| Fila de Prioridade (heap) | Garante que missões críticas (prioridade 1) sejam processadas primeiro |
| Pilha (lista LIFO) | Registra o histórico de rotas executadas; permite desfazer a última |

> Total de informações no grafo: 32 conexões (> 30 exigidas)

---

3. Lógica de Resolução

Dijkstra
Percorre o grafo a partir da origem, sempre expandindo o nó de menor custo acumulado (via heap). Retorna o caminho de menor energia até o destino.

Fila de Prioridade
Missões são inseridas com `heapq.heappush` e retiradas com `heapq.heappop`, garantindo que a de menor número (mais crítica) saia primeiro.

Pilha de Histórico
Cada missão processada é adicionada com `.append()`. A função `desfazer_ultima_missao()` usa `.pop()` para remover a mais recente.

---

4. Funções

| Função | Descrição |
|---|---|
| `dijkstra(grafo, origem, destino)` | Calcula rota de menor custo energético |
| `adicionar_missao(...)` | Insere missão na fila de prioridade |
| `processar_missao()` | Processa a missão mais urgente e empilha no histórico |
| `desfazer_ultima_missao()` | Remove a última entrada da pilha (UNDO) |
| `exibir_historico()` | Lista todas as missões executadas |
| `exibir_mapa()` | Exibe o grafo da base lunar |

---

Como Rodar

```bash
python main.py
```

Nenhuma biblioteca externa necessária — apenas a biblioteca padrão do Python (`heapq`).
