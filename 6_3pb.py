# spam=“Make a lot of money”, “buy now”, “subscribe this”, “click this”

p1="Make a lot of money"
p2="buy now"
p3="subscribe this"
p4="click this"

massage=input("enter what you recieved in massanger: ")

if((p1 in massage)or (p2 in massage)or (p3 in massage)or (p4 in massage)):
   print("spammer massege ")

else:
   print("not spammer ")