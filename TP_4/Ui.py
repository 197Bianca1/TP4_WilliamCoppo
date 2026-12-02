from Pyside6 import QLineEdit, QtCore, QtWidgets

class renamerUI(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.UI_Build()

    def UI_Build(self):

     self.setWindowTitle("RENAMER")
     self.resize(800,900)

     self.setWindowFlags(
        self.windowFlags() |
        QtCore.Qt.WindowStaysOnTopHint
        )

     self.layout = QtWidgets.QVBoxLayout(self)


     self.title = QtWidgets.QLabel("RENAMER")
     self.title.setAlignment(QtCore.Qt.AlignCenter)

     self.layout.addWidget(self.title)

     self.name_input = QLineEdit()
     self.name_input.setPlaceholderText("Name")
     self.layout.addWidget(self.name_input)

     self.prefix_input = QLineEdit()
     self.prefix_input.setPlaceholderText("Prefix")
     self.layout.addWidget(self.prefix_input)