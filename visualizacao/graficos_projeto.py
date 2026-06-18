import ast
import os
from collections import Counter
from wordcloud import WordCloud

import matplotlib.pyplot as plt
import pandas as pd


BENCHMARK_FILE = "datasets/resultados/benchmark_classificacao.csv"
PROCESSADO_FILE = "datasets/processado/reviews_processadas.csv"
TOPICOS_LDA_FILE = "datasets/resultados/topicos_lda.csv"

# OUTPUT_DIR = "datasets/resultados/graficos"

OUTPUT_DIR = "static/graficos"


def criar_pasta_saida():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def gerar_grafico_metricas():
    df = pd.read_csv(BENCHMARK_FILE)

    metricas = ["accuracy", "precision", "recall", "f1_score"]

    df_plot = df.set_index("tecnica")[metricas]

    ax = df_plot.plot(kind="bar", figsize=(10, 6))

    ax.set_title("Comparação de Métricas - TF-IDF vs Word2Vec")
    ax.set_xlabel("Técnica")
    ax.set_ylabel("Valor")
    ax.set_ylim(0, 1)

    plt.xticks(rotation=0)
    plt.tight_layout()

    output_file = os.path.join(OUTPUT_DIR, "comparacao_metricas.png")
    plt.savefig(output_file)
    plt.close()

    print(f"Gráfico salvo: {output_file}")


def gerar_grafico_tempo():
    df = pd.read_csv(BENCHMARK_FILE)

    ax = df.plot(
        x="tecnica",
        y="tempo_execucao_segundos",
        kind="bar",
        legend=False,
        figsize=(8, 5)
    )

    ax.set_title("Tempo de Execução por Técnica")
    ax.set_xlabel("Técnica")
    ax.set_ylabel("Tempo (segundos)")

    plt.xticks(rotation=0)
    plt.tight_layout()

    output_file = os.path.join(OUTPUT_DIR, "comparacao_tempo.png")
    plt.savefig(output_file)
    plt.close()

    print(f"Gráfico salvo: {output_file}")


def carregar_tokens(valor):
    try:
        tokens = ast.literal_eval(valor)

        if isinstance(tokens, list):
            return tokens

        return []

    except Exception:
        return []


def gerar_bag_of_words():
    df = pd.read_csv(PROCESSADO_FILE)

    contador = Counter()

    for valor in df["tokens"].fillna("[]"):
        tokens = carregar_tokens(valor)
        contador.update(tokens)

    termos_mais_comuns = contador.most_common(20)

    termos = [item[0] for item in termos_mais_comuns]
    frequencias = [item[1] for item in termos_mais_comuns]

    plt.figure(figsize=(10, 6))
    plt.barh(termos[::-1], frequencias[::-1])

    plt.title("Top 20 Termos Mais Frequentes no Corpus")
    plt.xlabel("Frequência")
    plt.ylabel("Termo")

    plt.tight_layout()

    output_file = os.path.join(OUTPUT_DIR, "bag_of_words.png")
    plt.savefig(output_file)
    plt.close()

    print(f"Gráfico salvo: {output_file}")

def gerar_wordcloud():
    df = pd.read_csv(PROCESSADO_FILE)

    todos_tokens = []

    for valor in df["tokens"].fillna("[]"):
        tokens = carregar_tokens(valor)
        todos_tokens.extend(tokens)

    texto = " ".join(todos_tokens)

    wordcloud = WordCloud(
        width=1200,
        height=700,
        background_color="white",
        collocations=False
    ).generate(texto)

    plt.figure(figsize=(12, 7))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("Nuvem de Palavras do Corpus")

    plt.tight_layout()

    output_file = os.path.join(OUTPUT_DIR, "wordcloud_corpus.png")
    plt.savefig(output_file)
    plt.close()

    print(f"Word Cloud salva: {output_file}")

def gerar_tabela_topicos_lda():
    if not os.path.exists(TOPICOS_LDA_FILE):
        print("Arquivo de tópicos LDA não encontrado. Pulando tabela de tópicos.")
        return

    df = pd.read_csv(TOPICOS_LDA_FILE)

    fig, ax = plt.subplots(figsize=(12, 4))
    ax.axis("off")

    tabela = ax.table(
        cellText=df.values,
        colLabels=df.columns,
        loc="center",
        cellLoc="left"
    )

    tabela.auto_set_font_size(False)
    tabela.set_fontsize(9)
    tabela.scale(1, 1.5)

    plt.title("Tópicos identificados pelo LDA")
    plt.tight_layout()

    output_file = os.path.join(OUTPUT_DIR, "topicos_lda.png")
    plt.savefig(output_file)
    plt.close()

    print(f"Gráfico salvo: {output_file}")


def gerar_graficos():
    criar_pasta_saida()

    gerar_grafico_metricas()
    gerar_grafico_tempo()
    gerar_bag_of_words()
    gerar_wordcloud()
    gerar_tabela_topicos_lda()

    print("\nVisualizações geradas com sucesso.")


if __name__ == "__main__":
    gerar_graficos()