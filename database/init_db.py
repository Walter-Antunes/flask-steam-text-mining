from connection import get_connection


def execute_schema():
    connection = get_connection()

    if not connection:
        print("Erro na conexão.")
        return

    cursor = connection.cursor()

    try:
        with open("database/schema_reviews.sql", "r", encoding="utf-8") as file:
            sql_script = file.read()

        # separa comandos por ;
        commands = sql_script.split(";")

        for command in commands:
            command = command.strip()
            if command:
                cursor.execute(command)

        connection.commit()
        print("Tabelas criadas com sucesso.")

    except Exception as e:
        print(f"Erro ao executar o schema: {e}")

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    execute_schema()