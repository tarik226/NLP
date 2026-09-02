etudiants = [
 {"nom": "Omar", "age": 22, "note": 15},
 {"nom": "Sara", "age": 21, "note": 17},
 {"nom": "Yassine", "age": 23, "note": 9},
 {"nom": "Imane", "age": 20, "note": 13},
 {"nom": "Hamza", "age": 24, "note": 7}
]


maxnote=etudiants[0]["note"]
cle=None
# print(maxnote)
for indice,valeur in enumerate(etudiants):
    if maxnote < valeur["note"]:
        maxnote=valeur["note"]
        cle=indice
#     # if valeur["note"]<10:
    #     print(f'non admis {valeur["nom"]},{valeur["note"]}')
    # else:
    #     print(f'admis {valeur["nom"]},{valeur["note"]}')
print(etudiants[cle])

# print(f'moyenne : {notesum/len(etudiants)}')
# print(maxnote)