-- Estrutura do banco controle_voos, organizada a partir do dump enviado.
-- Cria tabelas vazias: não inclui os registros presentes no dump.

BEGIN;

CREATE SCHEMA controle_voos;

CREATE TABLE controle_voos.companhias_aereas (
    id_companhia_aerea integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome varchar(100) NOT NULL,
    cnpj varchar(18) UNIQUE,
    telefone_contato varchar(19) NOT NULL,
    email varchar(100) NOT NULL UNIQUE
);

CREATE TABLE controle_voos.aeronaves (
    id_aeronave integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_companhia_aerea integer NOT NULL
        REFERENCES controle_voos.companhias_aereas (id_companhia_aerea),
    modelo varchar(50) NOT NULL,
    fabricante varchar(50) NOT NULL,
    ano_fabricacao integer NOT NULL,
    capacidade integer NOT NULL CHECK (capacidade > 0)
);

CREATE TABLE controle_voos.passageiros (
    id_passageiro integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cpf varchar(14) UNIQUE,
    nome varchar(255) NOT NULL,
    data_nascimento date NOT NULL,
    telefone varchar(19) NOT NULL,
    email varchar(100) NOT NULL UNIQUE,
    senha varchar(255) NOT NULL
);

CREATE TABLE controle_voos.usuarios_adm (
    id_usuario integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    adm_username varchar(100) NOT NULL,
    adm_email varchar(100) NOT NULL,
    adm_senha varchar(255) NOT NULL
);

CREATE TABLE controle_voos.voos (
    id_voo integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_aeronave integer NOT NULL
        REFERENCES controle_voos.aeronaves (id_aeronave),
    numero_voo varchar(10) NOT NULL UNIQUE
        DEFAULT (
            chr(65 + floor(random() * 26)::integer)
            || chr(65 + floor(random() * 26)::integer)
            || lpad(floor(random() * 10000)::integer::text, 4, '0')
        ),
    cidade_origem varchar(60) NOT NULL,
    cidade_destino varchar(60) NOT NULL,
    data_partida date NOT NULL,
    hora_partida time NOT NULL,
    portao_embarque varchar(5) NOT NULL,
    situacao varchar(12) NOT NULL DEFAULT 'programado'
        CHECK (situacao IN ('programado', 'cancelado', 'concluido')),
    valor_economica numeric(10, 2) NOT NULL
        CHECK (valor_economica >= 0),
    valor_executiva numeric(10, 2) NOT NULL
        CHECK (valor_executiva >= 0),
    CONSTRAINT numero_voo_formato
        CHECK (numero_voo ~ '^[A-Z]{2}[0-9]{4}$')
);

CREATE TABLE controle_voos.passagens (
    codigo_localizador varchar(6) PRIMARY KEY NOT NULL
        DEFAULT (
            chr(65 + floor(random() * 26)::integer)
            || chr(65 + floor(random() * 26)::integer)
            || chr(65 + floor(random() * 26)::integer)
            || floor(random() * 10)::integer::text
            || floor(random() * 10)::integer::text
            || floor(random() * 10)::integer::text
        ),
    id_passageiro integer NOT NULL
        REFERENCES controle_voos.passageiros (id_passageiro),
    id_voo integer NOT NULL
        REFERENCES controle_voos.voos (id_voo),
    assento varchar(4) NOT NULL,
    classe varchar(10) NOT NULL
        CHECK (classe IN ('economica', 'executiva')),
    valor numeric(10, 2) NOT NULL CHECK (valor >= 0),
    data_compra timestamp without time zone NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT assento_unico_por_voo UNIQUE (id_voo, assento)
);

COMMIT;
