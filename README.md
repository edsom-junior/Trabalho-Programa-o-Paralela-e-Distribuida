# Problema dos Filósofos Jantando

## Problema 

Clássico de Dijkstra (1965): `N` filósofos em mesa redonda, `N` garfos
compartilhados entre vizinhos. Para comer, cada filósofo precisa dos
dois garfos ao seu lado. Se todos pegarem o garfo da esquerda ao mesmo
tempo, ninguém consegue o da direita → **deadlock** (espera circular
por recursos compartilhados).

## Implementação técnica

cada filósofo roda em uma `threading.Thread`
concorrente. Mecanismos de sincronização usados:

| Mecanismo | Uso no código | Conceito da disciplina |
|---|---|---|
| `threading.Thread` (1 por filósofo) | Processos concorrentes independentes | Multithread |
| `threading.Lock` (1 por garfo, array `garfos[]`) | Só uma thread segura o lock do garfo por vez | Exclusão mútua |
| `threading.Semaphore(N-1)` (`sala`) | Limita a `N-1` o número de filósofos disputando garfos simultaneamente | Prevenção de impasse (deadlock) |
| `threading.Lock` (`lock_contador`) | Protege o incremento de `total_refeicoes` | Atomicidade |
| `threading.Lock` (`lock_print`) | Serializa as chamadas de `print` das threads | Sincronização de I/O |

### Por que o semáforo evita deadlock

Pior caso sem controle: todos os `N` filósofos pegam o garfo esquerdo
ao mesmo tempo → todos travam esperando o direito. Limitando a `N-1`
filósofos na "sala" (semáforo), sempre sobra pelo menos um filósofo
capaz de adquirir os dois garfos livres, comer e liberar — garantindo
progresso do sistema.

### Pseudocódigo do laço de cada filósofo

```
repetir REFEICOES_POR_FILOSOFO vezes:
    pensar()                          # sleep aleatório
    sala.acquire()                    # semáforo N-1
        garfos[esquerda].acquire()
            garfos[direita].acquire()
                comer()                # sleep aleatório
                lock_contador: total_refeicoes += 1
            garfos[direita].release()
        garfos[esquerda].release()
    sala.release()
```

Ordem de aquisição: sempre esquerda → direita, dentro da região
protegida pelo semáforo — evita nested-lock deadlock entre garfos.

## Execução

```bash
python3 Jantar_Filosofos.py
```

Saída: log com timestamp de cada filósofo pensando / pedindo garfos /
comendo. Ao final, imprime `total_refeicoes` (deve bater com
`NUM_FILOSOFOS * REFEICOES_POR_FILOSOFO`) e o tempo total — a
finalização de todas as threads sem travar é a prova empírica de que
não houve deadlock.

Exemplo de saída:

```
[00:33:38] Filosofo 4 esta com fome e quer os garfos 4 e 0
[00:33:38] Filosofo 4 esta COMENDO (refeicao 1/3)
...
Total de refeicoes servidas: 15 (esperado: 15)
Tempo total de execucao: 1.95s
```

## Parâmetros

```python
NUM_FILOSOFOS = 5           # nº de threads / garfos
REFEICOES_POR_FILOSOFO = 3  # iterações do laço por thread
```

Aumentar `NUM_FILOSOFOS` estressa mais o semáforo e os locks,
útil para observar contenção com mais processos concorrentes.

## Autor

Edsom rodrigues cassamali junior
