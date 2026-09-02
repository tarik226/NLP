# A. Ajouter
# Ajouter "PHP" à la fin.
# Ajouter "SQL" à la fin.
# Insérer "C" en deuxième position.
# B. Supprimer & Analyser
# Supprimer "Java" .
# Supprimer le dernier élément.
# Afficher la liste finale et le nombre d'éléments.


langages = ["Python", "Java", "JavaScript", "C++"]
print(langages)
langages.append("PHP")
print(langages)
langages.append("SQL")
print(langages)
langages.insert(1,"C")
print(langages)
langages.remove("Java")
print(langages)
langages.pop()

print(langages,len(langages))
