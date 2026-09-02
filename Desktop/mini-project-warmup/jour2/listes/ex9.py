#  Objectif : Transformer des données textuelles et les analyser.
# A partir de 2 textes, transformer chaque texte en liste de mots ( split() ).
# Convertir en minuscules et éliminer les mots de 3 lettres ou moins.
# Comparer les listes et identifier les mots communs.


def SplitStrings(text1,text2):
    string_list=[]
    string_list.append(list(text1.lower()))
    string_list.append(list(text2.lower()))
    print(string_list)
    for i in string_list:
        if len(i) < 3:
            string_list.remove(i)

    print(string_list)


SplitStrings('salAm','bir')