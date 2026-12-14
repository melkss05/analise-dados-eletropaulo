# Eletropaulo | Duração e frequência das interrupções

**Melissa Santos · Economia · Python, pandas e Matplotlib**

[Ver código](analise.py) · [Dados mensais por conjunto](eletropaulo.csv) · [Baixar série anual](indicadores.csv)

## O que mudou entre 2008 e 2009?

A duração média anual das interrupções (DEC) passou de **11,47 para 20,51 horas** (+78,9%). A frequência média (FEC) também aumentou, de **5,89 para 8,51 interrupções** (+44,5%). A duração cresceu mais do que a frequência.

![Comparação mensal do DEC em 2008 e 2009, com pico em novembro de 2009](mensal.svg)

**Novembro concentrou 57,7% do aumento anual do DEC.** A diferença entre os dois meses de novembro foi de 5,22 horas, de um aumento anual de 9,04 horas. O cálculo usa os valores antes do arredondamento. A série permite localizar a mudança no tempo, mas não identifica sua causa.

## Série anual · 2001–2009

| Ano | DEC (horas) | FEC (interrupções) |
|---|---:|---:|
| 2001 | 12,08 | 8,97 |
| 2002 | 18,18 | 11,03 |
| 2003 | 11,89 | 8,08 |
| 2004 | 11,60 | 7,11 |
| 2005 | 12,04 | 7,62 |
| 2006 | 10,14 | 6,66 |
| 2007 | 11,37 | 6,65 |
| 2008 | 11,47 | 5,89 |
| 2009 | 20,51 | 8,51 |

O maior DEC da série ocorreu em 2009. Já o maior FEC ocorreu em 2002, com 11,03 interrupções. Os dois indicadores captam dimensões diferentes da continuidade do serviço.

## Como calculei os indicadores

1. Removi os espaços de `SigAgente` e selecionei apenas ELETROPAULO, DEC e FEC de 2001 a 2009. Converti os valores com vírgula decimal para números.
2. Conferi 12.528 observações, uma para cada combinação de 58 conjuntos, 108 meses e dois indicadores.
3. Somei os 12 valores mensais de cada conjunto por ano e indicador. Em seguida, calculei a média simples dos 58 totais. Para a comparação mensal, calculei a média dos conjuntos em cada mês.
4. Comparei os mesmos meses de 2008 e 2009 para medir a contribuição de cada mês à variação anual.

Cada conjunto tem o mesmo peso. As médias descrevem os conjuntos e podem diferir dos indicadores oficiais da distribuidora ponderados pelo número de unidades consumidoras.

## Reprodução

Com Python 3.10 ou superior, execute na pasta do projeto:

```bash
python -m pip install -r requirements.txt
python analise.py
```

O script lê o recorte incluído e grava três gráficos PNG e uma tabela CSV em `resultados_eletropaulo/`. Para partir da base nacional, execute `python analise.py "caminho/arquivo.csv"`. A figura SVG desta página e a tabela anual na raiz são versões estáticas do recorte.

**Fonte** · [Dados abertos da ANEEL](https://dadosabertos.aneel.gov.br/) — Indicadores de Continuidade Coletivos, arquivo `indicadores-continuidade-coletivos-2000-2009.csv`, geração de 05/10/2026. O recorte preserva as seis colunas usadas na análise.
