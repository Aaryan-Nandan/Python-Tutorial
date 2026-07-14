#  in python iinot depend ontype of data 
#  it  depend upon value if     1==1.0   pythos show equal
#   

s = set() 
s.add(20)   # thats why it count same 20==20.0
s.add(20.0) 
s.add('20') # length of s after these operations? set
print(len(s))