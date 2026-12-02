def troco_programacao_dinamica(valor, moedas=(100, 50, 25, 10, 5, 1)):
    """
    Calcula o troco utilizando Programação Dinâmica (abordagem bottom-up).

    valor: valor do troco em centavos.
    moedas: denominações disponíveis, em qualquer ordem (são ordenadas
        internamente em ordem decrescente).

    Retorna um dicionário com a quantidade de cada moeda, no mesmo formato
    de ``troco_guloso``: as chaves são as denominações em ordem decrescente
    e os valores, as quantidades utilizadas.

    A solução é sempre ótima em relação ao número total de moedas.
    """

    if not isinstance(valor, int) or isinstance(valor, bool) or valor < 0:
        raise ValueError("O valor deve ser um inteiro não negativo.")

    if any(not isinstance(m, int) or isinstance(m, bool) or m <= 0 for m in moedas):
        raise ValueError("As moedas devem ser inteiros positivos.")

    moedas_ordenadas = sorted(moedas, reverse=True)

    if valor == 0:
        return {}

    infinito = float("inf")

    # dp[v] = menor quantidade de moedas para formar o valor v.
    # escolha[v] = última moeda utilizada na solução ótima de v.
    dp = [infinito] * (valor + 1)
    escolha = [0] * (valor + 1)
    dp[0] = 0

    for v in range(1, valor + 1):
        for moeda in moedas_ordenadas:
            if moeda > v:
                continue

            candidato = dp[v - moeda] + 1

            if candidato < dp[v]:
                dp[v] = candidato
                escolha[v] = moeda

    if dp[valor] == infinito:
        raise ValueError("Não foi possível formar o valor exato.")

    # Reconstrução da solução a partir da tabela de escolhas.
    quantidades = {}
    restante = valor

    while restante > 0:
        moeda = escolha[restante]
        quantidades[moeda] = quantidades.get(moeda, 0) + 1
        restante -= moeda

    return {moeda: quantidades[moeda] for moeda in sorted(quantidades, reverse=True)}
