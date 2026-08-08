import sys

from PySide6.QtWidgets import QApplication

from windows.setup_window import SetupWindow



def main():

    app = QApplication(sys.argv)


    project_file = None


    if len(sys.argv) > 1:

        project_file = sys.argv[1]


    window = SetupWindow(
        project_file
    )


    window.show()


    sys.exit(
        app.exec()
    )



if __name__ == "__main__":

    main()