import math

from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication


def lire_entier():
    texte = window.txtNombre.text().strip()
    if not texte.isdigit():
        return None

    x = int(texte)
    if x <= 0:
        return None

    return x


def effacer_champs():
    champs = [
        window.txtFactorielle,
        window.txtSommeChiffres,
        window.txtChiffreMax,
        window.txtPremier,
        window.txtParfait,
        window.txtPair,
        window.txtProduitFacteurs,
        window.txtMechant,
        window.txtInverse,
    ]
    for champ in champs:
        champ.clear()


def afficher_erreur():
    effacer_champs()
    window.txtFactorielle.setText("Entrer un entier > 0")


def somme_chiffres(x):
    return sum(int(chiffre) for chiffre in str(x))


def chiffre_maximal(x):
    return max(int(chiffre) for chiffre in str(x))


def est_premier(x):
    if x < 2:
        return False

    for i in range(2, int(x ** 0.5) + 1):
        if x % i == 0:
            return False

    return True


def est_parfait(x):
    if x < 2:
        return False

    somme = 1
    for i in range(2, int(x ** 0.5) + 1):
        if x % i == 0:
            somme += i
            autre = x // i
            if autre != i:
                somme += autre

    return somme == x


def decomposition_facteurs_premiers(x):
    n = x
    facteurs = []
    diviseur = 2

    while diviseur * diviseur <= n:
        while n % diviseur == 0:
            facteurs.append(diviseur)
            n //= diviseur
        diviseur += 1

    if n > 1:
        facteurs.append(n)

    return facteurs


def produit_facteurs_premiers(x):
    facteurs = decomposition_facteurs_premiers(x)
    return "*".join(str(facteur) for facteur in facteurs)


def est_mechant(x):
    facteurs = decomposition_facteurs_premiers(x)
    return all(facteur in (2, 3, 5) for facteur in facteurs)


def inverse_nombre(x):
    return str(x)[::-1]


def action_factorielle():
    x = lire_entier()
    if x is None:
        afficher_erreur()
        return
    window.txtFactorielle.setText(str(math.factorial(x)))


def action_somme_chiffres():
    x = lire_entier()
    if x is None:
        afficher_erreur()
        return
    window.txtSommeChiffres.setText(str(somme_chiffres(x)))


def action_chiffre_max():
    x = lire_entier()
    if x is None:
        afficher_erreur()
        return
    window.txtChiffreMax.setText(str(chiffre_maximal(x)))


def action_premier():
    x = lire_entier()
    if x is None:
        afficher_erreur()
        return
    window.txtPremier.setText("oui" if est_premier(x) else "non")


def action_parfait():
    x = lire_entier()
    if x is None:
        afficher_erreur()
        return
    window.txtParfait.setText("oui" if est_parfait(x) else "non")


def action_pair():
    x = lire_entier()
    if x is None:
        afficher_erreur()
        return
    window.txtPair.setText("oui" if x % 2 == 0 else "non")


def action_produit_facteurs():
    x = lire_entier()
    if x is None:
        afficher_erreur()
        return
    window.txtProduitFacteurs.setText(produit_facteurs_premiers(x))


def action_mechant():
    x = lire_entier()
    if x is None:
        afficher_erreur()
        return
    window.txtMechant.setText("oui" if est_mechant(x) else "non")


def action_inverse():
    x = lire_entier()
    if x is None:
        afficher_erreur()
        return
    window.txtInverse.setText(inverse_nombre(x))


if __name__ == "__main__":
    app = QApplication([])
    window = loadUi("interface.ui")
    window.btnFactorielle.clicked.connect(action_factorielle)
    window.btnSommeChiffres.clicked.connect(action_somme_chiffres)
    window.btnChiffreMax.clicked.connect(action_chiffre_max)
    window.btnPremier.clicked.connect(action_premier)
    window.btnParfait.clicked.connect(action_parfait)
    window.btnPair.clicked.connect(action_pair)
    window.btnProduitFacteurs.clicked.connect(action_produit_facteurs)
    window.btnMechant.clicked.connect(action_mechant)
    window.btnInverse.clicked.connect(action_inverse)
    window.btnQuitter.clicked.connect(window.close)
    window.show()
    app.exec_()
