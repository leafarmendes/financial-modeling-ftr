# ClearBank - Análise Financeira

Notebook Python que lê, valida e analisa um arquivo CSV de transações bancárias,
gera métricas mensais, sinaliza transações suspeitas e exporta o resultado em
JSON. Inclui versão alternativa com pandas (RO1) e gráfico de movimentacao
mensal (RO2).

## Como executar

### Opção 1 — Google Colab
1. Abra o `desafio-final.ipynb` no Google Colab
2. Execute as células em ordem (Cell -> Run All, ou Ctrl+F9)
3. O notebook gera `relatorio.json` e `grafico.png` no mesmo diretório

### Opção 2 — Jupyter local
```bash
pip install jupyter pandas matplotlib
jupyter notebook desafio-final.ipynb
```
Execute as células em ordem. A célula 6 (pandas) e 7 (gráfico) são opcionais.

## Estrutura dos arquivos

| Arquivo | O que é |
|---|---|
| `transacoes.csv` | Dados de entrada (20 registros: 15 válidos, 5 inválidos, 2 suspeitos) |
| `desafio-final.ipynb` | Notebook principal com 7 células |
| `analise_pandas.py` | Versão alternativa usando pandas (RO1) |
| `relatorio.json` | Saída em JSON (gerado ao executar o notebook) |
| `grafico.png` | Gráfico de barras empilhadas (gerado pela célula 7) |

## O que o notebook gera

### 1. Leitura e validação
Le `transacoes.csv` com `csv.DictReader`. Descarta silenciosamente linhas com
`id` vazio, `cliente_id` vazio, data inválida, `tipo` fora de `credito`/`debito`
ou `valor` não numérico/≤ 0.

### 2. Relatório no terminal
Mostra, para cada mês:
- Quantidade de transações
- Total de créditos e débitos
- Saldo do mês
- Valor médio
- Maior e menor valor

Tambem lista as transações com valor acima de `R$ 10.000,00` (constante
`LIMITE_SUSPEITO`).

### 3. `relatorio.json`
Estrutura:
```json
{
  "gerado_em": "AAAA-MM-DD",
  "total_transacoes_validas": 15,
  "total_transacoes_invalidas": 5,
  "resumo_mensal": { "AAAA-MM": { "quantidade": ..., "total_credito": ... } },
  "transacoes_suspeitas": [ { "id": ..., "cliente_id": ..., "data": "...", "valor": ... } ]
}
```

### 4. `grafico.png` (RO2)
Barras empilhadas crédito/débito por mês, com valores anotados.

## Requisitos atendidos

**Obrigatorios**
- [x] Leitura do CSV com módulo nativo (`csv.DictReader`)
- [x] Validação e descarte silencioso de linhas inválidas
- [x] 4+ funções com responsabilidades separadas (8 funções no total)
- [x] Manipulação de datas com `datetime.strptime` / `strftime`
- [x] Agrupamento mensal com totais de crédito, débito, saldo, média, maior e menor
- [x] Identificação de transações suspeitas (> R$ 10.000,00)
- [x] Exportação em JSON
- [x] `try/except` em 3+ situações distintas
- [x] Exibição formatada no terminal com moeda BR (`R$ 1.234,56`)

**Opcionais**
- [x] RO1: Versão com pandas em arquivo separado (`analise_pandas.py`)
- [x] RO2: Gráfico de barras empilhadas (`grafico.png`)
