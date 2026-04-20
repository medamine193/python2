from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication


def SOMDIV(n):
    s = 0
    for i in range(1, n + 1):
        if n % i == 0:
            s += i
    return s


def HautAb(n):
    if n <= 1:
        return False

    somme_n = SOMDIV(n)

    for i in range(2, n):
        if SOMDIV(i) >= somme_n:
            return False

    return True


def Play():
    texte = window.txtNombre.text().strip()

    if not texte.isdigit():
        window.lblResultat.setText("Introduire un nombre > 1")
        return

    n = int(texte)

    if n <= 1:
        window.lblResultat.setText("Introduire un nombre > 1")
        return

    if HautAb(n):
        window.lblResultat.setText(f"{n} est un nombre hautement abondant")
    else:
        window.lblResultat.setText(f"{n} n'est pas un nombre hautement abondant")


if __name__ == "__main__":
    app = QApplication([])
    window = loadUi("InterfaceHautementAb.ui")
    window.Nom_Bouton.clicked.connect(Play)
    window.show()
    app.exec_()
