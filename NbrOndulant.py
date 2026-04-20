from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication


def Ondulant(n):
    """Retourne True si n est un nombre ondulant, sinon False."""
    if n < 100:
        return False

    chiffres = str(n)

    if len(chiffres) < 3:
        return False

    premier = chiffres[0]
    second = chiffres[1]

    if premier == second:
        return False

    for i, chiffre in enumerate(chiffres):
        attendu = premier if i % 2 == 0 else second
        if chiffre != attendu:
            return False

    return True


def Play():
    texte = window.txtNombre.text().strip()

    if not texte.isdigit():
        window.lblResultat.setText("Veuillez introduire un entier valide.")
        return

    n = int(texte)

    if n < 100:
        window.lblResultat.setText("Veuillez introduire un nombre >= 100")
        return

    if Ondulant(n):
        window.lblResultat.setText(f"{n} est ondulant")
    else:
        window.lblResultat.setText(f"{n} n'est pas ondulant")


if __name__ == "__main__":
    app = QApplication([])
    window = loadUi("InterfaceOndulant.ui")
    window.show()
    window.Nom_Bouton.clicked.connect(Play)
    app.exec_()
