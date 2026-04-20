# Exercice : Le nombre hautement abondant

## 1. Définition

Un entier `N` est **hautement abondant** si :

- on calcule la somme de tous ses diviseurs, y compris `1` et `N`
- cette somme est strictement plus grande que la somme des diviseurs de tout entier positif plus petit que `N`

### Exemples

- `8` est hautement abondant car `1 + 2 + 4 + 8 = 15`
- `5` n'est pas hautement abondant car `1 + 5 = 6` et `4` a déjà une somme de diviseurs égale à `7`

## 2. Les fichiers

- `InterfaceHautementAb.ui` : l'interface graphique
- `NbrHautAb.py` : le programme Python

## 3. Fonction `SOMDIV(n)`

Cette fonction calcule la somme des diviseurs de `n`.

```python
def SOMDIV(n):
    s = 0
    for i in range(1, n + 1):
        if n % i == 0:
            s += i
    return s
```

### Explication

- on commence avec `s = 0`
- on parcourt tous les entiers de `1` à `n`
- si `i` divise `n`, alors on ajoute `i` à la somme
- à la fin, on retourne `s`

Exemple pour `8` :

- diviseurs de `8` : `1`, `2`, `4`, `8`
- somme : `15`

## 4. Fonction `HautAb(n)`

Cette fonction vérifie si `n` est hautement abondant.

```python
def HautAb(n):
    if n <= 1:
        return False

    somme_n = SOMDIV(n)

    for i in range(2, n):
        if SOMDIV(i) >= somme_n:
            return False

    return True
```

### Idée

1. on calcule la somme des diviseurs de `n`
2. on compare cette somme avec celles de tous les nombres plus petits que `n`
3. si un nombre plus petit a une somme supérieure ou égale, alors `n` n'est pas hautement abondant
4. sinon, `n` est hautement abondant

## 5. Fonction `Play()`

La fonction `Play()` est lancée quand on clique sur le bouton `Vérifier`.

Elle :

- lit la valeur saisie
- vérifie que c'est un entier strictement supérieur à `1`
- appelle `HautAb(n)`
- affiche le message demandé

## 6. Messages affichés

Le programme affiche :

- `Introduire un nombre > 1` si la saisie est incorrecte
- `8 est un nombre hautement abondant`
- `5 n'est pas un nombre hautement abondant`

## 7. Lancement du programme

Installer PyQt5 si nécessaire :

```bash
pip install PyQt5
```

Puis lancer :

```bash
python NbrHautAb.py
```

## 8. Résumé simple

Le programme :

1. calcule la somme des diviseurs du nombre saisi
2. compare cette somme avec toutes celles des nombres plus petits
3. décide si le nombre est hautement abondant ou non
