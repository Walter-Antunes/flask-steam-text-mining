## 🧠 Mineração de Texto (Text Mining)

Este projeto é uma evolução de um sistema de scraping e dashboard, expandido para mineração de texto e análise de reviews.

Módulo responsável por:

- Coleta de reviews de jogos da Steam
- Armazenamento em banco de dados MySQL
- Pré-processamento textual
- Vetorização TF-IDF e Word2Vec
- Classificação de sentimento
- Modelagem de tópicos com LDA
- Geração de visualizações
- Dashboard interativo para análise dos resultados

## 📂 Estrutura do Projeto

- scraping/ → coleta automatizada de reviews da Steam
- database/ → conexão, schema e persistência de dados
- text_mining/ → exportação, pré-processamento e vetorização textual
- modelagem/ → classificação de sentimento, LDA e experimentos de clusterização
- visualizacao/ → geração de gráficos e visualizações
- datasets/ → datasets bruto, processado, vetorizado e resultados
- logs/ → registros de execução (uso futuro)
- tests/ → testes automatizados (uso futuro)
- templates/ → páginas HTML do dashboard
- static/ → gráficos e recursos visuais do dashboard
- relatorio/ → geração automática de relatórios

## ▶️ Como Executar

### 1. Criar ambiente virtual (Se não feito anteriormente)
```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Instalar dependências
```bash
pip install -r requirements.txt
```

### 3. Criar banco no MySQL
```bash
CREATE DATABASE steam_text_mining;
```

### 4. Configurar conexão
```bash
python -m database.connection
```

### 5. Criar tabelas
```bash
python -m database.init_db
```

### 6. Coleta em lote de reviews

Para coletar reviews de múltiplos jogos da Steam:

```bash
python -m scraping.steam_reviews_batch_scraper
```

O script coleta reviews em português de diferentes jogos e salva os registros na tabela:

```text
reviews_raw
```

A coleta utiliza paginação da API pública da Steam e evita duplicação por meio do identificador único da review.

### 7. Exportar reviews para CSV

Para exportar as reviews armazenadas no banco:

```bash
python -m text_mining.export_reviews_csv
```

O arquivo será salvo em:

```text
datasets/bruto/reviews_raw.csv
```

### 8. Gerar dataset processado (Corpus)

Para aplicar o preprocessamento textual:

```bash
python -m text_mining.preprocessamento
```

O sistema realiza:

- conversão para minúsculas
- remoção de acentos
- remoção de pontuação
- remoção de números
- remoção de espaços extras
- tokenização
- remoção de stopwords
- stemming
- descarte de reviews inválidas

O dataset processado será salvo em:

```text
datasets/processado/reviews_processadas.csv
```

### 9. Gerar vetorização TF-IDF

Para transformar o corpus processado em uma matriz numérica utilizando TF-IDF:

```bash
python -m text_mining.vectorizacao_tfidf
```

O processo gera os arquivos:

```text
datasets/vetorizado/tfidf_matrix.csv
datasets/vetorizado/tfidf_features.csv
```

### 10. Gerar vetorização Word2Vec

Para gerar embeddings utilizando Word2Vec:

```bash
python -m text_mining.vectorizacao_word2vec
```

O processo gera os arquivos:

```text
datasets/vetorizado/word2vec_matrix.csv
datasets/vetorizado/word2vec.model
```

A matriz Word2Vec representa cada review através da média dos vetores das palavras presentes no corpus.

### 11. Benchmark de classificação de sentimento

Para comparar TF-IDF e Word2Vec utilizando Logistic Regression:

```bash
python -m modelagem.classificacao_sentimento
```

O processo gera o arquivo:

```text
datasets/resultados/benchmark_classificacao.csv
```

As métricas avaliadas incluem:

- Accuracy
- Precision
- Recall
- F1-Score
- Tempo de execução

O benchmark permite comparar diferentes representações vetoriais aplicadas à tarefa de classificação de sentimento das reviews da Steam.

### 12. Modelagem de tópicos com LDA

Para identificar tópicos recorrentes nas reviews processadas:

```bash
python -m modelagem.modelagem_topicos_lda
```

### 13. Gerar visualizações dos resultados

Para gerar automaticamente os gráficos utilizados na análise dos resultados:

```bash
python -m visualizacao.graficos_projeto
```

### 14. Gerar relatório automático

```bash
python -m relatorio.gerar_relatorio
```

Arquivo gerado:

```text
datasets/resultados/relatorios/relatorio_projeto.md
```

---

### 15. Executar Dashboard

```bash
python app.py
```

Acesse:

```text
http://127.0.0.1:5000
```

O dashboard apresenta:

- Métricas do benchmark
- Comparação TF-IDF x Word2Vec
- Word Cloud
- Bag of Words
- Tópicos identificados pelo LDA
- Indicadores gerais do projeto

---

## 🔄 Pipeline de Dados

```text
Steam API
↓
Coleta de Reviews
↓
Banco MySQL
↓
Exportação CSV
↓
Pré-processamento NLP
↓
Corpus Processado
↓
TF-IDF
↓
Word2Vec
↓
Classificação de Sentimento
↓
Benchmark
↓
LDA
↓
Visualizações
↓
Dashboard
↓
Relatório
```

---

## ⚠️ Observações

Mesmo filtrando reviews em português, os dados podem conter:

- textos em outros idiomas
- spam
- ruído textual
- inconsistências entre texto e avaliação

Esses fatores fazem parte do processo real de mineração de texto.

## 📊 Resultados Obtidos

Base utilizada:

```text
5872 reviews coletadas
5459 reviews processadas
```

-> Benchmark de classificação:

| Técnica | Accuracy | F1-Score |
|----------|----------|----------|
| TF-IDF | 94,99% | 97,42% |
| Word2Vec | 94,87% | 97,35% |

Conclusão preliminar:

- Ambas as técnicas apresentaram desempenho semelhante.
- TF-IDF obteve o melhor resultado geral.
- Word2Vec apresentou menor tempo de execução.

-> Modelagem de Tópicos (LDA):

Resultado obtido:

```text
Coherence Score: 0.6526
```

Tópicos identificados:

- Experiência Geral e Narrativa
- Recomendações Positivas
- Avaliações Curtas e Multilíngues
- Reviews em Inglês
- História e Avaliações Positivas

-> Dashboard Interativo

O projeto disponibiliza um dashboard web desenvolvido em Flask contendo:

- Indicadores gerais do projeto;
- Benchmark entre TF-IDF e Word2Vec;
- Comparação gráfica das métricas;
- Comparação do tempo de execução;
- Bag of Words;
- Word Cloud;
- Tópicos identificados pelo modelo LDA.