# ClearBank - Análise Financeira

Notebook Python que lê, valida e analisa um arquivo CSV de transações bancárias,
gera métricas mensais, sinaliza transações suspeitas e exporta o resultado em
JSON. Inclui versão alternativa com pandas (RO1) e gráfico de movimentacao
mensal (RO2).

## Como executar

### Opção 1 — Google Colab
1. Abra o `desafio-final.ipynb` no Google Colab
2. Execute as células em ordem (Ambiente de Execução -> Executar tudo, ou Ctrl+F9)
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
| `desafio-final.ipynb` | Notebook principal com 7 células |
| `analise_pandas.py` | Versão alternativa usando pandas (RO1) |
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