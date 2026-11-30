--
-- PostgreSQL database dump
--

\restrict 4FJzk6Bjy4qdC0YmuQ05Cuha1i1s60EBRLJzh2nsEflaLW9qdc52QfCBjqam5oI

-- Dumped from database version 16.15 (Debian 16.15-1.pgdg13+2)
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: controle_voos; Type: SCHEMA; Schema: -; Owner: admin
--

CREATE SCHEMA controle_voos;


ALTER SCHEMA controle_voos OWNER TO admin;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: aeronaves; Type: TABLE; Schema: controle_voos; Owner: admin
--

CREATE TABLE controle_voos.aeronaves (
    id_aeronave integer NOT NULL,
    id_companhia_aerea integer NOT NULL,
    modelo character varying(50) NOT NULL,
    fabricante character varying(50) NOT NULL,
    ano_fabricacao integer NOT NULL,
    capacidade integer NOT NULL,
    CONSTRAINT aeronaves_capacidade_check CHECK ((capacidade > 0))
);


ALTER TABLE controle_voos.aeronaves OWNER TO admin;

--
-- Name: aeronaves_id_aeronave_seq; Type: SEQUENCE; Schema: controle_voos; Owner: admin
--

ALTER TABLE controle_voos.aeronaves ALTER COLUMN id_aeronave ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME controle_voos.aeronaves_id_aeronave_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: companhias_aereas; Type: TABLE; Schema: controle_voos; Owner: admin
--

CREATE TABLE controle_voos.companhias_aereas (
    id_companhia_aerea integer NOT NULL,
    nome character varying(100) NOT NULL,
    cnpj character varying(18),
    telefone_contato character varying(19) NOT NULL,
    email character varying(100) NOT NULL
);


ALTER TABLE controle_voos.companhias_aereas OWNER TO admin;

--
-- Name: companhias_aereas_id_companhia_aerea_seq; Type: SEQUENCE; Schema: controle_voos; Owner: admin
--

ALTER TABLE controle_voos.companhias_aereas ALTER COLUMN id_companhia_aerea ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME controle_voos.companhias_aereas_id_companhia_aerea_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: passageiros; Type: TABLE; Schema: controle_voos; Owner: admin
--

CREATE TABLE controle_voos.passageiros (
    id_passageiro integer NOT NULL,
    cpf character varying(14),
    nome character varying(255) NOT NULL,
    data_nascimento date NOT NULL,
    telefone character varying(19) NOT NULL,
    email character varying(100) NOT NULL,
    senha character varying(255) NOT NULL
);


ALTER TABLE controle_voos.passageiros OWNER TO admin;

--
-- Name: passageiros_id_passageiro_seq; Type: SEQUENCE; Schema: controle_voos; Owner: admin
--

ALTER TABLE controle_voos.passageiros ALTER COLUMN id_passageiro ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME controle_voos.passageiros_id_passageiro_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: passagens; Type: TABLE; Schema: controle_voos; Owner: admin
--

CREATE TABLE controle_voos.passagens (
    codigo_localizador character varying(6) DEFAULT (((((chr((65 + (floor((random() * (26)::double precision)))::integer)) || chr((65 + (floor((random() * (26)::double precision)))::integer))) || chr((65 + (floor((random() * (26)::double precision)))::integer))) || ((floor((random() * (10)::double precision)))::integer)::text) || ((floor((random() * (10)::double precision)))::integer)::text) || ((floor((random() * (10)::double precision)))::integer)::text) NOT NULL,
    id_passageiro integer NOT NULL,
    id_voo integer NOT NULL,
    assento character varying(4) NOT NULL,
    classe character varying(10) NOT NULL,
    valor numeric(10,2) NOT NULL,
    data_compra timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT passagens_classe_check CHECK (((classe)::text = ANY ((ARRAY['economica'::character varying, 'executiva'::character varying])::text[]))),
    CONSTRAINT passagens_valor_check CHECK ((valor >= (0)::numeric))
);


ALTER TABLE controle_voos.passagens OWNER TO admin;

--
-- Name: usuarios_adm; Type: TABLE; Schema: controle_voos; Owner: admin
--

CREATE TABLE controle_voos.usuarios_adm (
    id_usuario integer NOT NULL,
    adm_username character varying(100) NOT NULL,
    adm_email character varying(100) NOT NULL,
    adm_senha character varying(255) NOT NULL
);


ALTER TABLE controle_voos.usuarios_adm OWNER TO admin;

--
-- Name: usuarios_adm_id_usuario_seq; Type: SEQUENCE; Schema: controle_voos; Owner: admin
--

ALTER TABLE controle_voos.usuarios_adm ALTER COLUMN id_usuario ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME controle_voos.usuarios_adm_id_usuario_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: voos; Type: TABLE; Schema: controle_voos; Owner: admin
--

CREATE TABLE controle_voos.voos (
    id_voo integer NOT NULL,
    id_aeronave integer NOT NULL,
    numero_voo character varying(10) DEFAULT ((chr((65 + (floor((random() * (26)::double precision)))::integer)) || chr((65 + (floor((random() * (26)::double precision)))::integer))) || lpad(((floor((random() * (10000)::double precision)))::integer)::text, 4, '0'::text)) NOT NULL,
    cidade_origem character varying(60) NOT NULL,
    cidade_destino character varying(60) NOT NULL,
    data_partida date NOT NULL,
    hora_partida time without time zone NOT NULL,
    portao_embarque character varying(5) NOT NULL,
    situacao character varying(12) DEFAULT 'programado'::character varying NOT NULL,
    valor_economica numeric(10,2),
    valor_executiva numeric(10,2),
    CONSTRAINT numero_voo_formato CHECK (((numero_voo)::text ~ '^[A-Z]{2}[0-9]{4}$'::text)),
    CONSTRAINT voos_situacao_check CHECK (((situacao)::text = ANY ((ARRAY['programado'::character varying, 'cancelado'::character varying, 'concluido'::character varying])::text[]))),
    CONSTRAINT voos_valor_economica_check CHECK (((valor_economica IS NULL) OR (valor_economica >= (0)::numeric))),
    CONSTRAINT voos_valor_executiva_check CHECK (((valor_executiva IS NULL) OR (valor_executiva >= (0)::numeric)))
);


ALTER TABLE controle_voos.voos OWNER TO admin;

--
-- Name: voos_id_voo_seq; Type: SEQUENCE; Schema: controle_voos; Owner: admin
--

ALTER TABLE controle_voos.voos ALTER COLUMN id_voo ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME controle_voos.voos_id_voo_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Data for Name: aeronaves; Type: TABLE DATA; Schema: controle_voos; Owner: admin
--

COPY controle_voos.aeronaves (id_aeronave, id_companhia_aerea, modelo, fabricante, ano_fabricacao, capacidade) FROM stdin;
1	1	AL1110	Boeing	2011	201
2	2	A320	Airbus	2018	180
3	3	737-800	Boeing	2017	186
\.


--
-- Data for Name: companhias_aereas; Type: TABLE DATA; Schema: controle_voos; Owner: admin
--

COPY controle_voos.companhias_aereas (id_companhia_aerea, nome, cnpj, telefone_contato, email) FROM stdin;
1	GOL	1224124	1224124	GOL
2	Azul do Mar Linhas Aéreas	00.000.000/0001-00	(82) 3000-1000	contato@azuldomar.example.com
3	Sol Nordeste Aviação	11.111.111/0001-11	(81) 3000-2000	contato@solnordeste.example.com
\.


--
-- Data for Name: passageiros; Type: TABLE DATA; Schema: controle_voos; Owner: admin
--

COPY controle_voos.passageiros (id_passageiro, cpf, nome, data_nascimento, telefone, email, senha) FROM stdin;
2	122412412412	bruno	2001-01-25	81273931412	bruno	bruno
1	134124124124	Ana	1999-02-25	829812412412	ana	a
3	000.000.000-00	Ana Exemplo	1998-04-12	(82) 99999-1001	ana@example.com	teste123
4	111.111.111-11	Bruno Exemplo	2001-09-27	(82) 99999-1002	bruno@example.com	teste123
5	13123123123	Miguel	2001-01-01	813812389	miguel@miguel.com	m
7	10000000000	Danilo	2001-12-31	81933333333	danilo@danilo.com	$argon2id$v=19$m=65536,t=3,p=4$gl2FueKPEkn6u9dtKp4HUg$KgFxEwVTWZrPLNhE7jsPZ+GbJQGOIqfmpyd2BrWeIqo
8	00000000000	Wagner	2004-11-01	82900000000	wagner@gmail.com	$argon2id$v=19$m=65536,t=3,p=4$piT6d2jyaxcWkPruiZqVcw$qwJRaSOW0t7HxPL8InkJpJYqsZwBBLRwhT3Pmxflhes
9	00011122234	Passion Da Silva	2001-02-26	11 912345678	passion@passion.com	$argon2id$v=19$m=65536,t=3,p=4$dhtfBwfSgKB5dPcCKz8rDQ$UdzCTtkRhcA5Uk7yIORxSjvhT751NA6sDJOrSi5D/S0
10	11111111111	Wagner professor	2026-12-30	11 444444444	wagner@wagner.com	$argon2id$v=19$m=65536,t=3,p=4$ja/5en3PMDHhCXjYnW9jzQ$YxoJ3TvnQPaHobcd+av89A8X3z0RkeepPfk49K4WXGc
11	00011122233	Lucca Lucca	2007-12-30	82911111111	lucca@lucca.com	$argon2id$v=19$m=65536,t=3,p=4$NJhpOqnXw+AUyMwTloTLTA$L1YK5r8x1mf9mEnT9yLpIS2u8G8ToJvAIECmw9wjudk
12	12345678900	Carlos Vitor	2001-12-31	1123131232	carlos@carlos.com	$argon2id$v=19$m=65536,t=3,p=4$EvxGuNmTyARZFW3pOe5EoQ$WpCK8lWGw0TAJ05vrEBnznOxM7zq0ZWg+x7z4OvFi6M
\.


--
-- Data for Name: passagens; Type: TABLE DATA; Schema: controle_voos; Owner: admin
--

COPY controle_voos.passagens (codigo_localizador, id_passageiro, id_voo, assento, classe, valor, data_compra) FROM stdin;
\.


--
-- Data for Name: usuarios_adm; Type: TABLE DATA; Schema: controle_voos; Owner: admin
--

COPY controle_voos.usuarios_adm (id_usuario, adm_username, adm_email, adm_senha) FROM stdin;
9	admin	admin	$argon2id$v=19$m=65536,t=3,p=4$jqYRIRD4kKeuj5ywSoRXNQ$nA7GOPB6b9g30xmxiEiLcWEwgmsZ5yvwUkXgb65UR9E
10	Wagner	wagner@wagner.com	$argon2id$v=19$m=65536,t=3,p=4$SaIYhtDv6yhHZfYtajMU/g$53uZ2d4C9x6PJ91TxVNqs5HjBTN39Rx3/n6wVpD6cWA
11	Lucca	lucca@lucca.com	$argon2id$v=19$m=65536,t=3,p=4$RPOcCfFGI7ZP1VzLSRL8Tw$ExtwJV5dqCD56Zkqmn500/n7sNjqQ4fYBRdQHyvY798
12	vinicius	vinigooncalves@gmail.com	$argon2id$v=19$m=65536,t=3,p=4$TcnsXOylSZyQZPvOXHC33w$DOFKFoZJz1fAkJg6Ah2an1ZT/nFYcs7h3P+qUMAOCwo
\.


--
-- Data for Name: voos; Type: TABLE DATA; Schema: controle_voos; Owner: admin
--

COPY controle_voos.voos (id_voo, id_aeronave, numero_voo, cidade_origem, cidade_destino, data_partida, hora_partida, portao_embarque, situacao, valor_economica, valor_executiva) FROM stdin;
4	3	SN2301	Maceió	Salvador	2027-02-03	14:10:00	C1	programado	399.90	899.00
2	2	AM1201	Coururipe	Recife	2027-01-15	09:30:00	A3	programado	249.90	899.00
\.


--
-- Name: aeronaves_id_aeronave_seq; Type: SEQUENCE SET; Schema: controle_voos; Owner: admin
--

SELECT pg_catalog.setval('controle_voos.aeronaves_id_aeronave_seq', 7, true);


--
-- Name: companhias_aereas_id_companhia_aerea_seq; Type: SEQUENCE SET; Schema: controle_voos; Owner: admin
--

SELECT pg_catalog.setval('controle_voos.companhias_aereas_id_companhia_aerea_seq', 8, true);


--
-- Name: passageiros_id_passageiro_seq; Type: SEQUENCE SET; Schema: controle_voos; Owner: admin
--

SELECT pg_catalog.setval('controle_voos.passageiros_id_passageiro_seq', 12, true);


--
-- Name: usuarios_adm_id_usuario_seq; Type: SEQUENCE SET; Schema: controle_voos; Owner: admin
--

SELECT pg_catalog.setval('controle_voos.usuarios_adm_id_usuario_seq', 12, true);


--
-- Name: voos_id_voo_seq; Type: SEQUENCE SET; Schema: controle_voos; Owner: admin
--

SELECT pg_catalog.setval('controle_voos.voos_id_voo_seq', 11, true);


--
-- Name: aeronaves aeronaves_pkey; Type: CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.aeronaves
    ADD CONSTRAINT aeronaves_pkey PRIMARY KEY (id_aeronave);


--
-- Name: passagens assento_unico_por_voo; Type: CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.passagens
    ADD CONSTRAINT assento_unico_por_voo UNIQUE (id_voo, assento);


--
-- Name: companhias_aereas companhias_aereas_cnpj_key; Type: CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.companhias_aereas
    ADD CONSTRAINT companhias_aereas_cnpj_key UNIQUE (cnpj);


--
-- Name: companhias_aereas companhias_aereas_pkey; Type: CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.companhias_aereas
    ADD CONSTRAINT companhias_aereas_pkey PRIMARY KEY (id_companhia_aerea);


--
-- Name: voos numero_voo_unico; Type: CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.voos
    ADD CONSTRAINT numero_voo_unico UNIQUE (numero_voo);


--
-- Name: passageiros passageiros_cpf_key; Type: CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.passageiros
    ADD CONSTRAINT passageiros_cpf_key UNIQUE (cpf);


--
-- Name: passageiros passageiros_pkey; Type: CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.passageiros
    ADD CONSTRAINT passageiros_pkey PRIMARY KEY (id_passageiro);


--
-- Name: passagens passagens_pkey; Type: CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.passagens
    ADD CONSTRAINT passagens_pkey PRIMARY KEY (codigo_localizador);


--
-- Name: usuarios_adm usuarios_adm_pkey; Type: CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.usuarios_adm
    ADD CONSTRAINT usuarios_adm_pkey PRIMARY KEY (id_usuario);


--
-- Name: voos voos_pkey; Type: CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.voos
    ADD CONSTRAINT voos_pkey PRIMARY KEY (id_voo);


--
-- Name: aeronaves aeronaves_id_companhia_aerea_fkey; Type: FK CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.aeronaves
    ADD CONSTRAINT aeronaves_id_companhia_aerea_fkey FOREIGN KEY (id_companhia_aerea) REFERENCES controle_voos.companhias_aereas(id_companhia_aerea);


--
-- Name: passagens passagens_id_passageiro_fkey; Type: FK CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.passagens
    ADD CONSTRAINT passagens_id_passageiro_fkey FOREIGN KEY (id_passageiro) REFERENCES controle_voos.passageiros(id_passageiro);


--
-- Name: passagens passagens_id_voo_fkey; Type: FK CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.passagens
    ADD CONSTRAINT passagens_id_voo_fkey FOREIGN KEY (id_voo) REFERENCES controle_voos.voos(id_voo);


--
-- Name: voos voos_id_aeronave_fkey; Type: FK CONSTRAINT; Schema: controle_voos; Owner: admin
--

ALTER TABLE ONLY controle_voos.voos
    ADD CONSTRAINT voos_id_aeronave_fkey FOREIGN KEY (id_aeronave) REFERENCES controle_voos.aeronaves(id_aeronave);


--
-- PostgreSQL database dump complete
--

\unrestrict 4FJzk6Bjy4qdC0YmuQ05Cuha1i1s60EBRLJzh2nsEflaLW9qdc52QfCBjqam5oI

