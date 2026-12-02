from Pyside6 import QLineEdit, QtCore, QtWidgets, QCheckBox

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

     self.name_label = QtWidgets.QLabel("Name")
     self.layout.addWidget(self.name_label)
     self.name_input = QLineEdit()
     self.name_input.setPlaceholderText("Name")
     self.layout.addWidget(self.name_input)

     self.prefix_label = QtWidgets.QLabel("Prefix")
     self.layout.addWidget(self.prefix_label)
     self.prefix_input = QLineEdit()
     self.prefix_input.setPlaceholderText("Prefix")
     self.layout.addWidget(self.prefix_input)

     self.suffix_label = QtWidgets.QLabel("Suffix")
     self.layout.addWidget(self.suffix_label)
     self.suffix_input = QLineEdit()
     self.suffix_input.setPlaceholderText("Suffix")
     self.layout.addWidget(self.suffix_input)

     self.number_label = QtWidgets.QLabel("Number")
     self.layout.addWidget(self.number_label)
     self.number_input = QtWidgets.QSpinBox()
     self.number_input.setRange(1, 9999)
     self.layout.addWidget(self.number_input)

     self.digits = QtWidgets.QComboBox()
     self.digits.addItems([
        "1 chiffre",
        "2 chiffres",
        "3 chiffres",
        "4 chiffres"
        ])

     self.digits.setCurrentIndex(2)

     self.layout.addWidget(self.digits)

     self.options_label = QtWidgets.QLabel("Options")
     self.layout.addWidget(self.options_label)

     self.Rename_box = QtWidgets.QCheckBox("Renommer uniquement la sélection")
     self.Rename_box.setCheckable(True)
     self.layout.addWidget(self.Rename_box)

     self.Replace_box = QtWidgets.QCheckBox("Remplacer les espaces par des underscores")
     self.Replace_box.setCheckable(True)
     self.layout.addWidget(self.Replace_box)

     self.conservation_box = QtWidgets.QCheckBox("Conserver les noms uniques")
     self.conservation_box.setCheckable(True)
     self.layout.addWidget(self.conservation_box)

     self.preview = QtWidgets.QLabel(
     "Apercu des nouveaux noms"
     )

     self.layout.addWidget(self.preview)

     self.preview_button = QtWidgets.QPushButton("actualiser l'aperçu")
     self.layout.addWidget(self.preview_button)

     self.rename_button = QtWidgets.QPushButton("Renommer")
     self.layout.addWidget(self.rename_button)

     self.close_button = QtWidgets.QPushButton("Fermer")
     self.layout.addWidget(self.close_button)

     self.setlayout(self.layout)

