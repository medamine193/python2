# Exercice : Nombre ondulant

## 1. Définition

Un entier `N` est **ondulant** s'il :

- contient au moins 3 chiffres
- est de la forme `ababab...`
- avec `a != b`

### Exemples

- `101` est ondulant
- `2525` est ondulant
- `56565` est ondulant
- `1717171` est ondulant
- `12345` n'est pas ondulant
- `80808` n'est pas ondulant si la suite ne respecte pas exactement l'alternance attendue dans l'énoncé utilisé

## 2. Idée de la solution

On transforme le nombre en texte pour vérifier les chiffres un par un.

### Méthode

1. On vérifie que le nombre est supérieur ou égal à `100`.
2. On récupère les deux premiers chiffres.
3. On vérifie qu'ils sont différents.
4. On parcourt tous les chiffres :
   - position paire : on doit trouver le premier chiffre
   - position impaire : on doit trouver le deuxième chiffre
5. Si un chiffre ne respecte pas cette alternance, le nombre n'est pas ondulant.

## 3. Rôle des fichiers

### `InterfaceOndulant.ui`

Ce fichier contient l'interface graphique :

- un titre
- une zone de saisie
- un bouton `Vérifier`
- un label pour afficher le résultat

### `NbrOndulant.py`

Ce fichier contient :

- la fonction `Ondulant(n)` qui teste si un entier est ondulant
- la fonction `Play()` appelée lorsqu'on clique sur le bouton
- le code qui charge l'interface avec `loadUi`

## 4. Explication de la fonction `Ondulant`

```python
def Ondulant(n):
    if n < 100:
        return False
```

Si le nombre est inférieur à `100`, il ne peut pas être ondulant.

```python
    chiffres = str(n)
```

On convertit le nombre en chaîne de caractères pour lire facilement chaque chiffre.

```python
    premier = chiffres[0]
    second = chiffres[1]
```

On garde les deux chiffres qui vont servir de modèle.

```python
    if premier == second:
        return False
```

Un nombre ondulant doit alterner entre **deux chiffres différents**.

```python
    for i, chiffre in enumerate(chiffres):
        attendu = premier if i % 2 == 0 else second
        if chiffre != attendu:
            return False
```

On vérifie chaque position :

- position `0`, `2`, `4`... : on attend le premier chiffre
- position `1`, `3`, `5`... : on attend le deuxième chiffre

Si un chiffre ne correspond pas, on arrête immédiatement.

```python
    return True
```

Si tout est correct, alors le nombre est ondulant.

## 5. Explication de la fonction `Play`

La fonction `Play()` :

1. lit le texte saisi
2. vérifie que c'est bien un entier
3. vérifie que le nombre est `>= 100`
4. appelle `Ondulant(n)`
5. affiche le message dans le label

## 6. Lancer le programme

Installe PyQt5 si nécessaire :

```bash
pip install PyQt5
```

Puis exécute :

```bash
python NbrOndulant.py
```

## 7. Résultat attendu

- si l'utilisateur saisit `27` : `Veuillez introduire un nombre >= 100`
- si l'utilisateur saisit `56565` : `56565 est ondulant`
- si l'utilisateur saisit `80808` : `80808 n'est pas ondulant`

## 8. Résumé simple

Le programme compare les chiffres du nombre avec un modèle alterné :

- premier chiffre
- deuxième chiffre
- premier chiffre
- deuxième chiffre

Si tout suit ce modèle, le nombre est ondulant.
