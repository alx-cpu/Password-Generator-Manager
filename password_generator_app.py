from password_manager import PasswordManager
from PyQt5 import QtCore, QtGui
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5 import QtCore, QtGui, QtWidgets
from qtwidgets import PasswordEdit
import string
import random
import sys
import math
import os


class SaveWindow(QWidget):
    """ A QWidget for saving new passwords or updating existing ones. """
    def __init__(self, password_generate=None):
        """ Initializes the SaveWindow.
        Args:
            password_generate (str): a password generate in MainWindow class
        """
        super().__init__()
        self.password_text = password_generate
        self.UiComponents()
        self.setWindowTitle("Save Password")
        self.setGeometry(100, 100, 300, 100)
        self.setStyleSheet("background-color: #493c38;")
        self.show()

    def UiComponents(self):
        """ Set the user interface components. """
        self.main_layout = QVBoxLayout()
        self.button_save = QPushButton("Save")
        self.button_save.setFixedSize(70, 28)
        self.button_save.setStyleSheet("color: #9BABB8; border: 3px solid #967e76;border-radius:10px;")
        self.button_save.clicked.connect(self.save_button)

        # service name labels
        self.horizontal_layout_service = QHBoxLayout()

        self.service_label = QLabel(self)
        self.service_label.setText("Service:")
        self.service_label.setStyleSheet("color: #967E76;")
        self.service_name_label = QLineEdit('Enter service name...', self)
        self.service_name_label.setFixedHeight(28)
        self.service_name_label.setStyleSheet("color: #967E76;border: 3px solid #B7C4CF;border-radius:10px;background: #EEE3CB")

        self.horizontal_layout_service.addWidget(self.service_label)
        self.horizontal_layout_service.addWidget(self.service_name_label)

        # username labels
        self.horizontal_layout_user = QHBoxLayout()

        self.user_label = QLabel(self)
        self.user_label.setText("Username:")
        self.user_label.setStyleSheet("color: #967E76;")
        self.user = QLineEdit('Enter username...', self)
        self.user.setFixedHeight(28)
        self.user.setStyleSheet("color: #967E76;border: 3px solid #B7C4CF;border-radius:10px;background: #EEE3CB")

        self.horizontal_layout_user.addWidget(self.user_label)
        self.horizontal_layout_user.addWidget(self.user)

        # password labels
        self.horizontal_layout_password = QHBoxLayout()

        self.password_label = QLabel(self)
        self.password_label.setText("Password:")
        self.password_label.setStyleSheet("color: #967E76;")

        self.password = PasswordEdit(self)
        if not self.password_text:
            self.password.setText("No password generated")
            self.password.setEchoMode(QLineEdit.Normal)
        else:
            self.password.setText(self.password_text)
        self.password.setFixedHeight(28)
        self.password.setStyleSheet("color: #967E76;border: 3px solid #B7C4CF;border-radius:10px;background: #EEE3CB")

        self.msg_box_update = QMessageBox()
        self.msg_box_update.setIcon(QMessageBox.Question)
        self.msg_box_update.setText("Password already saved with this credentials.Do you want updated it?")
        self.msg_box_update.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        self.msg_box_update.setStyleSheet("color: #EEE3CB;background: #493c38")

        self.msg_box_info = QMessageBox()
        self.msg_box_info.setIcon(QMessageBox.Information)
        self.msg_box_info.setStandardButtons(QMessageBox.Cancel)
        self.msg_box_info.setStyleSheet("color: #EEE3CB;background: #493c38")

        self.horizontal_layout_password.addWidget(self.password_label)
        self.horizontal_layout_password.addWidget(self.password)

        self.main_layout.addLayout(self.horizontal_layout_service)
        self.main_layout.addLayout(self.horizontal_layout_user)
        self.main_layout.addLayout(self.horizontal_layout_password)
        self.main_layout.addWidget(self.button_save)

        self.setLayout(self.main_layout)

    def save_button(self):
        """ Save and updated the password provided in password.db. """
        username = self.user.text()
        servicename = self.service_name_label.text()
        password_text = self.password.text()
        password_mngr = PasswordManager()
        if 'Enter username...' not in servicename and 'Enter username...' not in username:
            message_box_update_state = password_mngr.save_password(servicename, username, password_text)
            if message_box_update_state == 'update':
                option = self.msg_box_update.exec_()
                if option == QMessageBox.Yes:
                    password_mngr.update_password(servicename, username, password_text)
                    self.msg_box_info.setText("Password updated.")
                    option = self.msg_box_info.exec_()
            elif message_box_update_state == "new":
                self.msg_box_info.setText("Password saved.")
                option = self.msg_box_info.exec_()
            else:
                self.msg_box_info.setText("Password already saved.")
                option = self.msg_box_info.exec_()
        else:
            self.msg_box_info.setText("Enter a valid username and a valid service.")
            option = self.msg_box_info.exec_()


class ViewWindow(QWidget):
    """ A QWidget for viewing passwords store in passwords.db. """
    def __init__(self, password_generate=None):
        """Initializes the ViewWindow.
        password_generate (str): a password generate in MainWindow class
        """
        super().__init__()
        self.password_text = password_generate
        self.UiComponents()
        self.setWindowTitle("View Password")
        self.setGeometry(100, 100, 300, 100)
        self.setStyleSheet("background-color: #493c38;")
        self.show()

    def UiComponents(self):
        """ Set the user interface components. """
        self.main_layout = QVBoxLayout()
        self.button_view = QPushButton("View")
        self.button_view.setFixedSize(70, 28)
        self.button_view.setStyleSheet("color: #9BABB8; border: 3px solid #967e76;border-radius:10px;")
        self.button_view.clicked.connect(self.view_button)

        # service name labels
        self.horizontal_layout_service = QHBoxLayout()

        self.msg_box_info = QMessageBox()
        self.msg_box_info.setIcon(QMessageBox.Information)
        self.msg_box_info.setStandardButtons(QMessageBox.Cancel)
        self.msg_box_info.setStyleSheet("color: #EEE3CB;background: #493c38")

        self.service_label = QLabel(self)
        self.service_label.setText("Service:")
        self.service_label.setStyleSheet("color: #967E76;")
        self.service_name_label = QLineEdit('Enter service name...', self)
        self.service_name_label.setFixedHeight(28)
        self.service_name_label.setStyleSheet("color: #967E76;border: 3px solid #B7C4CF;border-radius:10px;background: #EEE3CB")

        self.horizontal_layout_service.addWidget(self.service_label)
        self.horizontal_layout_service.addWidget(self.service_name_label)

        # username labels
        self.horizontal_layout_user = QHBoxLayout()

        self.user_label = QLabel(self)
        self.user_label.setText("Username:")
        self.user_label.setStyleSheet("color: #967E76;")
        self.user = QLineEdit('Enter username...', self)
        self.user.setFixedHeight(28)
        self.user.setStyleSheet("color: #967E76;border: 3px solid #B7C4CF;border-radius:10px;background: #EEE3CB")

        self.horizontal_layout_user.addWidget(self.user_label)
        self.horizontal_layout_user.addWidget(self.user)

        # password labels
        self.horizontal_layout_password = QHBoxLayout()

        self.password_label = QLabel(self)
        self.password_label.setText("Password:")
        self.password_label.setStyleSheet("color: #967E76;")

        self.password = PasswordEdit(self)
        self.password.setFixedHeight(28)
        self.password.setStyleSheet("color: #967E76;border: 3px solid #B7C4CF;border-radius:10px;background: #EEE3CB")

        self.horizontal_layout_password.addWidget(self.password_label)

        self.main_layout.addLayout(self.horizontal_layout_service)
        self.main_layout.addLayout(self.horizontal_layout_user)
        self.main_layout.addLayout(self.horizontal_layout_password)
        self.main_layout.addWidget(self.button_view)

        self.setLayout(self.main_layout)

    def view_button(self):
        """ Retrieve a certain password from password.db. """
        username = self.user.text()
        servicename = self.service_name_label.text()

        if 'Enter username...' not in username and 'Enter username...' not in servicename:
            password_mngr = PasswordManager()
            password_db = password_mngr.view_passwords(servicename, username)
            if not password_db:
                self.password.setText("No password save with this credentials")
                self.password.setEchoMode(QLineEdit.Normal)
            else:
                self.password.setText(password_db)
            self.horizontal_layout_password.addWidget(self.password)
        else:
            self.msg_box_info.setText("Enter a valid username and a valid service.")
            option = self.msg_box_info.exec_()



class MainWindow(QMainWindow):
    """ The MainWindow of the password generator app. """
    def __init__(self):
        """ Initializes the MainWindow."""
        super().__init__()
        self.setWindowTitle("Password generator")
        self.setGeometry(100, 100, 400, 100)
        self.setStyleSheet("background-color: #493c38;")
        self.UiComponents()
        self.show()

    def UiComponents(self):
        """ Set the user interface components. """
        self.bar = self.menuBar()
        self.file = self.bar.addMenu("\u2699Options")
        self.save_password_action = self.file.addAction("Save password")
        self.file.addSeparator()
        self.view_password_action = self.file.addAction("View passwords")
        self.bar.setStyleSheet("color: #9BABB8; font-size: 18px; background:transparent;")
        self.file.setStyleSheet("color: #9BABB8; font-size: 18px; border: 2px solid #967E76; background:#493c38;")
        self.save_password_action.triggered.connect(self.save_password)
        self.view_password_action.triggered.connect(self.view_passwords)

        self.password_generate = PasswordEdit('', self)
        self.password_generate.setFixedHeight(28)
        self.password_generate.setStyleSheet("color: #493c38; border: 3px solid #9BABB8;border-radius:10px;background: #EEE3CB")

        self.password_visibility = QPushButton(self.password_generate)
        self.password_visibility.setCheckable(True)
        self.password_visibility.setCursor(Qt.PointingHandCursor)
        self.password_visibility.setStyleSheet("border: none; background: transparent; font-size: 16px;")
        self.password_visibility.setText("\U0001F441")
        self.password_visibility.setFixedSize(24, 24)
        self.password_generate.resizeEvent = lambda event: self.password_visibility.move(self.password_generate.width() - self.password_visibility.width() - 3, (self.password_generate.height() - self.password_visibility.height()) // 2)
        self.password_visibility.clicked.connect(self.set_visibility)

        self.password_length = QtWidgets.QSlider()
        self.password_length.setFixedWidth(300)
        self.password_length.setStyleSheet(
            "QSlider::groove:horizontal { height: 12px; background: #9BABB8; border: 2px solid #967E76 ;border-radius: 5px; }"
            "QSlider::handle:horizontal { background: #D7C0AE; border: 3px solid #967E76; width: 8px; height: 8px; margin: -4px 0; border-radius: 4px; }"
            "QSlider::sub-page:horizontal { background: #EEE3CB; border: 2px solid #967E76; border-radius: 4px; }"
        )

        self.password_length.setMinimum(8)
        self.password_length.setMaximum(20)
        self.password_length.setTickPosition(QSlider.TicksBelow)
        self.password_length.setTickInterval(2)
        self.password_length.setOrientation(QtCore.Qt.Horizontal)
        self.password_length.valueChanged.connect(self.slide_value)

        self.length_label = QLabel(self)
        self.length_label.setText("8")
        self.length_label.setStyleSheet("color: #EEE3CB; font-size: 16px; margin-bottom: 5px;")

        self.button_generate = QPushButton("Generate!")
        self.button_generate.setFixedSize(70, 28)
        self.button_generate.setStyleSheet("color: #9BABB8; border: 3px solid #967e76;border-radius:10px;")
        self.button_generate.clicked.connect(self.start_generate_password)

        self.button_copy = QPushButton("\U0001F4CB")
        self.button_copy.setFixedSize(40, 40)
        self.button_copy.setStyleSheet("color: #493c38; font-size: 18px; border: none; background:transparent; margin-bottom: 7px; margin-left:-25px")
        self.button_copy.clicked.connect(self.copy_clipboard)

        # organize in a vertical box
        self.mainLayout = QVBoxLayout(self)

        # organize in a horizontal box
        self.secondLayout = QHBoxLayout(self)
        self.secondLayout.addWidget(self.password_generate)
        self.secondLayout.addWidget(self.button_generate)

        self.slider_layout = QHBoxLayout(self)
        self.slider_layout.addWidget(self.password_length)
        self.slider_layout.addWidget(self.length_label)
        self.slider_layout.addWidget(self.button_copy)

        # self.mainLayout.addWidget(self.bar)
        self.mainLayout.addLayout(self.secondLayout)
        self.mainLayout.addLayout(self.slider_layout)

        widget = QWidget()
        widget.setLayout(self.mainLayout)
        self.setCentralWidget(widget)

    def start_generate_password(self):
        """ Generate password. """
        self.password_generate.setText("")
        password_length_value = int(self.password_length.value())
        password_generate, strength = self.generate_password(password_length_value)
        if password_generate:
            if strength == "weak":
                self.password_generate.setStyleSheet(
                    "color: #493c38; border: 3px solid #9BABB8;border-radius:10px;background: #EEE3CB; border-bottom: 4px solid #AF3E3E;")
            elif strength == "medium":
                self.password_generate.setStyleSheet(
                    "color: #493c38; border: 3px solid #9BABB8;border-radius:10px;background: #EEE3CB; border-bottom: 4px solid #E9B63B;")
            else:
                self.password_generate.setStyleSheet(
                    "color: #493c38; border: 3px solid #9BABB8;border-radius:10px;background: #EEE3CB; border-bottom: 4px solid #5D866C;")

            self.password_generate.setText(password_generate)

    def generate_password(self, password_length):
        """Generate password using random.sample to select unique characters.
        Args:
            password_length (int): desired length of the password
        Returns:
            str: password generate
            str: the password strength
        """
        random_string_list = random.sample(
            string.ascii_uppercase + string.ascii_lowercase + string.digits + string.punctuation, k=password_length)
        random.SystemRandom().shuffle(random_string_list)
        random_string = ''.join(random_string_list)

        strength = self.check_password_strength(random_string)
        print(random_string, strength)

        return random_string, strength

    def check_password_strength(self, random_string):
        """Check password strength using entropy.
        Args:
            random_string (str): string to evaluate
        Returns:
            str: password strength
        """
        strength = None
        entropy_evaluation = self.entropy(random_string)
        if entropy_evaluation <= 40:
            strength = "weak"
        elif entropy_evaluation >= 60 and entropy_evaluation <= 80:
            strength = "medium"
        else:
            strength = "strong"
        return strength

    @staticmethod
    def entropy(password):
        """ Calculate entropy using Shanon to estimate the strength.
        Args:
            entropy (float): value of entropy
        Returns:
            float: value of entropy
        """
        charset_size = 0
        if any(c in string.ascii_lowercase for c in password):
            charset_size += 26
        if any(c in string.ascii_uppercase for c in password):
            charset_size += 26
        if any(c in string.digits for c in password):
            charset_size += 10
        if any(c in string.punctuation for c in password):
            charset_size += len(string.punctuation)
        if any(c.isspace() for c in password):
            charset_size += 1

        if charset_size:
            entropy = len(password) * math.log2(charset_size)
        else:
            entropy = 0

        return entropy

    @staticmethod
    def adjust_size(label, padding, height):
        """ Adjust size of specific widget. """
        text_width = label.fontMetrics().boundingRect(label.text()).width()
        label.setFixedSize(text_width + padding, height)

    def on_text_edited(self):
        """ Adjust size while typing. """
        self.adjust_size(self.convert_value_input, padding=40, height=35)

    def copy_clipboard(self):
        """ Copy password to clipboard. """
        clipboard = QApplication.clipboard()
        clipboard.setText(self.password_generate.text())
        # Temporary label
        text_label_copy = QLabel("Copied!", self)
        text_label_copy.setStyleSheet("color: #9BABB8; font-weight: bold; background: transparent;")
        text_label_copy.adjustSize()

        # Position the label above the button
        pos = self.button_copy.pos()
        x = pos.x() + self.button_copy.width() - 35  # 5 px spacing to the right
        y = pos.y() + (self.button_copy.height() - text_label_copy.height()) // 2
        text_label_copy.move(x, y)

        text_label_copy.show()

        # hide after 1 second
        QTimer.singleShot(1000, text_label_copy.hide)

    def slide_value(self):
        """ Updates the displayed password length when the slider value changes."""
        current_value = self.password_length.value()
        self.length_label.setText(str(current_value))

    def set_visibility(self):
        """ Custom vsibility toggle. """
        if self.password_visibility.isChecked():
            self.password_visibility.setText("\U0001F441")
            self.password_generate.setEchoMode(QLineEdit.Normal)
        else:
            self.password_visibility.setText("\U0001F441")
            self.password_generate.setEchoMode(QLineEdit.Password)

    def save_password(self):
        """ Open the SaveWindow for saving the current password generated. """
        self.save_window = SaveWindow(self.password_generate.text())

    def view_passwords(self):
        """ Open the ViewWindow for view passwords. """
        self.view_window = ViewWindow(self.password_generate.text())


app = QApplication(sys.argv)
main = MainWindow()
main.show()
sys.exit(app.exec_())
