donnees = ["Omar", 25, "Casablanca", 15.5, True]

type_count_obj={}
for i in donnees:
    if type(i) in type_count_obj:
        type_count_obj[type(i)]+=1
    else:
        type_count_obj[type(i)]=1

    
print(type_count_obj)