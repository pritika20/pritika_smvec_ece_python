price=float(input("Enter the price:"))
qn=int(input("Quantity:"))
dis=int(input("Discount:"))
t=price*qn
d=t-(t*dis/100)
print("Total amount:",d)
