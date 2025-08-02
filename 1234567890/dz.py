from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QPushButton,QVBoxLayout
from random import randint
app = QApplication([])
window = QWidget()

window = QWidget()

label = QLabel("натисни щоб взяти участь")
vertical = QVBoxLayout()


label1 = QLabel("?")
label2 = QLabel("?")


button = QPushButton("натисни на мене")


def show_winner():
    global label
    winner = randint(1,10)
    winner2 = randint(1,10)
    label1.setText(str(winner))
    label2.setText(str(winner2))
    if winner == winner2:
        label.setText("перемога")
    else:
        label.setText("не перемога,зіграй знову")
button.clicked.connect(show_winner)




line  = QVBoxLayout()
line.addWidget(label,alignment = Qt.AlignCenter)
line.addWidget(label1,alignment = Qt.AlignCenter)
line.addWidget(label2,alignment = Qt.AlignCenter)
line.addWidget(button,alignment = Qt.AlignCenter)
window.setLayout(line)

window.show()
window.setWindowTitle("лотерея")
window.resize(400,400)


app.exec_()