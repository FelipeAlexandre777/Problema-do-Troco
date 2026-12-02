# Benchmark: Algoritmo Guloso vs. Programação Dinâmica

- Sistema monetário: `[100, 50, 25, 10, 5, 1]` (canônico)
- Tempo: média de N execuções medidas isoladamente com `time.perf_counter()`
- Memória: pico alocado por `tracemalloc` em passagem separada
- Iterações: contagem empírica dos laços de cada algoritmo
- Gerado por `experimentos/benchmark.py`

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
