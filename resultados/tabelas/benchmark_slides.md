# Benchmark (resumo para slides)

| V (centavos) | Tempo Guloso (ms) | Tempo PD (ms) | Memória Guloso (KB) | Memória PD (KB) | Iterações PD |
|---:|---:|---:|---:|---:|---:|
| 100 | 0,0021 | 0,0468 | 0,41 | 2,00 | 600 |
| 1.000 | 0,0021 | 0,5565 | 0,41 | 16,09 | 6.000 |
| 10.000 | 0,0021 | 5,8225 | 0,41 | 156,72 | 60.000 |
| 50.000 | 0,0021 | 30,7735 | 0,41 | 1.554,31 | 300.000 |

Nota: o Algoritmo Guloso manteve 6 iterações constantes em todos os casos e ambos os métodos retornaram exatamente a mesma quantidade ótima de moedas.
