import ast
import os
import time

import pandas as pd

from gensim.corpora import Dictionary
from gensim.models import CoherenceModel, LdaModel


PROCESSADO_FILE = "datasets/processado/reviews_processadas.csv"

OUTPUT_DIR = "datasets/resultados"
OUTPUT_TOPICOS = "datasets/resultados/topicos_lda.csv"
OUTPUT_DOCUMENTOS = "datasets/resultados/documentos_lda.csv"

N_TOPICOS = 5
N_PALAVRAS_TOPICO = 10


def carregar_tokens(valor):
    """
    Converte a coluna tokens, salva como string, de volta para lista Python.
    """
    try:
        tokens = ast.literal_eval(valor)

        if isinstance(tokens, list):
            return tokens

        return []

    except Exception:
        return []


def preparar_corpus(df):
    """
    Prepara o dicionário e o corpus no formato usado pelo Gensim.
    """
    lista_tokens = df["tokens"].fillna("[]").apply(carregar_tokens).tolist()

    lista_tokens = [tokens for tokens in lista_tokens if len(tokens) > 0]

    dicionario = Dictionary(lista_tokens)

    dicionario.filter_extremes(
        no_below=5,
        no_above=0.5
    )

    corpus = [dicionario.doc2bow(tokens) for tokens in lista_tokens]

    return lista_tokens, dicionario, corpus


def executar_lda():
    if not os.path.exists(PROCESSADO_FILE):
        print(f"Arquivo não encontrado: {PROCESSADO_FILE}")
        return

    df = pd.read_csv(PROCESSADO_FILE)

    if "tokens" not in df.columns:
        print("Coluna 'tokens' não encontrada.")
        return

    print("Preparando corpus para LDA...")

    lista_tokens, dicionario, corpus = preparar_corpus(df)

    if len(dicionario) == 0:
        print("Dicionário vazio após filtragem.")
        return

    print(f"Documentos utilizados: {len(lista_tokens)}")
    print(f"Termos no dicionário: {len(dicionario)}")

    print("\nTreinando modelo LDA...")

    inicio = time.time()

    modelo_lda = LdaModel(
        corpus=corpus,
        id2word=dicionario,
        num_topics=N_TOPICOS,
        random_state=42,
        passes=10,
        iterations=100,
        alpha="auto",
        eta="auto"
    )

    fim = time.time()
    tempo_execucao = fim - inicio

    coherence_model = CoherenceModel(
        model=modelo_lda,
        texts=lista_tokens,
        dictionary=dicionario,
        coherence="c_v"
    )

    coherence = coherence_model.get_coherence()

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    linhas_topicos = []

    print("\n=== TÓPICOS ENCONTRADOS ===")

    for topic_id in range(N_TOPICOS):
        palavras = modelo_lda.show_topic(
            topic_id,
            topn=N_PALAVRAS_TOPICO
        )

        termos = [termo for termo, peso in palavras]

        linhas_topicos.append({
            "topico": topic_id,
            "termos_principais": ", ".join(termos)
        })

        print(f"Tópico {topic_id}: {', '.join(termos)}")

    df_topicos = pd.DataFrame(linhas_topicos)
    df_topicos.to_csv(OUTPUT_TOPICOS, index=False, encoding="utf-8")

    documentos = []

    for i, bow in enumerate(corpus):
        distribuicao = modelo_lda.get_document_topics(bow)

        topico_dominante = max(
            distribuicao,
            key=lambda x: x[1]
        )[0]

        documentos.append({
            "indice_documento": i,
            "topico_dominante": topico_dominante
        })

    df_documentos = pd.DataFrame(documentos)
    df_documentos.to_csv(OUTPUT_DOCUMENTOS, index=False, encoding="utf-8")

    print("\nLDA concluído com sucesso.")
    print(f"Arquivo de tópicos: {OUTPUT_TOPICOS}")
    print(f"Arquivo de documentos: {OUTPUT_DOCUMENTOS}")
    print(f"Coherence Score: {coherence:.4f}")
    print(f"Tempo de execução: {tempo_execucao:.4f} segundos")


if __name__ == "__main__":
    executar_lda()