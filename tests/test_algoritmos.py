import unittest

from src.guloso import troco_guloso
from src.programacao_dinamica import troco_programacao_dinamica


MOEDAS_REAL = (100, 50, 25, 10, 5, 1)


class TestTrocoGuloso(unittest.TestCase):

    def test_troco_185_centavos(self):
        resultado = troco_guloso(185)

        self.assertEqual(
            resultado,
            {100: 1, 50: 1, 25: 1, 10: 1}
        )

    def test_quantidade_minima_de_moedas(self):
        resultado = troco_guloso(185)

        quantidade = sum(resultado.values())

        self.assertEqual(quantidade, 4)

    def test_troco_de_100_centavos(self):
        resultado = troco_guloso(100)

        self.assertEqual(resultado, {100: 1})

    def test_troco_de_75_centavos(self):
        resultado = troco_guloso(75)

        self.assertEqual(resultado, {50: 1, 25: 1})

    def test_valor_zero(self):
        resultado = troco_guloso(0)

        self.assertEqual(resultado, {})

    def test_valor_negativo(self):
        with self.assertRaises(ValueError):
            troco_guloso(-10)

    def test_moedas_fora_de_ordem(self):
        with self.assertRaises(ValueError):
            troco_guloso(30, (1, 10, 25))

    def test_exemplo_em_que_guloso_nao_e_otimo(self):
        resultado = troco_guloso(6, (4, 3, 1))

        quantidade = sum(resultado.values())

        self.assertEqual(quantidade, 3)


class TestTrocoProgramacaoDinamica(unittest.TestCase):

    def test_troco_185_centavos(self):
        resultado = troco_programacao_dinamica(185)

        self.assertEqual(
            resultado,
            {100: 1, 50: 1, 25: 1, 10: 1}
        )

    def test_troco_de_100_centavos(self):
        resultado = troco_programacao_dinamica(100)

        self.assertEqual(resultado, {100: 1})

    def test_troco_de_75_centavos(self):
        resultado = troco_programacao_dinamica(75)

        self.assertEqual(resultado, {50: 1, 25: 1})

    def test_valor_zero(self):
        resultado = troco_programacao_dinamica(0)

        self.assertEqual(resultado, {})

    def test_valor_negativo(self):
        with self.assertRaises(ValueError):
            troco_programacao_dinamica(-10)

    def test_troco_impossivel(self):
        with self.assertRaises(ValueError):
            troco_programacao_dinamica(7, (10, 5))

    def test_moedas_invalidas(self):
        with self.assertRaises(ValueError):
            troco_programacao_dinamica(10, (0, 5))

    def test_moedas_nao_inteiras(self):
        with self.assertRaises(ValueError):
            troco_programacao_dinamica(10, (5, 2.5))

    def test_moedas_desordenadas_sao_aceitas(self):
        # A PD ordena as denominações internamente.
        resultado = troco_programacao_dinamica(30, (1, 10, 25))

        self.assertEqual(resultado, {10: 3})

    def test_troco_nao_canonico_encontra_optimo(self):
        # Com moedas (1, 3, 4) e valor 6, o ótimo é 3 + 3 (2 moedas).
        resultado = troco_programacao_dinamica(6, (1, 3, 4))

        self.assertEqual(resultado, {3: 2})
        self.assertEqual(sum(resultado.values()), 2)


class TestEquivalenciaEntreAbordagens(unittest.TestCase):

    def test_equivalencia_sistema_canonico_intervalo(self):
        for valor in range(0, 501):
            with self.subTest(valor=valor):
                self.assertEqual(
                    troco_programacao_dinamica(valor, MOEDAS_REAL),
                    troco_guloso(valor, MOEDAS_REAL),
                )

    def test_equivalencia_sistema_canonico_valores_especificos(self):
        for valor in (185, 100, 75, 30, 40, 99, 1234, 2500, 7777):
            with self.subTest(valor=valor):
                self.assertEqual(
                    troco_programacao_dinamica(valor, MOEDAS_REAL),
                    troco_guloso(valor, MOEDAS_REAL),
                )

    def test_equivalencia_quando_guloso_e_otimo(self):
        # Neste conjunto não canônico, ambos acertam o ótimo para o valor 9.
        self.assertEqual(
            troco_guloso(9, (5, 2, 1)),
            troco_programacao_dinamica(9, (5, 2, 1)),
        )

    def test_nao_canonico_guloso_falha_e_pd_acerta(self):
        moedas = (4, 3, 1)  # ordem decrescente, aceita pelo guloso
        valor = 6

        resultado_guloso = troco_guloso(valor, moedas)
        resultado_pd = troco_programacao_dinamica(valor, moedas)

        self.assertEqual(sum(resultado_guloso.values()), 3)  # 4 + 1 + 1
        self.assertEqual(sum(resultado_pd.values()), 2)      # 3 + 3
        self.assertNotEqual(resultado_guloso, resultado_pd)


if __name__ == "__main__":
    unittest.main()
