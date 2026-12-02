"""Geração de gráficos comparativos a partir de ``resultados/tabelas/benchmark.csv``.

Produz, em alta resolução (300 DPI):

1. ``tempo_execucao.png``     -> tempo de execução (ms) vs. valor do troco (V)
2. ``tempo_execucao_log.png`` -> mesmo gráfico em escala logarítmica no eixo Y
3. ``uso_memoria.png``        -> pico de memória (KB) vs. valor do troco (V)
4. ``tabela_benchmark_slides.png``        -> tabela resumida para os slides (PNG)
5. ``tabela_benchmark_slides_metade.png`` -> mesma tabela com metade da largura

Uso:
    python experimentos/gerar_graficos.py
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parent.parent
ARQ_CSV = RAIZ / "resultados" / "tabelas" / "benchmark.csv"
PASTA_GRAFICOS = RAIZ / "resultados" / "graficos"

DPI = 300
COR_GULOSO = "#1f77b4"
COR_PD = "#d62728"
ESTILO_GULOSO = {"color": COR_GULOSO, "marker": "o", "linewidth": 2, "markersize": 6}
ESTILO_PD = {"color": COR_PD, "marker": "s", "linewidth": 2, "markersize": 6}


def _clarear(cor: str, fator: float = 0.78) -> str:
    """Mistura ``cor`` com branco, criando um tom claro para cabeçalhos."""
    r, g, b = (int(cor[i : i + 2], 16) for i in (1, 3, 5))
    r, g, b = (int(c + (255 - c) * fator) for c in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"


CORES_CABECALHO = {
    "guloso": _clarear(COR_GULOSO),
    "pd": _clarear(COR_PD),
    "neutro": "#ececec",
}


def carregar_dados():
    if not ARQ_CSV.exists():
        raise FileNotFoundError(
            f"Arquivo de resultados não encontrado: {ARQ_CSV}\n"
            "Execute primeiro: python experimentos/benchmark.py"
        )

    with ARQ_CSV.open(newline="", encoding="utf-8") as arquivo:
        linhas = list(csv.DictReader(arquivo))

    valores = [int(linha["valor"]) for linha in linhas]

    dados = {
        "valores": valores,
        "guloso_tempo": [float(linha["guloso_tempo_ms"]) for linha in linhas],
        "pd_tempo": [float(linha["programacao_dinamica_tempo_ms"]) for linha in linhas],
        "guloso_memoria": [float(linha["guloso_memoria_kb"]) for linha in linhas],
        "pd_memoria": [float(linha["programacao_dinamica_memoria_kb"]) for linha in linhas],
        "guloso_iteracoes": [int(linha["guloso_iteracoes"]) for linha in linhas],
        "pd_iteracoes": [int(linha["programacao_dinamica_iteracoes"]) for linha in linhas],
    }

    return dados


def configurar_eixos(ax, escala_log=False):
    ax.grid(True, which="major", linestyle="--", linewidth=0.6, alpha=0.5)
    ax.grid(True, which="minor", linestyle=":", linewidth=0.4, alpha=0.35)

    if escala_log:
        ax.set_yscale("log")

    ax.set_xlabel("Valor do troco (V, em centavos)", fontsize=11)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def grafico_tempo(dados):
    fig, ax = plt.subplots(figsize=(9, 5.5))

    ax.plot(
        dados["valores"],
        dados["guloso_tempo"],
        label="Algoritmo Guloso — O(N)",
        **ESTILO_GULOSO,
    )
    ax.plot(
        dados["valores"],
        dados["pd_tempo"],
        label="Programação Dinâmica — O(V × N)",
        **ESTILO_PD,
    )

    ax.set_title(
        "Tempo de execução: Guloso vs. Programação Dinâmica",
        fontsize=13,
        fontweight="bold",
    )
    ax.set_ylabel("Tempo médio de execução (ms)", fontsize=11)
    configurar_eixos(ax)
    ax.legend(frameon=False, fontsize=10)
    fig.tight_layout()

    destino = PASTA_GRAFICOS / "tempo_execucao.png"
    fig.savefig(destino, dpi=DPI)
    plt.close(fig)

    return destino


def grafico_tempo_log(dados):
    fig, ax = plt.subplots(figsize=(9, 5.5))

    ax.plot(
        dados["valores"],
        dados["guloso_tempo"],
        label="Algoritmo Guloso — O(N)",
        **ESTILO_GULOSO,
    )
    ax.plot(
        dados["valores"],
        dados["pd_tempo"],
        label="Programação Dinâmica — O(V × N)",
        **ESTILO_PD,
    )

    ax.set_title(
        "Tempo de execução (escala logarítmica): Guloso vs. Programação Dinâmica",
        fontsize=13,
        fontweight="bold",
    )
    ax.set_ylabel("Tempo médio de execução (ms) — escala log", fontsize=11)
    configurar_eixos(ax, escala_log=True)
    ax.legend(frameon=False, fontsize=10)
    fig.tight_layout()

    destino = PASTA_GRAFICOS / "tempo_execucao_log.png"
    fig.savefig(destino, dpi=DPI)
    plt.close(fig)

    return destino


def grafico_memoria(dados):
    fig, ax = plt.subplots(figsize=(9, 5.5))

    ax.plot(
        dados["valores"],
        dados["guloso_memoria"],
        label="Algoritmo Guloso — O(1)",
        **ESTILO_GULOSO,
    )
    ax.plot(
        dados["valores"],
        dados["pd_memoria"],
        label="Programação Dinâmica — O(V)",
        **ESTILO_PD,
    )

    ax.set_title(
        "Pico de uso de memória: Guloso vs. Programação Dinâmica",
        fontsize=13,
        fontweight="bold",
    )
    ax.set_ylabel("Pico de memória alocada (KB)", fontsize=11)
    configurar_eixos(ax)
    ax.legend(frameon=False, fontsize=10)
    fig.tight_layout()

    destino = PASTA_GRAFICOS / "uso_memoria.png"
    fig.savefig(destino, dpi=DPI)
    plt.close(fig)

    return destino


def _formatar_tempo(valor: float) -> str:
    """Formata tempo com 4 casas decimais no padrão pt-BR (vírgula decimal)."""
    return f"{valor:,.4f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _formatar_memoria(valor: float) -> str:
    """Formata memória com 2 casas decimais no padrão pt-BR."""
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _formatar_inteiro(valor: int) -> str:
    """Formata inteiro com ponto como separador de milhares (pt-BR)."""
    return f"{valor:,}".replace(",", ".")


def tabela_resumo(dados, escala: float = 1.0, nome: str = "tabela_benchmark_slides.png"):
    """Renderiza a versão resumida da tabela de benchmark como imagem PNG.

    ``escala`` reduz proporcionalmente largura, altura e corpos de fonte, de modo
    que ``escala=0.5`` produz exatamente a metade da largura original sem
    alterar o layout (útil para versões compactas em slides).
    """
    valores_alvo = (100, 1000, 10000, 50000)
    indices = [dados["valores"].index(valor) for valor in valores_alvo]

    cabecalhos = [
        "V\n(centavos)",
        "Tempo\nGuloso (ms)",
        "Tempo\nPD (ms)",
        "Memória\nGuloso (KB)",
        "Memória\nPD (KB)",
        "Iterações\nPD",
    ]
    grupos = ["neutro", "guloso", "pd", "guloso", "pd", "pd"]

    linhas = [
        [
            _formatar_inteiro(dados["valores"][i]),
            _formatar_tempo(dados["guloso_tempo"][i]),
            _formatar_tempo(dados["pd_tempo"][i]),
            _formatar_memoria(dados["guloso_memoria"][i]),
            _formatar_memoria(dados["pd_memoria"][i]),
            _formatar_inteiro(dados["pd_iteracoes"][i]),
        ]
        for i in indices
    ]

    fig = plt.figure(figsize=(10 * escala, 4.8 * escala))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")

    ax.text(
        0.5,
        0.93,
        "Benchmark resumido: Guloso vs. Programação Dinâmica",
        ha="center",
        va="center",
        fontsize=15 * escala,
        fontweight="bold",
        color="#222222",
    )
    ax.text(
        0.5,
        0.865,
        "Tempo de execução, pico de memória e iterações por valor-chave de V",
        ha="center",
        va="center",
        fontsize=10.5 * escala,
        color="#555555",
    )

    tabela = ax.table(
        cellText=linhas,
        colLabels=cabecalhos,
        cellLoc="right",
        colLoc="center",
        bbox=[0.04, 0.24, 0.92, 0.52],
    )
    tabela.auto_set_font_size(False)
    tabela.set_fontsize(10 * escala)

    for (linha, coluna), celula in tabela.get_celld().items():
        celula.set_edgecolor("#cccccc")
        celula.set_linewidth(0.7 * escala)
        grupo = grupos[coluna]

        if linha == 0:
            celula.set_facecolor(CORES_CABECALHO[grupo])
            celula.set_text_props(
                fontweight="bold", fontsize=9.5 * escala, color="#1a1a1a"
            )
            celula.set_height(0.2)
        else:
            celula.set_facecolor("#ffffff" if linha % 2 else "#f5f7fa")
            if coluna in (1, 3):
                celula.set_text_props(color="#0d4a7a")
            elif coluna in (2, 4, 5):
                celula.set_text_props(color="#7a1414")

    ax.text(
        0.5,
        0.15,
        "O Algoritmo Guloso manteve 6 iterações constantes em todos os casos e ambos os métodos\n"
        "retornaram exatamente a mesma quantidade ótima de moedas.",
        ha="center",
        va="top",
        fontsize=9.5 * escala,
        style="italic",
        color="#444444",
        linespacing=1.5,
    )

    ax.text(
        0.5,
        0.05,
        "Fonte: resultados/tabelas/benchmark.csv — média de execuções medidas com time.perf_counter() e tracemalloc",
        ha="center",
        va="center",
        fontsize=8 * escala,
        color="#888888",
    )

    destino = PASTA_GRAFICOS / nome
    fig.savefig(destino, dpi=DPI)
    plt.close(fig)

    return destino


def main():
    PASTA_GRAFICOS.mkdir(parents=True, exist_ok=True)

    dados = carregar_dados()

    destinos = [
        grafico_tempo(dados),
        grafico_tempo_log(dados),
        grafico_memoria(dados),
        tabela_resumo(dados),
        tabela_resumo(
            dados,
            escala=0.5,
            nome="tabela_benchmark_slides_metade.png",
        ),
    ]

    for destino in destinos:
        print(f"Gráfico gerado: {destino}")


if __name__ == "__main__":
    main()
