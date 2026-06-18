import csv
from database.connection import get_connection


def export_reviews_to_csv(output_file="datasets/bruto/reviews_raw.csv"):
    connection = get_connection()

    if not connection:
        print("Erro ao conectar ao banco.")
        return

    cursor = connection.cursor(dictionary=True)

    try:
        query = """
        SELECT
            review_id_steam,
            jogo_id,
            nome_jogo,
            texto_review,
            recomendado,
            idioma,
            data_review,
            horas_jogadas,
            votos_uteis,
            votos_engracados,
            autor,
            data_coleta
        FROM reviews_raw
        """

        cursor.execute(query)
        reviews = cursor.fetchall()

        if not reviews:
            print("Nenhuma review encontrada para exportação.")
            return

        with open(output_file, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=reviews[0].keys())
            writer.writeheader()
            writer.writerows(reviews)

        print(f"CSV exportado com sucesso para: {output_file}")
        print(f"Total de reviews exportadas: {len(reviews)}")

    except Exception as e:
        print(f"Erro ao exportar CSV: {e}")

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    export_reviews_to_csv()