import os
import sys
from PyQt5 import QtWidgets, uic, QtGui
from Pregunta import Pregunta
import statistics


class Quiz(QtWidgets.QMainWindow):

    preguntaUno = Pregunta(
        "¿Cómo te gusta entrenar?", ["Solo y al máximo", "Con mis amigos", "Sin parar"]
    )
    preguntaDos = Pregunta(
        "¿Cuál es tu técnica favorita?", ["Galick Ho", "kamehameha", "Ataque Salvaje"]
    )
    preguntaTres = Pregunta(
        "¿Qué pedirías con las Esferas del Dragón?",
        ["Ser el más fuerte", "Revivir a mis amigos", "Tener más poder"],
    )
    preguntasCuatro = Pregunta(
        "¿Cuál es tu transformación favorita?",
        ["Super Saiyajin Blue", "Ultra Instinto", "Super Saiyajin Legendario"],
    )

    preguntas = [preguntaUno, preguntaDos, preguntaTres, preguntasCuatro]
    indicePregunta = 0
    respuestas = []

    def __init__(self):
        super().__init__()
        uic.loadUi("Quiz.ui", self)

        self.btnComenzar.clicked.connect(self.Comenzar)
        self.btnAceptar.clicked.connect(self.SiguientePregunta)
        self.btnReiniciar.clicked.connect(self.Reiniciar)

        self.imvLogo.setScaledContents(True)
        self.imvLogo.setPixmap(QtGui.QPixmap("Images/Logo.png"))
        self.imvResultado.setScaledContents(True)
        self.imvResultado.hide()
        self.tvResultado.hide()
        self.btnReiniciar.hide()
        self.rdOpcionUno.hide()
        self.rdOpcionDos.hide()
        self.rdOpcionTres.hide()
        self.btnAceptar.hide()

        self.tvTitulo.setText("Quiz de Personalidad")

    def MostrarPregunta(self):
        self.rdOpcionUno.setChecked(True)
        self.tvTitulo.setText(self.preguntas[self.indicePregunta].pregunta)
        self.rdOpcionUno.setText(self.preguntas[self.indicePregunta].opciones[0])
        self.rdOpcionDos.setText(self.preguntas[self.indicePregunta].opciones[1])
        self.rdOpcionTres.setText(self.preguntas[self.indicePregunta].opciones[2])

    def Comenzar(self):
        self.btnComenzar.hide()
        self.imvLogo.hide()
        self.rdOpcionUno.show()
        self.rdOpcionDos.show()
        self.rdOpcionTres.show()
        self.btnAceptar.show()
        self.MostrarPregunta()

    def SiguientePregunta(self):
        if self.rdOpcionUno.isChecked():
            self.respuestas.append("Uno")
        elif self.rdOpcionDos.isChecked():
            self.respuestas.append("Dos")
        else:
            self.respuestas.append("Tres")

        print(self.respuestas)
        self.indicePregunta += 1

        if self.indicePregunta < len(self.preguntas):
            self.MostrarPregunta()
        else:
            self.rdOpcionUno.hide()
            self.rdOpcionDos.hide()
            self.rdOpcionTres.hide()
            self.btnAceptar.hide()
            self.imvResultado.show()
            self.tvResultado.show()
            self.btnReiniciar.show()
            respuestasModa = statistics.mode(self.respuestas)
            match respuestasModa:
                case "Uno":
                    self.tvTitulo.setText("Eres Goku")
                    self.tvResultado.setText("Te gusta darlo todo y nunca te rindes.")
                    self.imvResultado.setPixmap(
                        QtGui.QPixmap("Images/resultadoUno.png")
                    )
                case "Dos":
                    self.tvTitulo.setText("Eres Vegeta")
                    self.tvResultado.setText("Te gusta superarte y ser el más fuerte.")
                    self.imvResultado.setPixmap(
                        QtGui.QPixmap("Images/resultadoDos.png")
                    )
                case "Tres":
                    self.tvTitulo.setText("Eres Broly")
                    self.tvResultado.setText("Tienes mucha fuerza y mucha energía.")
                    self.imvResultado.setPixmap(
                        QtGui.QPixmap("Images/resultadoTres.png")
                    )

    def Reiniciar(self):
        self.indicePregunta = 0
        self.respuestas = []
        self.imvResultado.hide()
        self.tvResultado.hide()
        self.btnReiniciar.hide()
        self.rdOpcionUno.hide()
        self.rdOpcionDos.hide()
        self.rdOpcionTres.hide()
        self.btnAceptar.hide()
        self.imvLogo.show()
        self.btnComenzar.show()
        self.tvTitulo.setText("Quiz de Personalidad")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    ventana = Quiz()
    ventana.show()
    sys.exit(app.exec_())
