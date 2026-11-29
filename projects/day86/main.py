from PySide6.QtWidgets import (
                                QApplication, 
                                QMainWindow, 
                                QLabel, 
                                QWidget, 
                                QGridLayout, QVBoxLayout, QHBoxLayout,
                                QPushButton, QPlainTextEdit, QComboBox, QListWidget, QCheckBox, QRadioButton
                            )
from PySide6.QtCore import Qt
from random import choice

phrases = [
    "The quick brown fox jumps over the lazy dog.",
    "Practice makes progress, not perfection.",
    "Consistency is more important than speed.",
    "Small improvements become big results over time.",
    "Focus on accuracy before increasing your speed.",
    "Programming is the art of solving problems.",
    "Every mistake is an opportunity to learn.",
    "Clean code is easier to read and maintain.",
    "Think carefully, then write with confidence.",
    "A good programmer understands the problem first.",
    "Fast typing means nothing without good accuracy.",
    "Keep your hands relaxed and your eyes on the screen.",
    "Learning requires patience, repetition, and persistence.",
    "The best way to improve is to practice every day.",
    "Sometimes the simplest solution is the best solution.",
    "Debugging teaches you more than writing perfect code.",
    "Do not rush when learning something difficult.",
    "Good habits compound slowly but produce lasting results.",
    "Stay focused on the task in front of you.",
    "Your goal is progress, not perfection.",
    'There was a brown crow'
]


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Typing Test")

        container = QWidget() # widget object
        self.setCentralWidget(container)

        layout = QVBoxLayout(container) # Layout for a widget conponent


        self.phrase = 'There was a brown crow'
        # UI component
        self.textlabel = QLabel(self.phrase) # label component
        self.textlabel.setAlignment(Qt.AlignCenter)

        self.cpm = QLabel('CPM: ') # label component
        self.cpm.setAlignment(Qt.AlignCenter)

        self.textbox = QPlainTextEdit() # one line text box
        self.textbox.setPlaceholderText("type here")



        reset_btn = QPushButton("Reset") # botton component
        reset_btn.clicked.connect(self.field_reset)


        layout.addWidget(self.textlabel)
        layout.addWidget(self.cpm)
        layout.addWidget(self.textbox)
        layout.addWidget(reset_btn)



    def field_reset(self):
        if (self.textbox.toPlainText() == ''):
            print(1)
        else: 
            print(0)
        print(self.textbox.toPlainText())
        self.textbox.clear()
        self.phrase = self.textlabel.setText(choice(phrases))

        








app = QApplication()

window = MainWindow()
window.resize(600,400)
window.show()

app.exec()
# while True:
#     print('h')
#     if window.textbox.toPlainText() == window.phrase:
#         print("hh")