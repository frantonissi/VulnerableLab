--O schema.sql fica responsável por criar as tabelas.


CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY,
    usuario TEXT,
    papel TEXT NOT NULL DEFAULT 'comum',
    senha TEXT,
    nota_privada TEXT
);
    

CREATE TABLE IF NOT EXISTS comentarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    autor TEXT NOT NULL,
    conteudo TEXT NOT NULL,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);


create table if not exists segredos (
    id integer primary key AUTOINCREMENT,
    nome text not null,
    valor text not null 
)