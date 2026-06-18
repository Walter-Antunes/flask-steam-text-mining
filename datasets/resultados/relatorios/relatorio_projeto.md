# Relatório do Projeto

## Objetivo

Aplicar técnicas de mineração de texto em reviews da Steam.

## Pipeline

- Coleta de reviews
- Banco MySQL
- Exportação CSV
- Pré-processamento
- TF-IDF
- Word2Vec
- Classificação de Sentimento
- LDA
- Visualizações

## Dados Coletados

Reviews brutas: 5872

Reviews processadas: 5459

Reviews descartadas: 413

## Benchmark

| tecnica   | modelo              |   accuracy |   precision |   recall |   f1_score |   tempo_execucao_segundos |
|:----------|:--------------------|-----------:|------------:|---------:|-----------:|--------------------------:|
| TF-IDF    | Logistic Regression |   0.949939 |    0.95095  | 0.998712 |   0.974246 |                 0.185683  |
| Word2Vec  | Logistic Regression |   0.948718 |    0.954236 | 0.993561 |   0.973502 |                 0.0163219 |

## Melhor Modelo

TF-IDF (F1 = 0.9742)

## Tópicos LDA

### Tópico 0 — Experiência Geral e Narrativa

nao, peg, hist, jog, pra, voc, cad, fod, person, tud

### Tópico 1 — Recomendações Positivas

jog, bom, melhor, recom, ja, obr, perfeit, gost, prim, amig

### Tópico 2 — Avaliações Curtas e Multilíngues

top, gam, good, play, very, otim, jog, nic, legal, cool

### Tópico 3 — Reviews em Inglês

the, gam, and, i, it, of, to, is, you, thil

### Tópico 4 — História e Avaliações Positivas

jog, nao, hist, melhor, incri, faz, voc, tod, gost, so

## Observações

- O projeto comparou TF-IDF e Word2Vec.
- O LDA apresentou melhor interpretabilidade que o K-Means.
- O K-Means foi mantido apenas como experimento.

## Desafios Encontrados

- Inicialmente foram coletadas apenas 20 reviews para validar a pipeline.
- Após validação, foi implementado um scraper em lote.
- Foram coletadas 5.872 reviews de 10 jogos diferentes.
- Houve problemas com reviews duplicadas.
- Foi necessário corrigir inconsistências entre Word2Vec e os rótulos.
- O K-Means apresentou baixa interpretabilidade.
- O LDA foi adotado como abordagem principal para modelagem de tópicos.
