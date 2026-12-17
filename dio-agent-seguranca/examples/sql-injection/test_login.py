import unittest

from app_corrigido import authenticate, create_database


class LoginTests(unittest.TestCase):
    def setUp(self) -> None:
        self.connection = create_database()

    def tearDown(self) -> None:
        self.connection.close()

    def test_accepts_the_lab_account_with_its_password(self) -> None:
        self.assertTrue(
            authenticate(self.connection, "alice", "senha-de-laboratorio")
        )

    def test_rejects_an_incorrect_password(self) -> None:
        self.assertFalse(authenticate(self.connection, "alice", "incorreta"))

    def test_rejects_an_unknown_username(self) -> None:
        self.assertFalse(authenticate(self.connection, "desconhecida", "qualquer"))

    def test_treats_quotes_in_username_as_data(self) -> None:
        self.assertFalse(
            authenticate(self.connection, "alice'quoted", "senha-de-laboratorio")
        )


if __name__ == "__main__":
    unittest.main()
