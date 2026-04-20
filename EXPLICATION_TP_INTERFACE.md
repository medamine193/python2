# TP Interface Graphique (Qt + Python)

## 1. Fichiers du projet

- `interface.ui` : contient l'interface graphique Qt
- `TP_Interface_Python.py` : contient toutes les fonctions Python

## 2. Ce que fait chaque bouton

- `factorielle` : calcule `1*2*3*...*X`
- `somme des chiffres` : additionne les chiffres de `X`
- `chiffre maximal` : cherche le plus grand chiffre de `X`
- `est premier` : affiche `oui` si `X` est premier, sinon `non`
- `est parfait` : affiche `oui` si `X` est un nombre parfait, sinon `non`
- `est pair` : affiche `oui` si `X` est divisible par `2`, sinon `non`
- `produit de facteurs premiers` : écrit `X` comme produit de facteurs premiers
- `est mechant` : affiche `oui` si les facteurs premiers de `X` sont seulement `2`, `3` et `5`
- `inverse` : affiche le nombre à l'envers
- `quitter l'application` : ferme la fenêtre

## 3. Validation de la saisie

La fonction `lire_entier()` vérifie que l'utilisateur a bien écrit un entier strictement supérieur à `0`.

```python
def lire_entier():
    texte = window.txtNombre.text().strip()
    if not texte.isdigit():
        return None

    x = int(texte)
    if x <= 0:
        return None

    return x
```

Si la saisie est incorrecte, le programme efface les champs de résultat et affiche un petit message d'erreur.

## 4. Explication des fonctions

### Factorielle

```python
math.factorial(x)
```

Cette instruction calcule directement la factorielle de `x`.

### Somme des chiffres

```python
sum(int(chiffre) for chiffre in str(x))
```

On transforme le nombre en texte, puis on additionne chaque chiffre.

### Chiffre maximal

```python
max(int(chiffre) for chiffre in str(x))
```

On cherche le plus grand chiffre contenu dans le nombre.

### Est premier

Un nombre premier a exactement deux diviseurs : `1` et lui-même.

On teste les diviseurs de `2` jusqu'à `racine(x)`.

### Est parfait

Un nombre parfait est égal à la somme de ses diviseurs propres.

Exemple :

- `6 = 1 + 2 + 3`
- donc `6` est parfait

### Est pair

```python
x % 2 == 0
```

Si le reste de la division par `2` est `0`, alors le nombre est pair.

### Produit de facteurs premiers

Pour `15`, on obtient :

```text
3*5
```

Pour `120`, on obtient :

```text
2*2*2*3*5
```

### Est mechant

D'après la remarque de l'énoncé, un nombre est méchant si ses facteurs premiers sont uniquement parmi :

- `2`
- `3`
- `5`

Donc :

- `15` est méchant car `15 = 3*5`
- `14` n'est pas méchant car `14 = 2*7`

### Inverse

```python
str(x)[::-1]
```

Cette écriture inverse les chiffres du nombre.

Exemple :

- `15` devient `51`

## 5. Connexion des boutons

Chaque bouton est relié à une fonction :

```python
window.btnFactorielle.clicked.connect(action_factorielle)
```

Même idée pour les autres boutons.

## 6. Lancement

Installer PyQt5 si nécessaire :

```bash
pip install PyQt5
```

Puis lancer :

```bash
python TP_Interface_Python.py
```

## 7. Exemple avec `15`

- factorielle : `1307674368000`
- somme des chiffres : `6`
- chiffre maximal : `5`
- est premier : `non`
- est parfait : `non`
- est pair : `non`
- produit de facteurs premiers : `3*5`
- est mechant : `oui`
- inverse : `51`
