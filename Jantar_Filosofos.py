
import threading
import time
import random

NUM_FILOSOFOS = 5
REFEICOES_POR_FILOSOFO = 3

garfos = [threading.Lock() for _ in range(NUM_FILOSOFOS)]

sala = threading.Semaphore(NUM_FILOSOFOS - 1)

lock_contador = threading.Lock()
total_refeicoes = 0

lock_print = threading.Lock()

def log(mensagem: str):
    with lock_print:
        agora = time.strftime("%H:%M:%S")
        print(f"[{agora}] {mensagem}")

def filosofo(indice: int):
    global total_refeicoes

    garfo_esquerda = indice
    garfo_direita = (indice + 1) % NUM_FILOSOFOS

    for refeicao in range(1, REFEICOES_POR_FILOSOFO + 1):

        log(f"Filosofo {indice} esta pensando...")
        time.sleep(random.uniform(0.1, 0.4))

        sala.acquire()
        try:
            log(f"Filosofo {indice} esta com fome e quer os garfos "
                f"{garfo_esquerda} e {garfo_direita}")

            with garfos[garfo_esquerda]:
                with garfos[garfo_direita]:
                    log(f"Filosofo {indice} esta COMENDO "
                        f"(refeicao {refeicao}/{REFEICOES_POR_FILOSOFO})")
                    time.sleep(random.uniform(0.1, 0.3))

                    with lock_contador:
                        total_refeicoes += 1
        finally:

            sala.release()

        log(f"Filosofo {indice} terminou de comer e soltou os garfos")

    log(f"Filosofo {indice} terminou todas as suas refeicoes.")

def main():
    log(f"Iniciando jantar com {NUM_FILOSOFOS} filosofos "
        f"({REFEICOES_POR_FILOSOFO} refeicoes cada)\n")

    threads = [
        threading.Thread(target=filosofo, args=(i,), name=f"Filosofo-{i}")
        for i in range(NUM_FILOSOFOS)
    ]
    inicio = time.time()

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    duracao = time.time() - inicio

    print("\n" + "=" * 60)
    print("Jantar finalizado sem impasses (deadlocks)!")
    print(f"Total de refeicoes servidas: {total_refeicoes} "
          f"(esperado: {NUM_FILOSOFOS * REFEICOES_POR_FILOSOFO})")
    print(f"Tempo total de execucao: {duracao:.2f}s")
    print("=" * 60)

if __name__ == "__main__":
    main()
