# Controle de Voos do Aeroporto

Sistema de terminal em Python integrado ao PostgreSQL para cadastrar companhias aéreas, aeronaves, voos e passageiros, além de registrar a compra de passagens. O projeto foi desenvolvido para a disciplina de Projeto de Banco de Dados do Centro Universitário Cesmac.

## Funcionalidades

- Cadastro e login de administradores e passageiros, com senhas protegidas por Argon2.
- Cadastro, listagem e exclusão de companhias aéreas, aeronaves e voos pelo administrador.
- Consulta de voos, compra de passagens, consulta das próprias passagens e cancelamento pelo passageiro.
- Escolha de classe econômica ou executiva e de assento disponível.
- Geração automática do número do voo e do código localizador da passagem.
- Registro do valor pago na passagem, preservando o preço da compra quando a tarifa do voo mudar.

## Estrutura do projeto

```text
.
├── config/
│   └── db.py
├── Docker/
│   ├── controle_voos_schema_organizado.sql
│   ├── dados_teste.sql
│   └── docker-compose.yml
├── regex/
│   └── regex.py
├── services/
│   ├── default_admopts.py
│   ├── default_useropts.py
│   └── user_services.py
├── view/
│   ├── admin_view.py
│   ├── terminal.py
│   └── user_view.py
├── main.py
├── requirements.txt
└── README.md
```

## Pré-requisitos

- Python 3.10 ou superior.
- Docker com Docker Compose para iniciar o PostgreSQL, ou uma instalação local do PostgreSQL.

## Instalação e configuração

Na raiz do projeto, inicie o PostgreSQL com a configuração incluída no repositório:

```bash
docker compose -f Docker/docker-compose.yml up -d
```

O arquivo `Docker/docker-compose.yml` cria o banco `controle_voos` com o usuário `admin` na porta `5432`. Esses dados correspondem aos definidos em `config/db.py`. Caso use outra instalação do PostgreSQL, ajuste a conexão nesse arquivo.

Crie as tabelas em um banco vazio. O script não remove um esquema existente:

```bash
docker compose -f Docker/docker-compose.yml exec -T postgres \
  psql -U admin -d controle_voos < Docker/controle_voos_schema_organizado.sql
```

Crie o ambiente virtual e instale as dependências:

```bash
python -m venv .venv
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

```bash
pip install -r requirements.txt
```

## Execução

```bash
python main.py
```

No menu inicial, crie uma conta de administrador para cadastrar companhias, aeronaves e voos. Depois, crie uma conta de passageiro para consultar os voos e comprar passagens. As datas solicitadas pela aplicação usam o formato `DD/MM/AAAA`.

## Modelo DDL

O modelo físico do banco contém seis tabelas no esquema `controle_voos`. As relações são de um para muitos: uma companhia possui aeronaves; uma aeronave realiza voos; um voo e um passageiro podem estar vinculados a várias passagens. `usuarios_adm` é uma tabela independente.

```mermaid
erDiagram
    companhias_aereas ||--o{ aeronaves : possui
    aeronaves ||--o{ voos : realiza
    voos ||--o{ passagens : possui
    passageiros ||--o{ passagens : compra

    companhias_aereas {
        integer id_companhia_aerea PK
        varchar nome
        varchar cnpj UK
        varchar telefone_contato
        varchar email UK
    }
    aeronaves {
        integer id_aeronave PK
        integer id_companhia_aerea FK
        varchar modelo
        varchar fabricante
        integer ano_fabricacao
        integer capacidade
    }
    voos {
        integer id_voo PK
        integer id_aeronave FK
        varchar numero_voo UK
        varchar cidade_origem
        varchar cidade_destino
        date data_partida
        time hora_partida
        varchar portao_embarque
        varchar situacao
        numeric valor_economica
        numeric valor_executiva
    }
    passageiros {
        integer id_passageiro PK
        varchar cpf UK
        varchar nome
        date data_nascimento
        varchar telefone
        varchar email UK
        varchar senha
    }
    usuarios_adm {
        integer id_usuario PK
        varchar adm_username
        varchar adm_email
        varchar adm_senha
    }
    passagens {
        varchar codigo_localizador PK
        integer id_passageiro FK
        integer id_voo FK
        varchar assento
        varchar classe
        numeric valor
        timestamp data_compra
    }
```

`PK` indica chave primária, `FK` indica chave estrangeira e `UK` indica valor único. O diagrama reproduz as entidades e relações do modelo DDL apresentado no trabalho acadêmico.

## DDL do banco de dados

O script abaixo reproduz o DDL apresentado no relatório acadêmico e cria a estrutura em uma base PostgreSQL vazia. O arquivo `Docker/controle_voos_schema_organizado.sql` do repositório tem duas diferenças: restringe `situacao` aos valores `programado`, `cancelado` e `concluido`, mas não declara `UNIQUE` para os e-mails de companhias e passageiros.

```sql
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
    situacao varchar(12) NOT NULL DEFAULT 'programado',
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
```

## Regras do banco e limites atuais

- Chaves estrangeiras impedem passagens sem voo ou passageiro cadastrado.
- A restrição `UNIQUE (id_voo, assento)` impede a venda duplicada do mesmo assento em um voo.
- A capacidade da aeronave deve ser positiva; tarifas e valores pagos não podem ser negativos.
- O DDL não limita o número de passagens vendidas à capacidade da aeronave nem bloqueia, por si só, a compra de passagens para voos cancelados. Essas regras exigem validação adicional.
- Os números de voo e localizadores são gerados aleatoriamente. Uma colisão com um código existente é rejeitada pela chave ou restrição de unicidade e precisa ser tratada pela aplicação.

## Autores

Carlos Vitor Soares Santos, Deryson Júnio Silva de Oliveira e Jose Vinicius Matias Gonçalves. Projeto apresentado em 2026/2, sob orientação da professora Tacyana Batista e do Professor Wagner Palmeira.
