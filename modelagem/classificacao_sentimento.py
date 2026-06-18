import os
import time

import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split


PROCESSADO_FILE = "datasets/processado/reviews_processadas.csv"
TFIDF_FILE = "datasets/vetorizado/tfidf_matrix.csv"
WORD2VEC_FILE = "datasets/vetorizado/word2vec_matrix.csv"

OUTPUT_DIR = "datasets/resultados"
OUTPUT_FILE = "datasets/resultados/benchmark_classificacao.csv"


def carregar_rotulos():
    df = pd.read_csv(PROCESSADO_FILE)

    if "recomendado" not in df.columns:
        print("Coluna 'recomendado' não encontrada.")
        return None

    y = df["recomendado"].astype(bool).astype(int)

    return y


def avaliar_modelo(nome_tecnica, x, y):
    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.3,
        random_state=42,
        stratify=y
    )

    modelo = LogisticRegression(max_iter=1000)

    inicio = time.time()

    modelo.fit(x_train, y_train)
    predicoes = modelo.predict(x_test)

    fim = time.time()
    tempo_execucao = fim - inicio

    resultado = {
        "tecnica": nome_tecnica,
        "modelo": "Logistic Regression",
        "accuracy": accuracy_score(y_test, predicoes),
        "precision": precision_score(y_test, predicoes, zero_division=0),
        "recall": recall_score(y_test, predicoes, zero_division=0),
        "f1_score": f1_score(y_test, predicoes, zero_division=0),
        "tempo_execucao_segundos": tempo_execucao
    }

    return resultado


def executar_benchmark():
    if not os.path.exists(PROCESSADO_FILE):
        print(f"Arquivo não encontrado: {PROCESSADO_FILE}")
        return

    if not os.path.exists(TFIDF_FILE):
        print(f"Arquivo não encontrado: {TFIDF_FILE}")
        return

    if not os.path.exists(WORD2VEC_FILE):
        print(f"Arquivo não encontrado: {WORD2VEC_FILE}")
        return

    y = carregar_rotulos()

    if y is None:
        return

    x_tfidf = pd.read_csv(TFIDF_FILE)
    x_word2vec = pd.read_csv(WORD2VEC_FILE)

    if len(x_tfidf) != len(y):
        print("Erro: quantidade de linhas do TF-IDF diferente dos rótulos.")
        return

    if len(x_word2vec) != len(y):
        print("Erro: quantidade de linhas do Word2Vec diferente dos rótulos.")
        return

    resultados = []

    print("Executando benchmark com TF-IDF...")
    resultados.append(avaliar_modelo("TF-IDF", x_tfidf, y))

    print("Executando benchmark com Word2Vec...")
    resultados.append(avaliar_modelo("Word2Vec", x_word2vec, y))

    df_resultados = pd.DataFrame(resultados)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df_resultados.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")

    print("\nBenchmark concluído com sucesso.")
    print(df_resultados)
    print(f"\nResultados salvos em: {OUTPUT_FILE}")


if __name__ == "__main__":
    executar_benchmark()