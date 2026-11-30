from Pyside6 import QApplication, QWidget, QLineEdit, QVBoxLayout

class renamerUI() :
    def __init__(self):
        super().__init__

        self.UI_Build()

    def UI_Build(self):

     self.setWindowTitle("RENAMER")
     self.resize(800,900)

     self.champ = QLineEdit()
     self.champ.setPlaceholderText("suffix")

     layout = QVBoxLayout()
     layout.addWidget(self.champ)