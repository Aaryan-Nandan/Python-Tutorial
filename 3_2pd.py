letter = '''  
Dear <|Name|>, 
You are selected! 
<|Date|> 
''' 

# name=input("enter name : ")
# date=input("enter date : ")

# letter=letter.replace("<|Name|>",name)
# letter=letter.replace("<|Date|>",date)

# # print("\nGenerated letter:\n")

# print(letter)

#                     ---- OR -------

print(letter.replace("<|Name|>","Aaryan").replace("<|Date|>","14 August 2050"))
