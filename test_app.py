import sqlite3
import unittest

from app import autenticar, buscar_usuario


class Cadastro(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT UNIQUE)')
        self.db.executemany('INSERT INTO usuarios(nome) VALUES (?)', [('Ana',), ("D'Ávila",)])

    def test_existente(self):
        self.assertEqual(buscar_usuario(self.db, 'Ana'), (1,))

    def test_apostrofo(self):
        self.assertEqual(buscar_usuario(self.db, "D'Ávila"), (2,))

    def test_desconhecido(self):
        self.assertIsNone(buscar_usuario(self.db, 'Caio'))

class Login(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import secrets
        from app import derivar

        cls.db = sqlite3.connect(":memory:")
        cls.addClassCleanup(cls.db.close)
        cls.db.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT UNIQUE, salt BLOB, resumo BLOB)")
        cls.senha = secrets.token_urlsafe(24)
        salt = secrets.token_bytes(16)
        cls.db.execute("INSERT INTO usuarios(nome, salt, resumo) VALUES (?, ?, ?)",
                       ("D'Ávila", salt, derivar(cls.senha, salt)))

    def test_login_com_apostrofo(self):
        self.assertTrue(autenticar(self.db, "D'Ávila", self.senha))

    def test_senha_errada(self):
        self.assertFalse(autenticar(self.db, "D'Ávila", self.senha + "x"))

    def test_senha_vazia(self):
        self.assertFalse(autenticar(self.db, "D'Ávila", ""))

    def test_nome_inexistente(self):
        self.assertFalse(autenticar(self.db, "Caio", self.senha))
