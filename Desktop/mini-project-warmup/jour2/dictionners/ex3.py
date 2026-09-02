notes = {"Python": 15, "SQL": 13, "JavaScript": 17, "Git": 14, "Linux": 12}

# print(notes.keys(),notes.values(),notes.items())

# print(min(notes.values()),max(notes.values()),(min(notes.values())+max(notes.values()))/2)




notes_etudiants = {"Omar": 15, "Sara": 8, "Yassine": 17, "Imane": 11, "Hamza": 6, "Nadia": 14}
over_10={}
under_10={}

for cle, valeur in notes_etudiants.items():
    if valeur > 10:
        over_10[cle]=valeur
    else :
        under_10[cle]=valeur

# print(over_10,under_10)

print((len(over_10)/len(notes_etudiants))*100,max(notes_etudiants.items()))


