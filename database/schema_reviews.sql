CREATE TABLE IF NOT EXISTS reviews_raw (
    id INT AUTO_INCREMENT PRIMARY KEY,
    review_id_steam VARCHAR(100) NOT NULL UNIQUE,
    jogo_id VARCHAR(50) NOT NULL,
    nome_jogo VARCHAR(255) NOT NULL,
    texto_review TEXT NOT NULL,
    recomendado BOOLEAN NOT NULL,
    idioma VARCHAR(20),
    data_review DATETIME,
    horas_jogadas DECIMAL(10,2),
    votos_uteis INT DEFAULT 0,
    votos_engracados INT DEFAULT 0,
    autor VARCHAR(150),
    data_coleta DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS reviews_processadas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    review_id_steam VARCHAR(100) NOT NULL UNIQUE,
    texto_limpo TEXT NOT NULL,
    tokens TEXT,
    corpus TEXT,
    processado_em DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_review_processada
        FOREIGN KEY (review_id_steam)
        REFERENCES reviews_raw(review_id_steam)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);