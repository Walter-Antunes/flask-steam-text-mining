import ast
import os

import pandas as pd

from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score


PROCESSADO_FILE = "datasets/processado/reviews_processadas.csv"
TFIDF_FILE = "datasets/vetorizado/tfidf_matrix.csv"

OUTPUT_DIR = "datasets/resultados"
OUTPUT_FILE = "datasets/resultados/clusters_kmeans.csv"
OUTPUT_TERMS_FILE = "datasets/resultados/termos_clusters_kmeans.csv"

N_CLUSTERS = 3
N_COMPONENTES_PCA = 50
MIN_TOKENS_CLUSTER = 5


def contar_tokens(valor):
    """
    Conta quantos tokens existem na coluna tokens.
    """
    try:
        tokens = ast.literal_eval(valor)

        if isinstance(tokens, list):
            return len(tokens)

        return 0

    except Exception:
        return 0


def carregar_dados():
    if not os.path.exists(PROCESSADO_FILE):
        print(f"Arquivo não encontrado: {PROCESSADO_FILE}")
        return None, None

    if not os.path.exists(TFIDF_FILE):
        print(f"Arquivo não encontrado: {TFIDF_FILE}")
        return None, None

    df_reviews = pd.read_csv(PROCESSADO_FILE)
    df_tfidf = pd.read_csv(TFIDF_FILE)

    if len(df_reviews) != len(df_tfidf):
        print("Erro: quantidade de reviews diferente da matriz TF-IDF.")
        return None, None

    return df_reviews, df_tfidf


def executar_kmeans():
    df_reviews, df_tfidf = carregar_dados()

    if df_reviews is None or df_tfidf is None:
        return

    print("Filtrando reviews com pouco conteúdo textual...")

    df_reviews["qtd_tokens"] = df_reviews["tokens"].apply(contar_tokens)

    indices_validos = df_reviews[df_reviews["qtd_tokens"] >= MIN_TOKENS_CLUSTER].index

    df_reviews_filtrado = df_reviews.loc[indices_validos].copy()
    df_tfidf_filtrado = df_tfidf.loc[indices_validos].copy()

    print(f"Reviews originais: {len(df_reviews)}")
    print(f"Reviews usadas no K-Means: {len(df_reviews_filtrado)}")
    print(f"Reviews removidas do K-Means: {len(df_reviews) - len(df_reviews_filtrado)}")

    print("\nAplicando PCA...")

    pca = PCA(
        n_components=N_COMPONENTES_PCA,
        random_state=42
    )

    x_pca = pca.fit_transform(df_tfidf_filtrado)

    print("Executando K-Means final...")

    modelo = KMeans(
        n_clusters=N_CLUSTERS,
        random_state=42,
        n_init=10
    )

    clusters = modelo.fit_predict(x_pca)

    df_reviews_filtrado["cluster"] = clusters

    silhouette = silhouette_score(x_pca, clusters)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df_reviews_filtrado.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")

    centros_tfidf = []

    for cluster_id in range(N_CLUSTERS):
        indices_cluster = df_reviews_filtrado[df_reviews_filtrado["cluster"] == cluster_id].index

        centro = df_tfidf_filtrado.loc[indices_cluster].mean(axis=0)
        centros_tfidf.append(centro)

    linhas_termos = []

    for cluster_id, centro in enumerate(centros_tfidf):
        termos_top = centro.sort_values(ascending=False).head(10).index.tolist()

        linhas_termos.append({
            "cluster": cluster_id,
            "termos_principais": ", ".join(termos_top),
            "quantidade_reviews": int((df_reviews_filtrado["cluster"] == cluster_id).sum())
        })

    df_termos = pd.DataFrame(linhas_termos)
    df_termos.to_csv(OUTPUT_TERMS_FILE, index=False, encoding="utf-8")

    print("\nClusterização K-Means final concluída com sucesso.")
    print(f"Arquivo com reviews clusterizadas: {OUTPUT_FILE}")
    print(f"Arquivo com termos por cluster: {OUTPUT_TERMS_FILE}")
    print(f"Silhouette Score: {silhouette:.4f}")
    print("\nDistribuição dos clusters:")
    print(df_reviews_filtrado["cluster"].value_counts().sort_index())


if __name__ == "__main__":
    executar_kmeans()