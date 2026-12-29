-- Execute em um banco PostgreSQL vazio.
BEGIN;

CREATE TABLE empresa (
    id integer PRIMARY KEY,
    nome varchar(10) NOT NULL
);

CREATE TABLE vagas (
    id integer PRIMARY KEY,
    cargo varchar(30) NOT NULL,
    empresa_id integer NOT NULL REFERENCES empresa (id)
);

CREATE TABLE candidatura (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    status varchar(10) NOT NULL,
    vaga_id integer NOT NULL REFERENCES vagas (id),
    data_candidatura date NOT NULL
);

-- Empresas e vagas fictícias para o primeiro cadastro pelo menu.
INSERT INTO empresa (id, nome) VALUES
    (1, 'ACME'),
    (2, 'Beta'),
    (3, 'Aurora');

INSERT INTO vagas (id, cargo, empresa_id) VALUES
    (10, 'Estágio Python', 1),
    (11, 'Estágio Dados', 1),
    (12, 'Estágio Python', 2),
    (13, 'Estágio Python', 1);

COMMIT;
