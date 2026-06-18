import ast
import os

import numpy as np
import pandas as pd

from gensim.models import Word2Vec


INPUT_FILE = "datasets/processado/reviews_processadas.csv"
OUTPUT_DIR = "datasets/vetorizado"
OUTPUT_MATRIX = "datasets/vetorizado/word2vec_matrix.csv"
OUTPUT_MODEL = "datasets/vetorizado/word2vec.model"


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


def vetor_medio(tokens, modelo, tamanho_vetor):
    """
    Calcula o vetor médio de uma review com base nos vetores das palavras.
    """
    vetores = []

    for token in tokens:
        if token in modelo.wv:
            vetores.append(modelo.wv[token])

    if not vetores:
        return np.zeros(tamanho_vetor)

    return np.mean(vetores, axis=0)


def gerar_word2vec():
    if not os.path.exists(INPUT_FILE):
        print(f"Arquivo de entrada não encontrado: {INPUT_FILE}")
        return

    df = pd.read_csv(INPUT_FILE)

    if "tokens" not in df.columns:
        print("Coluna 'tokens' não encontrada no dataset processado.")
        return

    lista_tokens = df["tokens"].fillna("[]").apply(carregar_tokens).tolist()

    tokens_para_treino = [tokens for tokens in lista_tokens if len(tokens) > 0]

    if not tokens_para_treino:
        print("Nenhum token válido encontrado.")
        return

    tamanho_vetor = 50

    modelo = Word2Vec(
        sentences=tokens_para_treino,
        vector_size=tamanho_vetor,
        window=5,
        min_count=1,
        workers=4,
        sg=1,
        epochs=100
    )

    matriz_embeddings = []

    for tokens in lista_tokens:
        matriz_embeddings.append(vetor_medio(tokens, modelo, tamanho_vetor))

    df_embeddings = pd.DataFrame(
        matriz_embeddings,
        columns=[f"w2v_{i}" for i in range(tamanho_vetor)]
    )

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df_embeddings.to_csv(OUTPUT_MATRIX, index=False, encoding="utf-8")
    modelo.save(OUTPUT_MODEL)

    print("Vetorização Word2Vec concluída com sucesso.")
    print(f"Matriz Word2Vec salva em: {OUTPUT_MATRIX}")
    print(f"Modelo Word2Vec salvo em: {OUTPUT_MODEL}")
    print(f"Quantidade de documentos: {df_embeddings.shape[0]}")
    print(f"Dimensão dos vetores: {df_embeddings.shape[1]}")


if __name__ == "__main__":
    gerar_word2vec()