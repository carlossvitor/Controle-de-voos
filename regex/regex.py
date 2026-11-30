import re

def cnpj_parece_valido(cnpj):
    return bool(re.fullmatch(
        r"(?:\d{14}|\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2})",
        cnpj
    ))

def telefone_parece_valido(telefone):
    return bool(re.fullmatch(
        r"(?:\(\d{2}\)\s?)?\d{2}\s?\d{4,5}-?\d{4}|\d{10,11}",
        telefone
    ))

def cpf_parece_valido(cpf):
    return bool(re.fullmatch(
        r"(?:\d{11}|\d{3}\.\d{3}\.\d{3}-\d{2})",
        cpf
    ))
def email_parece_valido(email):
    padrao = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"
    return re.fullmatch(padrao, email) is not None

def nome_parece_valido(nome: str) -> bool:
    padrao = r"^[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[ '-][A-Za-zÀ-ÖØ-öø-ÿ]+)+$"
    return re.fullmatch(padrao, nome) is not None

def senha_parece_valida(senha: str) -> bool:
    return bool(senha) and not any(caractere.isspace() for caractere in senha)

def somente_numeros(texto: str) -> bool:
    return texto != "" and texto.isascii() and texto.isdigit()


def somente_letras(texto: str) -> bool:
    return texto != "" and texto.isalpha()

def hora_parece_valida(hora: str) -> bool:
    regex_hora = r"(?:[01]?[0-9]|2[0-3]):[0-5][0-9]"
    return re.fullmatch(regex_hora, hora) is not None

def portao_parece_valido(portao: str) -> bool:
    return re.fullmatch(r"[A-Z][0-9]", portao) is not None

def cidade_parece_valida(cidade: str) -> bool:
    padrao = r"[A-Za-zÀ-ÖØ-öø-ÿ]+(?: [A-Za-zÀ-ÖØ-öø-ÿ]+)*"
    return re.fullmatch(padrao, cidade.strip()) is not None

def assento_economica_parece_valido(assento: str) -> bool:
    return re.fullmatch(r"[A-D][1-3]", assento) is not None

def assento_executiva_parece_valido(assento: str) -> bool:
    return re.fullmatch(r"[E-D][1-3]", assento) is not None