from cryptography.fernet import Fernet
import os
import sqlite3


class PasswordManager:
    """ This class implement a password manager and saver using sqlite3 and cryptography module. """
    def __init__(self):
        """ Initialize variables"""
        self.file_name = "passwords.db"
        self.create_folder("resources")
        self.path_key = os.path.join(os.getcwd(), "resources\secret.key")
        self.key = self.load_key()
        self.encrypt_decrypt = Fernet(self.key)
        os.chmod(self.file_path, 0o600)

    def create_folder(self, folder="resources"):
        """ Create .resources folder and .db file
        Args:
            folder (str): folder name, default :resources
        """
        password_folder = os.path.join(os.getcwd(), folder)
        if not os.path.exists(password_folder):
            os.makedirs(password_folder)
        self.file_path = os.path.join(password_folder, self.file_name)
        self.create_database()

    def create_database(self):
        """ Create database. """
        try:
            conn = sqlite3.connect(self.file_path)
            cursor = conn.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS passwords (
                              id INTEGER PRIMARY KEY,
                              service TEXT NOT NULL,
                              username TEXT NOT NULL,
                              password TEXT NOT NULL)''')
            conn.commit()
            conn.close()
        except Exception as e:
            print(e)

    def save_password(self, service_name=None, user=None, password_text=None):
        """ Save password in .db file
        Args:
            service_name (str): service name provided
            user (str): username provided
            password_text (str): password generated
        Returns:
            str: type of operation executed"""
        encrypted_password = self.encrypt_message(password_text)  # encrypt password
        message_box_update_state = None
        try:
            conn = sqlite3.connect(self.file_path)
            cursor = conn.cursor()
            cursor.execute('SELECT password FROM passwords WHERE service= ? AND username = ?',(service_name, user))
            password_saved = cursor.fetchall()
            if password_saved:
                for element in password_saved:
                    password_decrypt = self.decrypt_message(password_saved[0][0])
                    print(password_decrypt)
                    if password_decrypt == password_text:
                        message_box_update_state = None
                    else:
                        message_box_update_state = "update"
            else:
                message_box_update_state = "new"
                cursor.execute("""INSERT OR REPLACE INTO passwords (service, username, password)
                               VALUES (?, ?, ?)""", (service_name, user, encrypted_password))
            conn.commit()
            conn.close()
        except Exception as e:
            print(e)
        finally:
            return message_box_update_state

    def update_password(self, service_name=None, user=None, password_text=None):
        """ Update password in .db
        Args:
            service_name (str): service name provided
            user (str): username provided
            password_text (str): password generated
        """
        encrypted_password = self.encrypt_message(password_text)  # encrypt password
        conn = sqlite3.connect(self.file_path)
        cursor = conn.cursor()
        if password_text is not None and service_name is not None and user is not None:
            cursor.execute('UPDATE passwords SET password = ? WHERE service= ? AND username = ?',
                           (encrypted_password, service_name, user))
        conn.commit()
        conn.close()

    def view_passwords(self, service_name=None, user=None):
        """ View specific password.
        Args:
            service_name (str): service name provided
            user (str): username provided
        """

        password_decrypt = None
        conn = sqlite3.connect(self.file_path)
        cursor = conn.cursor()
        cursor.execute('SELECT password FROM passwords WHERE service = ? AND username = ?', (service_name, user))
        result = cursor.fetchone()
        if result is not None:
            password_decrypt = self.decrypt_message(result[0])
        conn.close()
        return password_decrypt

    @staticmethod
    def generate_key():
        """ Generate an encryption key using Fernet."""
        return Fernet.generate_key()

    def load_key(self):
        """ Loads the encryption key from a file, or generates and saves one if it doesn't exist.
        Returns:
            bytes: The encryption key.
        """
        if os.path.exists(self.path_key):
            os.chmod(self.path_key, 0o600)
            with open(self.path_key, "rb") as key_file:
                return key_file.read()
        else:
            key = self.generate_key()
            with open(self.path_key, "wb") as key_file:
                key_file.write(key)
            os.chmod(self.path_key, 0o600)
            return key

    def encrypt_message(self, message):
        """  Encrypt the password.
        Args:
            message (str): password to encrypt
        """
        encrypted_message = self.encrypt_decrypt.encrypt(message.encode())
        return encrypted_message

    def decrypt_message(self, encrypted_message):
        """ Decrypt message.
        Args:
            encrypted_message (str): message to decrypt
        """
        decrypted_message = self.encrypt_decrypt.decrypt(encrypted_message).decode()
        return decrypted_message

