import unittest
import os
from database import create_tables, connect_db
from bank import register_user, login, deposit, withdraw, check_balance

class TestBank(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Initialize DB for testing
        create_tables()

    def test_register_and_login(self):
        username = "testuser"
        password = "testpass"
        # Clean existing user if any
        conn = connect_db()
        c = conn.cursor()
        c.execute("DELETE FROM users WHERE username = ?", (username,))
        conn.commit()
        conn.close()

        self.assertTrue(register_user(username, password))
        user_id = login(username, password)
        self.assertIsNotNone(user_id)

    def test_deposit_and_withdraw(self):
        username = "testuser2"
        password = "testpass2"

        # Clean existing user if any
        conn = connect_db()
        c = conn.cursor()
        c.execute("DELETE FROM users WHERE username = ?", (username,))
        conn.commit()
        conn.close()

        register_user(username, password)
        user_id = login(username, password)

        deposit(user_id, 100.0)
        self.assertEqual(check_balance(user_id), 100.0)

        self.assertTrue(withdraw(user_id, 50.0))
        self.assertEqual(check_balance(user_id), 50.0)

        self.assertFalse(withdraw(user_id, 100.0))  # Insufficient funds

if __name__ == '__main__':
    unittest.main()
