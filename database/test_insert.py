from connection import get_connection


def insert_review_teste():
    connection = get_connection()

    if not connection:
        print("Erro na conexão.")
        return

    cursor = connection.cursor()

    try:
        query = """
        INSERT INTO reviews_raw (
            review_id_steam,
            jogo_id,
            nome_jogo,
            texto_review,
            recomendado,
            idioma,
            horas_jogadas
        ) VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            "test_001",
            "game_001",
            "Counter-Strike",
            "Eu odeio esse jogo, mas não consigo parar de jogar",
            True,
            "portuguese",
            250.5
        )

        cursor.execute(query, values)
        connection.commit()

        print("Review inserida com sucesso.")

    except Exception as e:
        print(f"Erro ao inserir: {e}")

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    insert_review_teste()