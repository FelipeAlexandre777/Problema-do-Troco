from src.guloso import troco_guloso
from src.programacao_dinamica import troco_programacao_dinamica


MOEDAS_REAL = (100, 50, 25, 10, 5, 1)
VALORES_DEMONSTRACAO = (185, 2899)


def formatar_centavos(centavos):
    return f"R$ {centavos / 100:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def descrever_combinacao(resultado):
    if not resultado:
        return "nenhuma moeda"

    partes = [
        f"{quantidade}x {formatar_centavos(moeda)}"
        for moeda, quantidade in resultado.items()
    ]

    return " + ".join(partes)


def demonstrar(valor, moedas=MOEDAS_REAL):
    print("=" * 62)
    print(f"VALOR SOLICITADO: {formatar_centavos(valor)}")
    print("=" * 62)

    try:
        guloso = troco_guloso(valor, moedas)
    except ValueError as erro:
        guloso = None
        erro_guloso = erro

    try:
        pd = troco_programacao_dinamica(valor, moedas)
    except ValueError as erro:
        pd = None
        erro_pd = erro

    print("\n[Algoritmo Guloso]")
    if guloso is None:
        print(f"  Não foi possível formar o valor: {erro_guloso}")
    else:
        print(f"  Combinação : {descrever_combinacao(guloso)}")
        print(f"  Moedas     : {sum(guloso.values())}")

    print("\n[Programação Dinâmica]")
    if pd is None:
        print(f"  Não foi possível formar o valor: {erro_pd}")
    else:
        print(f"  Combinação : {descrever_combinacao(pd)}")
        print(f"  Moedas     : {sum(pd.values())}")

    print("\n[Comparação]")
    if guloso is not None and pd is not None:
        if guloso == pd:
            print("  Ambos os algoritmos encontraram a mesma solução ótima.")
        else:
            diferenca = sum(guloso.values()) - sum(pd.values())
            print("  As soluções são diferentes:")
            print(f"  - PD usou {abs(diferenca)} moeda(s) a menos que o Guloso.")
            print("  - O Guloso não garante a solução ótima fora de sistemas canônicos.")
    else:
        print("  Comparação indisponível para esta entrada.")

    print()


def demonstrar_caso_nao_canonico():
    moedas = (4, 3, 1)
    valor = 6

    print("=" * 62)
    print("CASO NÃO CANÔNICO (onde o Guloso falha)")
    print("=" * 62)
    print(f"Moedas disponíveis: {list(moedas)}")
    print(f"Valor solicitado  : {valor} centavos")

    guloso = troco_guloso(valor, moedas)
    pd = troco_programacao_dinamica(valor, moedas)

    print("\n[Algoritmo Guloso]")
    print(f"  Combinação : {descrever_combinacao(guloso)}")
    print(f"  Moedas     : {sum(guloso.values())}")

    print("\n[Programação Dinâmica]")
    print(f"  Combinação : {descrever_combinacao(pd)}")
    print(f"  Moedas     : {sum(pd.values())}")

    print("\n[Conclusão]")
    print("  A PD encontra a solução ótima (2 moedas), enquanto o Guloso usa 3.")
    print()


def main():
    print()
    print("PROBLEMA DO TROCO - GULOSO vs. PROGRAMAÇÃO DINÂMICA")
    print(f"Sistema monetário: {list(MOEDAS_REAL)} (canônico)")
    print()

    for valor in VALORES_DEMONSTRACAO:
        demonstrar(valor)

    demonstrar_caso_nao_canonico()


if __name__ == "__main__":
    main()
