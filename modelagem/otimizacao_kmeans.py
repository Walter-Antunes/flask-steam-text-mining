import pandas as pd

from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


TFIDF_FILE = "datasets/vetorizado/tfidf_matrix.csv"


def otimizar_kmeans():
    df_tfidf = pd.read_csv(TFIDF_FILE)

    resultados = []

    print("Testando valores de K...\n")

    for k in range(2, 16):
        modelo = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )

        clusters = modelo.fit_predict(df_tfidf)

        score = silhouette_score(df_tfidf, clusters)

        resultados.append((k, score))

        print(f"K = {k} | Silhouette = {score:.4f}")

    print("\n=== MELHORES RESULTADOS ===")

    resultados.sort(
        key=lambda x: x[1],
        reverse=True
    )

    for k, score in resultados[:5]:
        print(f"K = {k} | Silhouette = {score:.4f}")


if __name__ == "__main__":
    otimizar_kmeans()