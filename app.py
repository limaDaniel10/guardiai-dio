"""Exercício local com SQLite. Não expõe nenhum serviço."""
from hashlib import scrypt
from hmac import compare_digest


def buscar_usuario(conexao, nome):
    return conexao.execute(
        "SELECT id FROM usuarios WHERE nome = ?", (nome,)
    ).fetchone()


def derivar(senha, salt):
    return scrypt(senha.encode("utf-8"), salt=salt, n=2**17, r=8, p=1,
                  maxmem=256 * 1024 * 1024, dklen=32)


def autenticar(conexao, nome, senha):
    registro = conexao.execute(
        "SELECT salt, resumo FROM usuarios WHERE nome = ?", (nome,)
    ).fetchone()
    # Também faz a derivação quando o cadastro não existe.
    salt, esperado = registro if registro else (bytes(16), bytes(32))
    confere = compare_digest(derivar(senha, salt), esperado)
    return registro is not None and bool(senha) and confere
