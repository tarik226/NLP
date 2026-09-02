etudiant = {
 "nom": "Omar", 
 "age": 22,
 "ville": "Casablanca", 
 "note": 15
}

# print(etudiant["nom"],etudiant["ville"])
# etudiant["note"]=17
# etudiant["formation"]="AI"
# print(etudiant)


produit = {
 "nom": "Ordinateur", "prix": 8500,
 "stock": 12, "categorie": 
"Informatique"
}

produit["prix"]=1700
produit["marque"]="lenovo"
produit["disponible"]=True
del produit["stock"]
produit.pop("categorie")
print(produit)
