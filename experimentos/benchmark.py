"""Benchmark comparativo: Algoritmo Guloso vs. Programação Dinâmica.

Executa ambos os algoritmos para valores crescentes de troco em um sistema
monetário canônico e consolida métricas de tempo de execução, pico de uso de
memória e número de iterações.

As três métricas são coletadas em PASSAGENS SEPARADAS, de modo que uma não
interfira na outra:

1. Tempo      -> ``time.perf_counter()`` apenas. Nenhum ``tracemalloc`` ativo
                 e nenhum contador de iterações dentro da região cronometrada,
                 para não distorcer as medições.
2. Memória    -> ``tracemalloc`` medindo o pico de alocação de uma execução.
3. Iterações  -> contadores que replicam exatamente os laços de cada algoritmo
                 (usados somente como evidência empírica da ordem de
                 crescimento O(N) versus O(V x N)).

Uso:
    python experimentos/benchmark.py
"""

from __future__ import annotations

import csv
import gc
import statistics
import sys
import time
import tracemalloc
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from src.guloso import troco_guloso
from src.programacao_dinamica import troco_programacao_dinamica


MOEDAS = (100, 50, 25, 10, 5, 1)
VALORES = (10, 50, 100, 500, 1000, 5000, 10000, 25000, 50000)

PASTA_TABELAS = RAIZ / "resultados" / "tabelas"
ARQ_CSV = PASTA_TABELAS / "benchmark.csv"
ARQ_MD = PASTA_TABELAS / "benchmark.md"

ALGORITMOS = (
    ("Guloso", troco_guloso),
    ("Programação Dinâmica", troco_programacao_dinamica),
)


def repeticoes_para(valor):
    """Define quantas repetições usar conforme o custo da entrada."""
    if valor <= 1_000:
        return 200
    if valor <= 10_000:
        return 50
    return 10


def medir_tempo(funcao, valor, moedas, repeticoes):
    """Mede o tempo médio (ms) de execução em passagem isolada.

    Nenhuma instrumentação de memória ou de contagem é executada aqui.
    """
    funcao(valor, moedas)  # aquecimento (descartado)

    amostras = []
    for _ in range(repeticoes):
        inicio = time.perf_counter()
        funcao(valor, moedas)
        amostras.append(time.perf_counter() - inicio)

    media_ms = statistics.mean(amostras) * 1000
    desvio_ms = statistics.stdev(amostras) * 1000 if len(amostras) > 1 else 0.0
    return media_ms, desvio_ms


def medir_pico_memoria_kb(funcao, valor, moedas):
    """Mede o pico de alocação de memória (KB) em passagem isolada."""
    gc.collect()

    tracemalloc.start()
    funcao(valor, moedas)  # aquecimento (descartado)
    tracemalloc.stop()

    tracemalloc.start()
    funcao(valor, moedas)
    _, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return pico / 1024


def contar_iteracoes_guloso(valor, moedas):
    """Replica o laço de ``troco_guloso`` apenas para contar iterações."""
    restante = valor
    iteracoes = 0

    for moeda in moedas:
        iteracoes += 1
        _, restante = divmod(restante, moeda)

    return iteracoes


def contar_iteracoes_programacao_dinamica(valor, moedas):
    """Replica o laço de ``troco_programacao_dinamica`` para contar iterações."""
    moedas_ordenadas = sorted(moedas, reverse=True)
    infinito = float("inf")

    dp = [infinito] * (valor + 1)
    dp[0] = 0
    iteracoes = 0

    for v in range(1, valor + 1):
        for moeda in moedas_ordenadas:
            iteracoes += 1
            if moeda <= v and dp[v - moeda] + 1 < dp[v]:
                dp[v] = dp[v - moeda] + 1

    return iteracoes


CONTADORES_ITERACOES = {
    "Guloso": contar_iteracoes_guloso,
    "Programação Dinâmica": contar_iteracoes_programacao_dinamica,
}


def coletar_linha(valor):
    """Coleta todas as métricas de uma entrada, em passagens separadas."""
    linha = {"valor": valor}

    for nome, funcao in ALGORITMOS:
        chave = "guloso" if nome == "Guloso" else "programacao_dinamica"

        resultado = funcao(valor, MOEDAS)
        repeticoes = repeticoes_para(valor)

        media_ms, desvio_ms = medir_tempo(funcao, valor, MOEDAS, repeticoes)
        pico_kb = medir_pico_memoria_kb(funcao, valor, MOEDAS)
        iteracoes = CONTADORES_ITERACOES[nome](valor, MOEDAS)

        linha[f"{chave}_moedas"] = sum(resultado.values())
        linha[f"{chave}_tempo_ms"] = media_ms
        linha[f"{chave}_desvio_ms"] = desvio_ms
        linha[f"{chave}_memoria_kb"] = pico_kb
        linha[f"{chave}_iteracoes"] = iteracoes
        linha[f"{chave}_repeticoes"] = repeticoes

    return linha


COLUNAS_CSV = (
    "valor",
    "guloso_moedas",
    "programacao_dinamica_moedas",
    "guloso_tempo_ms",
    "programacao_dinamica_tempo_ms",
    "guloso_desvio_ms",
    "programacao_dinamica_desvio_ms",
    "guloso_memoria_kb",
    "programacao_dinamica_memoria_kb",
    "guloso_iteracoes",
    "programacao_dinamica_iteracoes",
    "guloso_repeticoes",
    "programacao_dinamica_repeticoes",
)


def salvar_csv(linhas):
    PASTA_TABELAS.mkdir(parents=True, exist_ok=True)

    with ARQ_CSV.open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=COLUNAS_CSV)
        escritor.writeheader()

        for linha in linhas:
            escritor.writerow({coluna: linha[coluna] for coluna in COLUNAS_CSV})


def formatar_numero(valor, casas=0):
    texto = f"{valor:,.{casas}f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def salvar_markdown(linhas):
    PASTA_TABELAS.mkdir(parents=True, exist_ok=True)

    cabecalho = (
        "| V (centavos) "
        "| Moedas (Guloso) | Moedas (PD) "
        "| Tempo Guloso (ms) | Tempo PD (ms) "
        "| Memória Guloso (KB) | Memória PD (KB) "
        "| Iterações Guloso | Iterações PD |\n"
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|\n"
    )

    corpo = []
    for linha in linhas:
        corpo.append(
            "| {valor} | {gm} | {pm} | {gt} | {pt} | {gmem} | {pmem} | {gi} | {pi} |".format(
                valor=formatar_numero(linha["valor"]),
                gm=linha["guloso_moedas"],
                pm=linha["programacao_dinamica_moedas"],
                gt=formatar_numero(linha["guloso_tempo_ms"], 4),
                pt=formatar_numero(linha["programacao_dinamica_tempo_ms"], 4),
                gmem=formatar_numero(linha["guloso_memoria_kb"], 2),
                pmem=formatar_numero(linha["programacao_dinamica_memoria_kb"], 2),
                gi=formatar_numero(linha["guloso_iteracoes"]),
                pi=formatar_numero(linha["programacao_dinamica_iteracoes"]),
            )
        )

    conteudo = (
        "# Benchmark: Algoritmo Guloso vs. Programação Dinâmica\n\n"
        "- Sistema monetário: `[100, 50, 25, 10, 5, 1]` (canônico)\n"
        "- Tempo: média de N execuções medidas isoladamente com `time.perf_counter()`\n"
        "- Memória: pico alocado por `tracemalloc` em passagem separada\n"
        "- Iterações: contagem empírica dos laços de cada algoritmo\n"
        "- Gerado por `experimentos/benchmark.py`\n\n"
        + cabecalho
        + "\n".join(corpo)
        + "\n"
    )

    ARQ_MD.write_text(conteudo, encoding="utf-8")


def imprimir_resumo(linhas):
    print("\nRESUMO DO BENCHMARK")
    print("=" * 78)
    print(
        f"{'V':>8} | {'Guloso (ms)':>13} | {'PD (ms)':>13} | "
        f"{'Guloso (KB)':>12} | {'PD (KB)':>10}"
    )
    print("-" * 78)

    for linha in linhas:
        print(
            f"{linha['valor']:>8} | "
            f"{linha['guloso_tempo_ms']:>13.4f} | "
            f"{linha['programacao_dinamica_tempo_ms']:>13.4f} | "
            f"{linha['guloso_memoria_kb']:>12.2f} | "
            f"{linha['programacao_dinamica_memoria_kb']:>10.2f}"
        )

    print("=" * 78)
    print(f"CSV salvo em: {ARQ_CSV}")
    print(f"Markdown salvo em: {ARQ_MD}")


def main():
    print("Executando benchmark (Guloso vs. Programação Dinâmica)...")
    print(f"Sistema de moedas: {list(MOEDAS)}")
    print(f"Valores testados (V): {list(VALORES)}\n")

    linhas = []

    for valor in VALORES:
        print(f"  - Coletando métricas para V = {valor}...")
        linhas.append(coletar_linha(valor))

    salvar_csv(linhas)
    salvar_markdown(linhas)
    imprimir_resumo(linhas)


if __name__ == "__main__":
    main()
