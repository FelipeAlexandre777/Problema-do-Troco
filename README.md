# Problema do Troco (Coin Change)

Projeto desenvolvido para a disciplina de **Projeto e Análise de Algoritmos**, do curso de Bacharelado em Sistemas de Informação do Instituto Federal de Minas Gerais (IFMG) – Campus Ouro Branco.

## Integrantes

- Felipe Alexandre Vieira Mendes
- Arthur Ribeiro

## 1. Descrição do Problema

O Problema do Troco (*Coin Change Problem*) consiste em determinar a combinação de moedas necessária para formar um determinado valor, utilizando a menor quantidade possível de moedas.

Neste projeto, serão implementadas e comparadas duas abordagens algorítmicas:

- **Algoritmo Guloso (Greedy):** escolhe, a cada etapa, a maior moeda possível sem ultrapassar o valor restante.
- **Programação Dinâmica (Dynamic Programming):** avalia diferentes combinações de moedas para encontrar a solução com a menor quantidade possível.

O objetivo é analisar o comportamento das duas estratégias, considerando a correção das soluções, o desempenho e a complexidade computacional.

## 2. Objetivos

- Implementar o algoritmo guloso e o algoritmo de programação dinâmica.
- Comparar os resultados produzidos pelas duas abordagens.
- Verificar a quantidade de moedas utilizada em diferentes valores de entrada.
- Analisar a complexidade de tempo e espaço dos algoritmos.
- Realizar experimentos com entradas de diferentes tamanhos.
- Medir os tempos de execução e coletar métricas de desempenho.
- Construir gráficos e tabelas para apresentar os resultados obtidos.

## 3. Estrutura do Projeto

```text
Problema-do-Troco/
│
├── src/
│   ├── __init__.py
│   ├── guloso.py
│   └── programacao_dinamica.py
│
├── tests/
│   ├── __init__.py
│   └── test_algoritmos.py
│
├── experimentos/
│   ├── benchmark.py
│   └── gerar_graficos.py
│
├── resultados/
│   ├── graficos/
│   │   ├── tempo_execucao.png
│   │   ├── tempo_execucao_log.png
│   │   └── uso_memoria.png
│   └── tabelas/
│       ├── benchmark.csv
│       └── benchmark.md
│
├── apresentacao/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 4. Abordagens Algorítmicas

### 4.1. Algoritmo Guloso

O algoritmo guloso utiliza uma estratégia de escolha local. Em cada etapa, seleciona a maior denominação de moeda que não ultrapasse o valor restante.

A implementação considera as moedas em ordem decrescente e utiliza a operação `divmod()` para calcular a quantidade de moedas de cada denominação.

**Conjunto de moedas utilizado:**

```python
[100, 50, 25, 10, 5, 1]
```

Os valores são representados em centavos para evitar problemas de precisão com números decimais.

A implementação também realiza validações para impedir valores negativos, denominações inválidas e conjuntos de moedas fora da ordem esperada.

**Interface:**

```python
troco_guloso(valor, moedas=(100, 50, 25, 10, 5, 1)) -> dict
```

Retorna um dicionário no formato `{moeda: quantidade}` com as denominações em ordem decrescente. Lança `ValueError` quando o valor não pode ser formado exatamente.

**Complexidade:**

- Tempo: O(N), considerando N denominações de moedas previamente ordenadas.
- Espaço auxiliar: O(1), desconsiderando a estrutura utilizada para armazenar a resposta.

### 4.2. Programação Dinâmica

A programação dinâmica é utilizada para encontrar a quantidade mínima de moedas necessária para formar determinado valor, com garantia de otimalidade para **qualquer** conjunto de denominações.

A implementação adota a estratégia **bottom-up**:

1. Cria-se uma tabela `dp` de tamanho `V + 1`, em que `dp[v]` representa a menor quantidade de moedas capaz de formar o valor `v`.
2. Define-se `dp[0] = 0` e os demais valores como infinito.
3. Para cada valor `v` de `1` até `V`, testa-se cada denominação `m ≤ v`, aplicando a recorrência:

```text
dp[v] = min(dp[v], dp[v - m] + 1)
```

4. Uma tabela auxiliar `escolha[v]` registra a moeda utilizada na solução ótima de `v`, permitindo a **reconstrução da solução** por retrocesso.
5. A reconstrução produz um dicionário `{moeda: quantidade}`, exatamente no mesmo formato retornado pelo algoritmo guloso.

A implementação mantém as mesmas validações do algoritmo guloso (valor inteiro não negativo e moedas inteiras positivas), porém **ordena as denominações internamente**, aceitando listas em qualquer ordem. Para valor `0`, retorna `{}`; para troco impossível, lança `ValueError`.

**Interface:**

```python
troco_programacao_dinamica(valor, moedas=(100, 50, 25, 10, 5, 1)) -> dict
```

**Complexidade:**

- Tempo: O(V × N), pois a tabela é preenchida com dois laços aninhados.
- Espaço: O(V), devido às tabelas `dp` e `choice` (reconstrução da solução).

Onde:
- V representa o valor do troco em centavos.
- N representa a quantidade de denominações de moedas.

## 5. Testes e Validação

As duas implementações possuem testes automatizados utilizando a biblioteca `unittest` do Python, organizados em três classes:

- `TestTrocoGuloso`: comportamento do algoritmo guloso.
- `TestTrocoProgramacaoDinamica`: comportamento da programação dinâmica.
- `TestEquivalenciaEntreAbordagens`: comparação entre os dois métodos.

Os testes cobrem:

- Formação de trocos específicos (185, 100 e 75 centavos).
- Quantidade mínima de moedas utilizada.
- Comportamento para valor igual a zero (retorno `{}`).
- Tratamento de valores negativos e de denominações inválidas.
- Validação da ordem das denominações no algoritmo guloso.
- Aceitação de denominações desordenadas na programação dinâmica (ordenação interna).
- Troco impossível (lançamento de `ValueError`).
- Equivalência entre os algoritmos em todo o intervalo `0..500` e em valores específicos até `7777` no sistema monetário canônico.
- Caso não canônico `[4, 3, 1]` para o valor `6`, em que o guloso usa 3 moedas e a programação dinâmica encontra o ótimo com 2 moedas.

**Resultado atual:** 22 testes automatizados executados com sucesso.

Para executar os testes, utilize:

```bash
python -m unittest discover -s tests -v
```

## 6. Exemplo de Execução

A demonstração comparativa pode ser executada com:

```bash
python main.py
```

Trecho da saída para o valor de 185 centavos:

```text
==============================================================
VALOR SOLICITADO: R$ 1,85
==============================================================

[Algoritmo Guloso]
  Combinação : 1x R$ 1,00 + 1x R$ 0,50 + 1x R$ 0,25 + 1x R$ 0,10
  Moedas     : 4

[Programação Dinâmica]
  Combinação : 1x R$ 1,00 + 1x R$ 0,50 + 1x R$ 0,25 + 1x R$ 0,10
  Moedas     : 4

[Comparação]
  Ambos os algoritmos encontraram a mesma solução ótima.
```

O script também demonstra um valor fora do sistema canônico (`[4, 3, 1]`, valor `6`), evidenciando a diferença de qualidade das soluções.

## 7. Comparação entre as Abordagens

Um dos objetivos centrais do projeto é comparar o comportamento do algoritmo guloso com o da programação dinâmica.

Além dos testes utilizando as moedas brasileiras, é utilizado um conjunto de moedas não canônico para demonstrar uma situação em que a estratégia gulosa não encontra a solução ótima.

**Exemplo:**

- Moedas disponíveis: `[4, 3, 1]`
- Valor desejado: `6`

| Abordagem | Combinação | Quantidade |
|---|---|---|
| Guloso | 4 + 1 + 1 | 3 moedas |
| Programação Dinâmica | 3 + 3 | 2 moedas |

Esse exemplo demonstra que o algoritmo guloso não garante a solução ótima para qualquer conjunto de denominações.

## 8. Experimentos e Análise de Desempenho

### 8.1. Metodologia

O script [`experimentos/benchmark.py`](experimentos/benchmark.py:1) é reproduzível e coleta três métricas em **passagens separadas**, evitando interferência mútua:

1. **Tempo de execução:** medido exclusivamente com `time.perf_counter()`, com aquecimento e média de múltiplas execuções por entrada (200 repetições para `V ≤ 1.000`, 50 para `V ≤ 10.000` e 10 para os demais). Nenhuma instrumentação de memória ou contador fica ativa durante a cronometragem.
2. **Pico de memória:** obtido com `tracemalloc` em uma execução dedicada, precedida de aquecimento.
3. **Iterações:** contagem empírica dos laços de cada algoritmo, usada como evidência do crescimento assintótico.

Configuração:

- Sistema monetário: `[100, 50, 25, 10, 5, 1]` (canônico).
- Valores de troco testados: `10, 50, 100, 500, 1000, 5000, 10000, 25000, 50000`.

Reprodução completa:

```bash
python experimentos/benchmark.py
python experimentos/gerar_graficos.py
```

### 8.2. Resultados Consolidados

| V (centavos) | Moedas (Guloso) | Moedas (PD) | Tempo Guloso (ms) | Tempo PD (ms) | Memória Guloso (KB) | Memória PD (KB) | Iterações Guloso | Iterações PD |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | 1 | 1 | 0,0022 | 0,0058 | 0,41 | 0,59 | 6 | 60 |
| 50 | 1 | 1 | 0,0021 | 0,0224 | 0,41 | 1,22 | 6 | 300 |
| 100 | 1 | 1 | 0,0021 | 0,0468 | 0,41 | 2,00 | 6 | 600 |
| 500 | 5 | 5 | 0,0020 | 0,2677 | 0,41 | 8,28 | 6 | 3.000 |
| 1.000 | 10 | 10 | 0,0021 | 0,5565 | 0,41 | 16,09 | 6 | 6.000 |
| 5.000 | 50 | 50 | 0,0033 | 2,9167 | 0,41 | 78,59 | 6 | 30.000 |
| 10.000 | 100 | 100 | 0,0021 | 5,8225 | 0,41 | 156,72 | 6 | 60.000 |
| 25.000 | 250 | 250 | 0,0020 | 14,6837 | 0,41 | 391,19 | 6 | 150.000 |
| 50.000 | 500 | 500 | 0,0021 | 30,7735 | 0,41 | 1.554,31 | 6 | 300.000 |

Os dados brutos estão disponíveis em [`resultados/tabelas/benchmark.csv`](resultados/tabelas/benchmark.csv:1) e a versão em Markdown em [`resultados/tabelas/benchmark.md`](resultados/tabelas/benchmark.md:1).

*Observação: o pico de memória da PD em `V = 50.000` sofre um degrau decorrente da alocação de objetos `int` não internados (contagens acima de 256), um efeito de implementação do CPython e não de erro de medição. A tendência geral permanece linear em `V`.*

### 8.3. Gráficos

**Tempo de execução vs. valor do troco**

![Tempo de execução](resultados/graficos/tempo_execucao.png)

**Tempo de execução em escala logarítmica**

![Tempo de execução em escala logarítmica](resultados/graficos/tempo_execucao_log.png)

**Pico de uso de memória**

![Uso de memória](resultados/graficos/uso_memoria.png)

## 9. Análise Teórica vs. Empírica

| Aspecto | Algoritmo Guloso | Programação Dinâmica |
|---|---|---|
| Estratégia | Escolha local gananciosa | Decomposição em subproblemas com memoização tabular |
| Complexidade de tempo | O(N) | O(V × N) |
| Complexidade de espaço | O(1) auxiliar | O(V) |
| Garantia de otimalidade | Apenas para sistemas canônicos | Sempre, para qualquer conjunto de moedas |
| Reconstrução da solução | Direta (quantidade por denominação) | Via tabela auxiliar de escolhas |

**Complexidade de tempo.** No guloso, o laço percorre uma única vez as N denominações, realizando uma divisão inteira por iteração — comportamento confirmado empiricamente, com exatamente 6 iterações para qualquer valor testado e tempo estável em torno de `0,0021 ms` (o valor `0,0033 ms` em `V = 5.000` é ruído de medição). Na programação dinâmica, os dois laços aninhados executam aproximadamente `V × N` iterações: as medições mostram exatamente `6 · V` iterações (60 em `V = 10` e 300.000 em `V = 50.000`), com tempo crescendo de forma praticamente linear — de `0,0058 ms` a `30,7735 ms`, cerca de 5.300 vezes para um aumento de 5.000 vezes em `V`.

**Complexidade de espaço.** O guloso mantém apenas uma variável de valor restante e o dicionário de saída, apresentando pico constante de aproximadamente `0,41 KB`. A programação dinâmica aloca duas tabelas de tamanho `V + 1` (`dp` e `choice`), resultando em consumo linear: `0,59 KB` em `V = 10` e `1.554,31 KB` em `V = 50.000`, coerente com a ordem O(V) esperada.

**Qualidade da solução.** No sistema monetário brasileiro, ambos produzem exatamente o mesmo resultado, validado em 22 testes automatizados. Porém, esse é um caso particular: com moedas `[4, 3, 1]` e valor `6`, o guloso devolve 3 moedas (`4 + 1 + 1`), enquanto a programação dinâmica encontra o ótimo de 2 moedas (`3 + 3`). Assim, o custo adicional da PD — mais de 14.000 vezes o tempo do guloso em `V = 50.000` — é o preço da garantia de otimalidade para entradas arbitrárias.

## 10. Tecnologias Utilizadas

- Python 3.
- Biblioteca `unittest` para testes automatizados.
- `matplotlib` para geração dos gráficos.
- Módulos nativos `time` e `tracemalloc` para medição de desempenho.
- Git e GitHub para controle de versão e colaboração.

Instalação das dependências:

```bash
pip install -r requirements.txt
```

## 11. Considerações Finais

O projeto compara, na prática, duas estratégias clássicas de resolução de problemas: algoritmo guloso e programação dinâmica.

Os resultados evidenciam o compromisso central entre custo computacional e garantia de corretude: o guloso é ordens de magnitude mais rápido e econômico em memória, mas só é ótimo em sistemas monetários canônicos; a programação dinâmica é mais custosa, porém sempre encontra a solução mínima.

---

**Instituição:** Instituto Federal de Minas Gerais – IFMG  
**Campus:** Ouro Branco  
**Curso:** Bacharelado em Sistemas de Informação  
**Disciplina:** Projeto e Análise de Algoritmos
