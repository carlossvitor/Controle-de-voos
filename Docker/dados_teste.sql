-- Dados fictícios para testar o projeto.
-- Execute depois de criar as tabelas em modelo_banco_atualizado.sql.
-- Execute apenas uma vez: CNPJ, CPF e localizador são únicos.
-- Senhas para login local: admin123 para o administrador e teste123 para os passageiros.
-- As colunas de senha contêm hashes Argon2 gerados pela aplicação.

BEGIN;

DO $dados_exemplo$
DECLARE
    companhia_azul integer;
    companhia_sol integer;
    aeronave_azul integer;
    aeronave_sol integer;
    voo_1 integer;
    voo_2 integer;
    voo_3 integer;
    passageiro_ana integer;
    passageiro_bruno integer;
BEGIN
    INSERT INTO controle_voos.companhias_aereas
        (nome, cnpj, telefone_contato, email)
    VALUES
        ('Azul do Mar Linhas Aéreas', '00.000.000/0001-00', '(82) 3000-1000', 'contato@azuldomar.example.com')
    RETURNING id_companhia_aerea INTO companhia_azul;

    INSERT INTO controle_voos.companhias_aereas
        (nome, cnpj, telefone_contato, email)
    VALUES
        ('Sol Nordeste Aviação', '11.111.111/0001-11', '(81) 3000-2000', 'contato@solnordeste.example.com')
    RETURNING id_companhia_aerea INTO companhia_sol;

    INSERT INTO controle_voos.aeronaves
        (id_companhia_aerea, modelo, fabricante, ano_fabricacao, capacidade)
    VALUES
        (companhia_azul, 'A320', 'Airbus', 2018, 180)
    RETURNING id_aeronave INTO aeronave_azul;

    INSERT INTO controle_voos.aeronaves
        (id_companhia_aerea, modelo, fabricante, ano_fabricacao, capacidade)
    VALUES
        (companhia_sol, '737-800', 'Boeing', 2017, 186)
    RETURNING id_aeronave INTO aeronave_sol;

    INSERT INTO controle_voos.voos
        (id_aeronave, numero_voo, cidade_origem, cidade_destino,
         data_partida, hora_partida, portao_embarque,
         valor_economica, valor_executiva)
    VALUES
        (aeronave_azul, 'AM1201', 'Maceió', 'Recife',
         DATE '2027-01-15', TIME '09:30', 'A3', 249.90, 899.00)
    RETURNING id_voo INTO voo_1;

    INSERT INTO controle_voos.voos
        (id_aeronave, numero_voo, cidade_origem, cidade_destino,
         data_partida, hora_partida, portao_embarque,
         valor_economica, valor_executiva)
    VALUES
        (aeronave_azul, 'AM1202', 'Recife', 'Maceió',
         DATE '2027-01-18', TIME '17:45', 'B2', 259.90, 929.00)
    RETURNING id_voo INTO voo_2;

    INSERT INTO controle_voos.voos
        (id_aeronave, numero_voo, cidade_origem, cidade_destino,
         data_partida, hora_partida, portao_embarque,
         valor_economica, valor_executiva)
    VALUES
        (aeronave_sol, 'SN2301', 'Maceió', 'Salvador',
         DATE '2027-02-03', TIME '14:10', 'C1', 399.90, 899.00)
    RETURNING id_voo INTO voo_3;

    INSERT INTO controle_voos.usuarios_adm
        (adm_username, adm_email, adm_senha)
    VALUES
        ('admin_teste', 'admin@example.com', '$argon2id$v=19$m=65536,t=3,p=4$AOSQAr3ktTJixXCx+TJVaA$BxWzYokgNfsx1JMelZfOwpkArI52icfsnu77nnkWGPM');

    INSERT INTO controle_voos.passageiros
        (cpf, nome, data_nascimento, telefone, email, senha)
    VALUES
        ('000.000.000-00', 'Ana Exemplo', DATE '1998-04-12',
         '(82) 99999-1001', 'ana@example.com', '$argon2id$v=19$m=65536,t=3,p=4$kuBsb2Qh7/fr+DksJP02sQ$ZH+4kPtC3EJoNZ+hSuEDJTC2ixtQCmBakLw/ltCIgC8')
    RETURNING id_passageiro INTO passageiro_ana;

    INSERT INTO controle_voos.passageiros
        (cpf, nome, data_nascimento, telefone, email, senha)
    VALUES
        ('111.111.111-11', 'Bruno Exemplo', DATE '2001-09-27',
         '(82) 99999-1002', 'bruno@example.com', '$argon2id$v=19$m=65536,t=3,p=4$t9+mvSvBufVx1ijiLN7uNQ$D7X3kKkiUnOg7wCaNf0fvQOtMa0ysiIsT6b8fM3Ou6k')
    RETURNING id_passageiro INTO passageiro_bruno;

    INSERT INTO controle_voos.passagens
        (codigo_localizador, id_passageiro, id_voo, assento, classe, valor)
    VALUES
        ('EXA001', passageiro_ana, voo_1, '12A', 'economica', 249.90),
        ('EXA002', passageiro_bruno, voo_1, '12B', 'economica', 249.90),
        ('EXA003', passageiro_ana, voo_3, '2C', 'executiva', 899.00);
END
$dados_exemplo$;

COMMIT;

-- O voo AM1202 fica sem passagens para testar a lista de voos disponíveis.
