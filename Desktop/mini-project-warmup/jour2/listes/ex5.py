# TRAVAIL À FAIRE
# Afficher la liste originale, puis créer une copie ( copy() ).
# Trier la première copie dans l'ordre croissant et une deuxième copie dans l'ordre décroissant.
# Afficher les deux résultats ainsi que les trois meilleurs scores.
import copy
scores = [45, 12, 78, 34, 90, 23, 67, 56, 89, 10]
scores_copy=copy.copy(scores)

scores.sort()
scores_copy.sort(reverse=True)

print(scores)
print(scores_copy)
print(scores[-3:])