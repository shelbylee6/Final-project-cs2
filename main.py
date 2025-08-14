import sys
from logic import *
from PyQt6.QtWidgets import QApplication


def main():
    app = QApplication(sys.argv)
    window = Logic()
    window.setWindowTitle("Student Portfolio")
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()