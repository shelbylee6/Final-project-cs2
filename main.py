import sys
from logic import *
from PyQt6.QtWidgets import QApplication


def main() -> None:
    """
    Launches student portfolio gui application

    Initializes the QApplication, creates an instance of the Logic class,
    sets the window title, displays the window, and starts the event loop.
    """
    app = QApplication(sys.argv)
    window = Logic()
    window.setWindowTitle("Student Portfolio")
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()