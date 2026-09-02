# Afficher toutes les notes.
# Calculer la moyenne.
# Créer une liste contenant les notes supérieures à la moyenne.
# Créer une liste contenant les notes inférieures à la moyenne.
# Trouver la meilleure note et la plus mauvaise note.
# Compter le nombre de notes supérieures ou égales à 10 et calculer le pourcentage de réussite.


notes = [12, 4, 14, 11, 18, 13, 7, 10, 5, 9, 15, 8, 14, 16]

# for e in notes:
#     print(e,end=' ')

# moyenne =(max(notes)+min(notes))/2

# liste_over_avg=[]
# liste_under_avg=[]

# for e in notes:
#     if e>moyenne:
#         liste_over_avg.append(e)
#     else:
#         liste_under_avg.appned(e)

# best_note=max(notes)
# worst_note=min(notes)

liste_over_10=filter(lambda e:e>10,notes)
count_over_10=len(list(liste_over_10))
pourcent=(count_over_10/len(notes))*100
print(f'pourcentage de  reussite {pourcent:.2f} ')