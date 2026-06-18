import os

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer


INPUT_FILE = "datasets/processado/reviews_processadas.csv"
OUTPUT_DIR = "datasets/vetorizado"
OUTPUT_MATRIX = "datasets/vetorizado/tfidf_matrix.csv"
OUTPUT_FEATURES = "datasets/vetorizado/tfidf_features.csv"


def gerar_tfidf():
    if not os.path.exists(INPUT_FILE):
        print(f"Arquivo de entrada não encontrado: {INPUT_FILE}")
        return

    df = pd.read_csv(INPUT_FILE)

    if "corpus" not in df.columns:
        print("Coluna 'corpus' não encontrada no dataset processado.")
        return

    corpus = df["corpus"].fillna("").astype(str)

    vectorizer = TfidfVectorizer(
        max_features=1000,
        min_df=1
    )

    matriz_tfidf = vectorizer.fit_transform(corpus)

    nomes_features = vectorizer.get_feature_names_out()

    df_tfidf = pd.DataFrame(
        matriz_tfidf.toarray(),
        columns=nomes_features
    )

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df_tfidf.to_csv(OUTPUT_MATRIX, index=False, encoding="utf-8")

    pd.DataFrame({"termo": nomes_features}).to_csv(
        OUTPUT_FEATURES,
        index=False,
        encoding="utf-8"
    )

    print("Vetorização TF-IDF concluída com sucesso.")
    print(f"Matriz TF-IDF salva em: {OUTPUT_MATRIX}")
    print(f"Features salvas em: {OUTPUT_FEATURES}")
    print(f"Quantidade de documentos: {df_tfidf.shape[0]}")
    print(f"Quantidade de termos/features: {df_tfidf.shape[1]}")


if __name__ == "__main__":
    gerar_tfidf()