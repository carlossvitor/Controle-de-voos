-- Adiciona as tarifas atuais por voo sem alterar o valor histórico já pago
-- nas passagens. As tarifas ficam NULL até serem definidas pelo administrador.
ALTER TABLE controle_voos.voos
    ADD COLUMN IF NOT EXISTS valor_economica numeric(10, 2)
        CHECK (valor_economica IS NULL OR valor_economica >= 0),
    ADD COLUMN IF NOT EXISTS valor_executiva numeric(10, 2)
        CHECK (valor_executiva IS NULL OR valor_executiva >= 0);
