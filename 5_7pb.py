#   print second call update value in set and if same name & lang 

d={}

name=(input("enter name:  "))
lang=(input("enter lang:  "))
d.update({name:lang})
name=(input("enter name:  "))
lang=(input("enter lang:  "))
d.update({name:lang})
name=(input("enter name:  "))
lang=(input("enter lang:  "))
d.update({name:lang})
name=(input("enter name:  "))
lang=(input("enter lang:  "))
d.update({name:lang})

print(d)