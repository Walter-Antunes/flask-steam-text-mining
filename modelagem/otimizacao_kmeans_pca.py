import pandas as pd

from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score


TFIDF_FILE = "datasets/vetorizado/tfidf_matrix.csv"

N_COMPONENTES = 50


def otimizar_kmeans_pca():
    print("Carregando matriz TF-IDF...")

    df_tfidf = pd.read_csv(TFIDF_FILE)

    print(f"Dimensões originais: {df_tfidf.shape}")

    print("\nAplicando PCA...")

    pca = PCA(
        n_components=N_COMPONENTES,
        random_state=42
    )

    x_pca = pca.fit_transform(df_tfidf)

    print(f"Dimensões após PCA: {x_pca.shape}")

    resultados = []

    print("\nTestando valores de K...\n")

    for k in range(2, 16):
        modelo = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )

        clusters = modelo.fit_predict(x_pca)

        score = silhouette_score(
            x_pca,
            clusters
        )

        resultados.append((k, score))

        print(
            f"K = {k} | Silhouette = {score:.4f}"
        )

    print("\n=== MELHORES RESULTADOS ===")

    resultados.sort(
        key=lambda x: x[1],
        reverse=True
    )

    for k, score in resultados[:5]:
        print(
            f"K = {k} | Silhouette = {score:.4f}"
        )


if __name__ == "__main__":
    otimizar_kmeans_pca()